from rdflib import Literal, URIRef
from rdflib.namespace import XSD
from config import CONCEPT_BASE, DOCUMENT_BASE, context_id, ERA, SKOS_CONCEPT_IRI, GEOSPARQL_WKT
from hasher import sha1_encrypt
from .xml_utils import looks_like_uri


def normalize_boolean(val: str):
    """
    Normalize a variety of boolean encodings to Python bool.
    Supports: Y/N, YES/NO, TRUE/FALSE, 1/0.
    Returns (bool_value, ok_flag).
    """
    if val is None:
        return None, False
    s = val.strip().lower()
    if s in ("y", "yes", "true", "1"):
        return True, True
    if s in ("n", "no", "false", "0"):
        return False, True
    return None, False


def choose_object_for_datatype(val: str, dtypes: list, piri: str):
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
        bval, ok = normalize_boolean(val)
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
        return URIRef(val) if looks_like_uri(val) else Literal(val, datatype=XSD.anyURI)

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
