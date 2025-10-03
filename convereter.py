import csv
import xml.etree.ElementTree as ET
from rdflib import Graph, Namespace, URIRef, Literal
from rdflib.namespace import RDF, RDFS, XSD
TIME = Namespace("http://www.w3.org/2006/time#")

# import your hashing rules
from hash_rules import (
    make_operational_point_uri,
    make_optrack_uri,
    make_optrack_tunnel_uri,
    make_optrack_platform_uri,
    make_opsiding_uri,
    make_opsiding_tunnel_uri,
    make_section_of_line_uri,
    make_soltrack_uri,
    make_sol_tunnel_uri,
)

from hasher import sha1_encrypt

ERA = Namespace("http://data.europa.eu/949/")
SKOS_CONCEPT_IRI = "http://www.w3.org/2004/02/skos/core#Concept"
GEOSPARQL_WKT = "http://www.opengis.net/ont/geosparql#wktLiteral"
DOCUMENT_BASE = "http://data.europa.eu/949/documents/"


context_id = "0083"

ONCEPT_BASE = {
    # --- ERA RINF / ERATV concept mappings ---
    "http://data.europa.eu/949/TSIMagneticFields":          "http://data.europa.eu/949/concepts/tsi-existence-and-compliances/rinf/",
    "http://data.europa.eu/949/TSITractionHarmonics":       "http://data.europa.eu/949/concepts/tsi-existence-and-compliances/rinf/",
    "http://data.europa.eu/949/axleBearingConditionMonitoring": "http://data.europa.eu/949/concepts/axle-monitoring/eratv/",
    "http://data.europa.eu/949/category":                   "http://data.europa.eu/949/concepts/vehicle-types/eratv/",
    "http://data.europa.eu/949/companyCodeCategory":        "http://data.europa.eu/949/concepts/company-code-categories/",
    "http://data.europa.eu/949/contactLineSystemType":      "http://data.europa.eu/949/concepts/contact-line-systems/rinf/",
    "http://data.europa.eu/949/contactStripMaterial":       "http://data.europa.eu/949/concepts/contact-strip-materials/rinf/",
    "http://data.europa.eu/949/dataGSMRNetwork":            "http://data.europa.eu/949/concepts/gsmr-networks/eratv/",
    "http://data.europa.eu/949/dataRadioCompatible":        "http://data.europa.eu/949/concepts/radio-system-compatibilities-data/rinf/",
    "http://data.europa.eu/949/eddyCurrentBraking":         "http://data.europa.eu/949/concepts/eddy-current-braking/rinf/",
    "http://data.europa.eu/949/endCouplingType":            "http://data.europa.eu/949/concepts/end-coupling-type/eratv/",
    "http://data.europa.eu/949/energySupplySystem":         "http://data.europa.eu/949/concepts/energy-supply-systems/rinf/",
    "http://data.europa.eu/949/etcsBaseline":               "http://data.europa.eu/949/concepts/etcs-baselines/rinf/",
    "http://data.europa.eu/949/etcsDegradedSituation":      "http://data.europa.eu/949/concepts/etcs-situation/rinf/",
    "http://data.europa.eu/949/etcsEquipmentOnBoardLevel":  "http://data.europa.eu/949/concepts/etcs-equipment-on-board-level/eratv/",
    "http://data.europa.eu/949/etcsInfill":                 "http://data.europa.eu/949/concepts/etcs-infills/rinf/",
    "http://data.europa.eu/949/etcsLevelType":              "http://data.europa.eu/949/concepts/etcs-levels/rinf/",
    "http://data.europa.eu/949/etcsMVersion":               "http://data.europa.eu/949/concepts/etcs-m-versions/rinf/",
    "http://data.europa.eu/949/etcsSystemCompatibility":    "http://data.europa.eu/949/concepts/etcs-system-compatibilities/rinf/",
    "http://data.europa.eu/949/fireSafetyCategory":         "http://data.europa.eu/949/concepts/rolling-stock-fire/eratv/",
    "http://data.europa.eu/949/freightCorridor":            "http://data.europa.eu/949/concepts/freight-corridor/rinf/",
    "http://data.europa.eu/949/frenchTrainDetectionSystemLimitationNumber": "http://data.europa.eu/949/concepts/train-detection-numbers/rinf/",
    "http://data.europa.eu/949/gaugingProfile":             "http://data.europa.eu/949/concepts/gaugings/rinf/",
    "http://data.europa.eu/949/gsmRActiveMobiles":          "http://data.europa.eu/949/concepts/gsmr-number-active-mobiles/rinf/",
    "http://data.europa.eu/949/gsmROptionalFunctions":      "http://data.europa.eu/949/concepts/gsmr-optional-functions/rinf/",
    "http://data.europa.eu/949/gsmRRadioDataCommunication": "http://data.europa.eu/949/concepts/gsm-r-radio-data-communication/eratv/",
    "http://data.europa.eu/949/gsmRVersion":                "http://data.europa.eu/949/concepts/gsmr-versions/rinf/",
    "http://data.europa.eu/949/gsmrNetworkCoverage":        "http://data.europa.eu/949/concepts/gsmr-networks/rinf/",
    "http://data.europa.eu/949/legacyRadioSystem":          "http://data.europa.eu/949/concepts/legacy-radio-systems/rinf/",
    "http://data.europa.eu/949/lineCategory":               "http://data.europa.eu/949/concepts/line-category/rinf/",
    "http://data.europa.eu/949/loadCapabilityLineCategory": "http://data.europa.eu/949/concepts/load-capability-line-categories/rinf/",
    "http://data.europa.eu/949/magneticBraking":            "http://data.europa.eu/949/concepts/magnetic-braking/rinf/",
    "http://data.europa.eu/949/maxSandingOutput":           "http://data.europa.eu/949/concepts/max-amount-sandings/rinf/",
    "http://data.europa.eu/949/minAxleLoadVehicleCategory": "http://data.europa.eu/949/concepts/min-axle-load-vehicle-categories/rinf/",
    "http://data.europa.eu/949/navigability":               "http://data.europa.eu/949/concepts/navigabilities/rinf/",
    "http://data.europa.eu/949/opType":                     "http://data.europa.eu/949/concepts/op-types/rinf/",
    "http://data.europa.eu/949/otherPantographHead":        "http://data.europa.eu/949/concepts/other-pantograph-heads/rinf/",
    "http://data.europa.eu/949/otherTrainProtection":       "http://data.europa.eu/949/concepts/other-protection-control-warning/rinf/",
    "http://data.europa.eu/949/parkingBrakeType":           "http://data.europa.eu/949/concepts/brake-parking-type/eratv/",
    "http://data.europa.eu/949/platformHeight":             "http://data.europa.eu/949/concepts/platform-heights/rinf/",
    "http://data.europa.eu/949/positionOnA":                "http://data.europa.eu/949/concepts/relation-positions/rinf/",
    "http://data.europa.eu/949/positionOnB":                "http://data.europa.eu/949/concepts/relation-positions/rinf/",
    "http://data.europa.eu/949/profileNumberSemiTrailers":  "http://data.europa.eu/949/concepts/profile-num-semi-trailers/rinf/",
    "http://data.europa.eu/949/profileNumberSwapBodies":    "http://data.europa.eu/949/concepts/profile-num-swap-bodies/rinf/",
    "http://data.europa.eu/949/protectionLegacySystem":     "http://data.europa.eu/949/concepts/train-protection-legacy-systems/rinf/",
    "http://data.europa.eu/949/railInclination":            "http://data.europa.eu/949/concepts/rail-inclinations/rinf/",
    "http://data.europa.eu/949/rollingStockFireCategory":   "http://data.europa.eu/949/concepts/rolling-stock-fire/rinf/",
    "http://data.europa.eu/949/snowIceHailConditions":      "http://data.europa.eu/949/concepts/ice-conditions/eratv/",
    "http://data.europa.eu/949/solNature":                  "http://data.europa.eu/949/concepts/sol-natures/rinf/",
    "http://data.europa.eu/949/subCategory":                "http://data.europa.eu/949/concepts/vehicle-types/eratv/",
    "http://data.europa.eu/949/supportedPlatformHeight":    "http://data.europa.eu/949/concepts/platform-heights/eratv/",
    "http://data.europa.eu/949/temperatureRange":           "http://data.europa.eu/949/concepts/temperature-ranges/rinf/",
    "http://data.europa.eu/949/tenClassification":          "http://data.europa.eu/949/concepts/ten-classifications/rinf/",
    "http://data.europa.eu/949/thermalCapacityTSIReference": "http://data.europa.eu/949/concepts/thermal-capacity/eratv/",
    "http://data.europa.eu/949/trackDirection":             "http://data.europa.eu/949/concepts/track-running-directions/rinf/",
    "http://data.europa.eu/949/trainDetectionSystemSpecificCheck": "http://data.europa.eu/949/concepts/train-detection-specific-checks/rinf/",
    "http://data.europa.eu/949/trainDetectionSystemType":   "http://data.europa.eu/949/concepts/train-detection/rinf/",
    "http://data.europa.eu/949/tsiCompliantCompositeBrakeBlocks": "http://data.europa.eu/949/concepts/tsi-compliances/rinf/",
    "http://data.europa.eu/949/tsiCompliantFerromagneticWheel":   "http://data.europa.eu/949/concepts/tsi-compliances/rinf/",
    "http://data.europa.eu/949/tsiCompliantMaxDistConsecutiveAxles": "http://data.europa.eu/949/concepts/tsi-compliances/rinf/",
    "http://data.europa.eu/949/tsiCompliantMaxImpedanceWheelset": "http://data.europa.eu/949/concepts/tsi-compliances/rinf/",
    "http://data.europa.eu/949/tsiCompliantMetalConstruction": "http://data.europa.eu/949/concepts/tsi-compliances/rinf/",
    "http://data.europa.eu/949/tsiCompliantMetalFreeSpace": "http://data.europa.eu/949/concepts/tsi-compliances/rinf/",
    "http://data.europa.eu/949/tsiCompliantRSTShuntImpedance": "http://data.europa.eu/949/concepts/tsi-compliances/rinf/",
    "http://data.europa.eu/949/tsiCompliantSandCharacteristics": "http://data.europa.eu/949/concepts/tsi-compliances/rinf/",
    "http://data.europa.eu/949/tsiCompliantShuntDevices":   "http://data.europa.eu/949/concepts/tsi-compliances/rinf/",
    "http://data.europa.eu/949/tsiPantographHead":          "http://data.europa.eu/949/concepts/compliant-pantograph-heads/rinf/",
    "http://data.europa.eu/949/voiceGSMRNetwork":           "http://data.europa.eu/949/concepts/gsmr-networks/eratv/",
    "http://data.europa.eu/949/voiceRadioCompatible":       "http://data.europa.eu/949/concepts/radio-system-compatibilities-voice/rinf/",
    "http://data.europa.eu/949/wheelSetGauge":              "http://data.europa.eu/949/concepts/nominal-track-gauges/rinf/",
    "http://data.europa.eu/949/wheelSetGaugeChangeoverFacility": "http://data.europa.eu/949/concepts/gauge-changeover-facilities/eratv/",

    # --- SKOS self-relations ---
    "http://www.w3.org/2004/02/skos/core#broader":          "http://data.europa.eu/949/concepts/",
    "http://www.w3.org/2004/02/skos/core#closeMatch":       "http://data.europa.eu/949/concepts/",
    "http://www.w3.org/2004/02/skos/core#exactMatch":       "http://data.europa.eu/949/concepts/",

    # --- EU Authority data ---
    "http://data.europa.eu/949/authorizedCountry":          "http://publications.europa.eu/resource/authority/country/",
    "http://data.europa.eu/949/inCountry":                  "http://publications.europa.eu/resource/authority/country/",
    "http://data.europa.eu/949/manufacturingCountry":       "http://publications.europa.eu/resource/authority/country/",
}


