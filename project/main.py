import xml.etree.ElementTree as ET
from rdflib import Graph
from config import ERA
from mappings import get_classes_and_properties
from rdf import walk_and_build, merge_properties


def main():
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

    # Walk and build triples
    walk_and_build(root, g, classes, properties, property_formats)

    # Merge and serialize
    merge_properties(g)
    g.serialize(TTL_OUT, format="turtle")
    print(f"✅ RDF written to {TTL_OUT}")


if __name__ == "__main__":
    main()
