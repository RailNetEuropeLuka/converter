import requests
from bs4 import BeautifulSoup
import csv

BASE_URL = "https://data-interop.era.europa.eu/era-vocabulary/rinf-appGuide/"
ERA_NS = "http://data.europa.eu/949/"

DATATYPE_MAP = {
    "string": "http://www.w3.org/2001/XMLSchema#string",
    "boolean": "http://www.w3.org/2001/XMLSchema#boolean",
    "integer": "http://www.w3.org/2001/XMLSchema#integer",
    "double": "http://www.w3.org/2001/XMLSchema#double",
    "any uri": "http://www.w3.org/2001/XMLSchema#anyURI",
    "concept": "http://www.w3.org/2009/08/skos-reference/skos.html#Concept",
    "wkt literal": "http://www.opengis.net/ont/geosparql#wktLiteral",
}

def normalize_datatype(value: str) -> str:
    if not value:
        return None
    return DATATYPE_MAP.get(value.strip().lower(), value)

def classify_entity(ent):
    """
    Inspect the <sup> badges to decide if this is a Class (C) or Property (DP/OP).
    Returns (is_class, is_property, type_tags_set)
    """
    is_class = False
    is_property = False
    tags = set()
    for s in ent.find_all("sup"):
        title = (s.get("title") or "").strip().lower()
        txt = (s.get_text(strip=True) or "").upper()
        if "class" in title or txt == "C":
            is_class = True
            tags.add("C")
        if "data property" in title or txt == "DP":
            is_property = True
            tags.add("DP")
        if "object property" in title or txt == "OP":
            is_property = True
            tags.add("OP")
    return is_class, is_property, tags

def next_dds_until_next_dt(start_dt):
    """Yield consecutive <dd> siblings immediately following a given <dt>, stopping at the next <dt>."""
    sib = start_dt.find_next_sibling()
    while sib and sib.name == "dd":
        yield sib
        sib = sib.find_next_sibling()
        if sib and sib.name == "dt":
            break

def parse_entities():
    resp = requests.get(BASE_URL)
    resp.raise_for_status()
    soup = BeautifulSoup(resp.text, "html.parser")

    results = []
    entities = soup.select("div.entity")

    for ent in entities:
        # Classify by badges
        is_class, is_property, _ = classify_entity(ent)

        # Title
        title_tag = ent.find("h3")
        title = title_tag.get_text(" ", strip=True) if title_tag else None

        # IRI
        iri = None
        iri_tag = ent.find("p")
        if iri_tag and "IRI" in iri_tag.get_text():
            iri = iri_tag.get_text(" ", strip=True).replace("IRI:", "").strip()

        # XML Names
        xml_names = []
        xml_dt = ent.find("dt", string=lambda s: s and "XML Name" in s)
        if xml_dt:
            for dd in next_dds_until_next_dt(xml_dt):
                name = dd.get_text(strip=True)
                if name:
                    xml_names.append(name)
        xml_name_str = ";".join(xml_names) if xml_names else None

        # Data Format
        data_format = None
        df_dt = ent.find("dt", string=lambda s: s and "Data Presentation" in s)
        if df_dt:
            dd = df_dt.find_next_sibling("dd")
            if dd:
                # Try to find links (class IRIs for OP)
                links = dd.find_all("a")
                if links:
                    iris = []
                    for link in links:
                        href = link.get("href")
                        if href:
                            frag = href.lstrip("#")
                            iris.append(ERA_NS + frag)
                    if iris:
                        data_format = ";".join(iris)
                else:
                    # Otherwise treat as literal datatype
                    df_value = dd.get_text(strip=True)
                    data_format = normalize_datatype(df_value)

        # Parameter of (subject classes → full URIs)
        parameter_of = []
        param_dt = ent.find("dt", string=lambda s: s and "Parameter of" in s)
        if param_dt:
            for dd in next_dds_until_next_dt(param_dt):
                link = dd.find("a")
                if link and link.get("href"):
                    frag = link.get("href").lstrip("#")
                    parameter_of.append(ERA_NS + frag)
        parameter_of_str = ";".join(parameter_of) if parameter_of else None

        # FILTERING:
        # - Keep ALL classes (C), regardless of XMLName
        # - For properties (DP/OP), keep ONLY if there is at least one XMLName AND an IRI
        if is_class:
            results.append({
                "parameter": title,
                "iri": iri,
                "xml_name": xml_name_str,
                "data_format": data_format,
                "parameter_of": parameter_of_str
            })
        elif is_property:
            if xml_name_str and iri:
                results.append({
                    "parameter": title,
                    "iri": iri,
                    "xml_name": xml_name_str,
                    "data_format": data_format,
                    "parameter_of": parameter_of_str
                })
        else:
            continue

    return results

def main():
    rows = parse_entities()
    print(f"Extracted {len(rows)} elements after filtering")

    with open("rinf_parameters.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(
            f,
            fieldnames=["parameter", "iri", "xml_name", "data_format", "parameter_of"]
        )
        writer.writeheader()
        writer.writerows(rows)

    print("✅ Saved to rinf_parameters.csv")

if __name__ == "__main__":
    main()