# ----------------------------
# Mapping loader
# ----------------------------
def get_classes_and_properties(file):
    """
    Returns three dicts:
      - classes: {xml_name -> [class IRIs]}
      - properties: {xml_name -> [property IRIs]}
      - property_formats: {property IRI -> [datatype IRIs]}
    NOTE: property_formats only includes ranges (datatypes), NOT domains.
    """
    classes = {}
    properties = {}
    property_formats = {}

    with open(file, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            iri = row.get("iri")
            if not iri:
                continue

            xml_names = []
            if row.get("xml_name"):
                xml_names = [n.strip() for n in row["xml_name"].split(";") if n.strip()]

            # Class rows end with " C"
            if row.get("parameter", "").endswith(" C"):
                for name in xml_names:
                    classes.setdefault(name, []).append(iri)
            else:
                # Property rows
                for name in xml_names:
                    properties.setdefault(name, []).append(iri)
                # Only store range/datatype here (NOT the domain)
                datatype = row.get("data_format")
                if datatype:
                    property_formats.setdefault(iri, []).append(datatype.strip())

    return classes, properties, property_formats


# ----------------------------
# Helpers
# ----------------------------
def _value_from_element(elem):
    """Prefer @Value; else use text; else None."""
    if "Value" in elem.attrib:
        return elem.attrib.get("Value")
    if elem.text and elem.text.strip():
        return elem.text.strip()
    return None

def _looks_like_uri(val):
    return isinstance(val, str) and (val.startswith("http://") or val.startswith("https://"))

def _normalize_boolean(val: str):
    """
    Normalize a variety of boolean encodings to Python bool.
    Supports: Y/N, YES/NO, TRUE/FALSE, 1/0.
    Returns (bool_value, ok_flag)
    """
    if val is None:
        return None, False
    s = val.strip().lower()
    if s in ("y", "yes", "true", "1"):
        return True, True
    if s in ("n", "no", "false", "0"):
        return False, True
    return None, False

def _choose_object_for_datatype(val: str, dtypes: list, piri: str):
    """
    Choose the right RDF object (Literal or URIRef) from the declared datatypes.
    Rules:
      - boolean/int/double/anyURI/wkt as before
      - SKOS Concept → build concept URI
      - Document → hash + build document URI
    """
    if not dtypes:
        return Literal(val, datatype=XSD.string)

    has_boolean = any(str(dt).lower().endswith("#boolean") for dt in dtypes)
    has_integer = any(str(dt).lower().endswith("#integer") for dt in dtypes)
    has_double  = any(str(dt).lower().endswith("#double") for dt in dtypes)
    has_anyuri  = any(str(dt).lower().endswith("#anyuri") for dt in dtypes)
    has_wkt     = any(GEOSPARQL_WKT in str(dt) for dt in dtypes)
    has_concept = any(SKOS_CONCEPT_IRI == str(dt) for dt in dtypes)
    has_doc     = any(str(dt).lower() == "http://data.europa.eu/949/document" for dt in dtypes)

    if has_boolean:
        bval, ok = _normalize_boolean(val)
        return Literal(bval if ok else val, datatype=XSD.boolean)

    if has_integer:
        try:
            first_token = val.strip().split()[0]
            return Literal(int(first_token), datatype=XSD.integer)
        except Exception:
            return Literal(val, datatype=XSD.integer)

    if has_double:
        try:
            return Literal(float(val), datatype=XSD.double)
        except Exception:
            return Literal(val, datatype=XSD.double)

    if has_anyuri:
        return URIRef(val) if _looks_like_uri(val) else Literal(val, datatype=XSD.anyURI)

    if has_wkt:
        return Literal(val, datatype=URIRef(GEOSPARQL_WKT))

    if has_concept:
        base = CONCEPT_BASE.get(piri)
        if base:
            token = val.strip().split()[0]
            return URIRef(base + token)

    if has_doc:
        # 🔑 Hash filename + context_id → stable URI for document
        doc_hash = sha1_encrypt(val + context_id)
        return URIRef(DOCUMENT_BASE + doc_hash)

    if piri == "http://data.europa.eu/949/trackLoadCapability":
        return URIRef(ERA + "load_capabilities/" + val)

    # Fallback
    return Literal(val, datatype=XSD.string)


# ----------------------------
# Subject URI builders (using hash_rules)
# ----------------------------
def make_subject_uri_for_class(elem, parent_ctx):
    """
    Create a subject URI (as rdflib.URIRef) for known classes using your hash_rules.
    parent_ctx carries data extracted from parent class instance (if needed).
    """
    tag = elem.tag

    if tag == "OperationalPoint":
        uopid = elem.find("UniqueOPID").get("Value")
        optype = elem.find("OPType").get("Value")
        start = elem.get("ValidityDateStart")
        end = elem.get("ValidityDateEnd")
        return URIRef(make_operational_point_uri(uopid, optype, start, end)), {
            "uopid": uopid, "optype": optype, "op_start": start, "op_end": end
        }

    if tag == "OPTrack":
        if parent_ctx and all(k in parent_ctx for k in ("uopid", "optype", "op_start", "op_end")):
            uopid = parent_ctx["uopid"]
            optype = parent_ctx["optype"]
            op_start = parent_ctx["op_start"]
            op_end = parent_ctx["op_end"]
        else:
            uopid, optype, op_start, op_end = "UNK", "UNK", None, None

        tid = elem.find("OPTrackIdentification").get("Value")
        tstart = elem.get("ValidityDateStart")
        tend = elem.get("ValidityDateEnd")
        return URIRef(make_optrack_uri(uopid, optype, op_start, op_end, tid, tstart, tend)), {
            "uopid": uopid, "optype": optype, "op_start": op_start, "op_end": op_end,
            "track_id": tid, "track_start": tstart, "track_end": tend
        }
    

    if tag == "OPTrackPlatform":
        if parent_ctx and all(k in parent_ctx for k in ("uopid", "optype", "op_start", "op_end", "track_id", "track_start", "track_end")):
            uopid = parent_ctx["uopid"]
            optype = parent_ctx["optype"]
            op_start = parent_ctx["op_start"]
            op_end = parent_ctx["op_end"]
            trackid = parent_ctx["track_id"]
            track_start = parent_ctx["track_start"]
            track_end = parent_ctx["track_end"]
        else:
            uopid, optype, op_start, op_end, trackid, track_start, track_end = "UNK", "UNK", None, None, "UNK", None, None

        pid_el = elem.find("OPTrackPlatformIdentification")
        platformid = pid_el.get("Value") if pid_el is not None else "UNKNOWN_PLATFORM"
        pstart = elem.get("ValidityDateStart")
        pend = elem.get("ValidityDateEnd")

        return URIRef(make_optrack_platform_uri(
            uopid, optype, op_start, op_end,
            trackid, track_start, track_end,
            platformid, pstart, pend
        )), {
            "uopid": uopid, "optype": optype, "op_start": op_start, "op_end": op_end,
            "track_id": trackid, "track_start": track_start, "track_end": track_end,
            "platform_id": platformid, "platform_start": pstart, "platform_end": pend
        }

    if tag == "OPSiding":
        if parent_ctx and all(k in parent_ctx for k in ("uopid", "optype", "op_start", "op_end")):
            uopid = parent_ctx["uopid"]
            optype = parent_ctx["optype"]
            op_start = parent_ctx["op_start"]
            op_end = parent_ctx["op_end"]
        else:
            uopid, optype, op_start, op_end = "UNK", "UNK", None, None

        siding_id_el = elem.find("OPSidingIdentification")
        siding_id = siding_id_el.get("Value") if siding_id_el is not None else "UNKNOWN_SIDING"
        s_start = elem.get("ValidityDateStart")
        s_end = elem.get("ValidityDateEnd")

        return URIRef(make_opsiding_uri(uopid, optype, op_start, op_end, siding_id, s_start, s_end)), {
            "uopid": uopid, "optype": optype, "op_start": op_start, "op_end": op_end,
            "siding_id": siding_id, "siding_start": s_start, "siding_end": s_end
        }

    if tag == "SectionOfLine":
        solid = elem.find("SOLLineIdentification").get("Value")
        startop = elem.find("SOLOPStart").get("Value")
        endop = elem.find("SOLOPEnd").get("Value")
        start = elem.get("ValidityDateStart")
        end = elem.get("ValidityDateEnd")
        return URIRef(make_section_of_line_uri(solid, startop, endop, start, end)), {
            "solid": solid, "sol_start": start, "sol_end": end,
            "sol_op_start": startop, "sol_op_end": endop
        }

    if tag == "SOLTrack":
        if parent_ctx and all(k in parent_ctx for k in ("solid", "sol_op_start", "sol_op_end", "sol_start", "sol_end")):
            solid = parent_ctx["solid"]
            startop = parent_ctx["sol_op_start"]
            endop = parent_ctx["sol_op_end"]
            sol_start = parent_ctx["sol_start"]
            sol_end = parent_ctx["sol_end"]
        else:
            solid, startop, endop, sol_start, sol_end = "UNK", "UNK", "UNK", None, None

        tid = elem.find("SOLTrackIdentification").get("Value")
        tstart = elem.get("ValidityDateStart")
        tend = elem.get("ValidityDateEnd")
        return URIRef(make_soltrack_uri(solid, startop, endop, sol_start, sol_end, tid, tstart, tend)), {
            "solid": solid, "sol_start": sol_start, "sol_end": sol_end,
            "sol_op_start": startop, "sol_op_end": endop,
            "track_id": tid, "track_start": tstart, "track_end": tend
        }

    # Fallback: generic URI (expand rules as needed)
    fallback = f"{ERA}{tag}/{elem.get('ValidityDateStart','None')}_{elem.get('ValidityDateEnd','None')}"
    return URIRef(fallback), dict()

# ----------------------------
# Recursive walker that builds triples
# ----------------------------
def walk_and_build(elem, g, classes, properties, property_formats, class_stack=None, parent_ctx=None):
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

    # Determine effective XML name for property mapping:
    # - prefer elem.attrib['ID'] if present AND present in properties
    # - else use elem.tag
    effective_xml_name = None
    if "ID" in elem.attrib and elem.attrib["ID"] in properties:
        effective_xml_name = elem.attrib["ID"]
    elif elem.tag in properties:
        effective_xml_name = elem.tag

    # If it's a property and we have a current subject, add triples
    if effective_xml_name and class_stack:
        subj = class_stack[-1]["subject"]
        prop_iris = properties[effective_xml_name]  # list of property IRIs
        val = _value_from_element(elem)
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
            obj = _choose_object_for_datatype(val, dtypes, piri)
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

def merge_properties(g):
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


# ----------------------------
# Main
# ----------------------------
if __name__ == "__main__":
    # INPUTS
    XML_IN = "0083_RFI.xml"
    CSV_MAP = "rinf_parameters.csv"
    TTL_OUT = "0083_RFI.ttl"

    # Load mappings
    classes, properties, property_formats = get_classes_and_properties(CSV_MAP)

    # Parse XML
    tree = ET.parse(XML_IN)
    root = tree.getroot()

    # Build graph
    g = Graph()
    g.bind("era", ERA)

    # Walk and build triples (object-by-object, recursively)
    walk_and_build(root, g, classes, properties, property_formats)

    # Serialize to Turtle
    merge_properties(g)
    g.serialize(TTL_OUT, format="turtle")
    print(f"✅ RDF written to {TTL_OUT}")
