import csv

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
