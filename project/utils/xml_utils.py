def value_from_element(elem):
    """Prefer @Value; else use text; else None."""
    if "Value" in elem.attrib:
        return elem.attrib.get("Value")
    if elem.text and elem.text.strip():
        return elem.text.strip()
    return None


def looks_like_uri(val):
    """Check if a string looks like an HTTP/HTTPS URI."""
    return isinstance(val, str) and (val.startswith("http://") or val.startswith("https://"))
