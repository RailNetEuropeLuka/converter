from rdflib import Graph, URIRef, Literal
from rdflib.namespace import RDF, RDFS, XSD
from config import ERA, TIME, DOCUMENT_BASE, context_id
from utils import value_from_element, choose_object_for_datatype
from builders import make_subject_uri_for_class


def walk_and_build(elem, g: Graph, classes, properties, property_formats, class_stack=None, parent_ctx=None):
    """
    Recursively traverse XML and build triples:
      - When a class element is encountered, create a subject URI, add rdf:type, push onto stack.
      - When a property element is encountered, add triple to the current subject.
      - If an element has an 'ID' attribute (e.g., OPTrackParameter ID="IPP_TENClass"),
        treat that ID as the effective XML name to look up in 'properties'.
      - If IsApplicable == 'N' → (subj, era:notApplicable, propertyIRI)
        If IsApplicable in {'NYA', 'N/A'} → (subj, era:notYetAvailable, propertyIRI)
    """
    if class_stack is None:
        class_stack = []

    # If this is a class (by XML name), create subject and push
    pushed = False
    if elem.tag in classes:
        class_iris = classes[elem.tag]  # list of class IRIs (usually 1)
        subj, ctx = make_subject_uri_for_class(elem, parent_ctx)
        for class_iri in class_iris:
            g.add((subj, RDF.type, URIRef(class_iri)))

        # 🔹 Add validity interval if present
        vstart = elem.get("ValidityDateStart")
        vend = elem.get("ValidityDateEnd")
        if vstart or vend:
            start_id = vstart.replace("-", "") if vstart else "None"
            end_id = vend.replace("-", "") if vend else "None"
            tf_iri = URIRef(f"{ERA}temporalFeatures/{start_id}_{end_id}")

            g.add((subj, ERA.validity, tf_iri))
            g.add((tf_iri, RDF.type, ERA.TemporalFeature))

            if vstart:
                inst_start = URIRef(f"{TIME}instants/{start_id}")
                g.add((inst_start, RDF.type, TIME.Instant))
                g.add((inst_start, TIME.inXSDDateTime,
                       Literal(f"{vstart}T00:00:00", datatype=XSD.dateTime)))
                g.add((tf_iri, TIME.hasBeginning, inst_start))

            if vend:
                inst_end = URIRef(f"{TIME}instants/{end_id}")
                g.add((inst_end, RDF.type, TIME.Instant))
                g.add((inst_end, TIME.inXSDDateTime,
                       Literal(f"{vend}T23:59:59", datatype=XSD.dateTime)))
                g.add((tf_iri, TIME.hasEnd, inst_end))

        class_stack.append({"subject": subj, "class_iris": class_iris, "ctx": ctx})
        parent_ctx = ctx
        pushed = True

    # Determine effective XML name for property mapping
    effective_xml_name = None
    if "ID" in elem.attrib and elem.attrib["ID"] in properties:
        effective_xml_name = elem.attrib["ID"]
    elif elem.tag in properties:
        effective_xml_name = elem.tag

    # If it's a property and we have a current subject, add triples
    if effective_xml_name and class_stack:
        subj = class_stack[-1]["subject"]
        prop_iris = properties[effective_xml_name]  # list of property IRIs
        val = value_from_element(elem)
        is_app = (elem.attrib.get("IsApplicable") or "").strip().upper()

        for piri in prop_iris:
            p = URIRef(piri)

            # Not applicable / not yet available flags
            if is_app == "N":
                g.add((subj, ERA.notApplicable, p))
                continue
            elif is_app in ("NYA", "N/A"):
                g.add((subj, ERA.notYetAvailable, p))
                continue

            # Otherwise, add value if present
            if val is None:
                continue

            if piri == "http://data.europa.eu/949/trackLoadCapability":
                # Example value: "40 100"
                parts = val.strip().split()
                if len(parts) == 2:
                    category, speed = parts[0], parts[1]
                    lc_uri = URIRef(f"{ERA}load_capabilities/{category}_{speed}")
                    g.add((subj, p, lc_uri))
                    g.add((lc_uri, RDF.type, ERA.LoadCapability))
                    g.add((lc_uri, ERA.loadCapabilityLineCategory,
                           URIRef(f"{ERA}concepts/load-capability-line-categories/rinf/{category}")))
                    g.add((lc_uri, ERA.loadCapabilitySpeed,
                           Literal(int(speed), datatype=XSD.integer)))
                continue

            dtypes = property_formats.get(piri, [])
            obj = choose_object_for_datatype(val, dtypes, piri)
            g.add((subj, p, obj))

            if isinstance(obj, URIRef) and str(obj).startswith(str(DOCUMENT_BASE)):
                doc_hash = str(obj).split("/")[-1]
                g.add((obj, RDF.type, ERA.Document))
                g.add((obj, ERA.name, Literal(val, datatype=XSD.string)))
                g.add((obj, RDFS.label, Literal(val, datatype=XSD.string)))
                g.add((obj, ERA.hashSource, Literal(val + context_id, datatype=XSD.string)))
                g.add((obj, ERA.documentUrl, URIRef(
                    f"https://data-interop.era.europa.eu/api/documents/download?id={doc_hash}"
                )))

    # Recurse to children
    for child in elem:
        walk_and_build(child, g, classes, properties, property_formats, class_stack, parent_ctx)

    # Pop class if we pushed at this level
    if pushed:
        class_stack.pop()


def merge_properties(g: Graph):
    """
    Merge duplicate property values into a single comma-separated literal
    for gradientProfile (special case).
    """
    gradient = URIRef("http://data.europa.eu/949/gradientProfile")
    to_add = []
    to_remove = []

    for subj in set(g.subjects(predicate=gradient)):
        values = list(g.objects(subj, gradient))
        if len(values) > 1:
            # remove old triples
            for v in values:
                to_remove.append((subj, gradient, v))
            # add merged
            merged_val = ",".join(str(v) for v in values)
            to_add.append((subj, gradient, Literal(merged_val, datatype=XSD.string)))

    for t in to_remove:
        g.remove(t)
    for t in to_add:
        g.add(t)
