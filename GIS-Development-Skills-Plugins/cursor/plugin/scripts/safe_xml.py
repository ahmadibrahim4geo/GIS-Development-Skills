#!/usr/bin/env python3
"""Safe XML string parsing without external-entity or DTD expansion.

Uses defusedxml.ElementTree when available and falls back to xml.parsers.expat
feeding ElementTree.TreeBuilder with DTD/entity handlers rejected explicitly.
"""

from __future__ import annotations

import xml.parsers.expat
from xml.etree import ElementTree as ET

try:
    import defusedxml.ElementTree as _DEFUSED_ET
except ImportError:
    _DEFUSED_ET = None


def parse_xml_safe(text: str) -> ET.Element:
    """Parse XML text after rejecting DOCTYPE/ENTITY declarations safely."""
    lower = text.casefold()
    if "<!doctype" in lower or "<!entity" in lower:
        raise ValueError("DTD and entity declarations are not accepted")
    if _DEFUSED_ET is not None:
        return _DEFUSED_ET.fromstring(text, forbid_dtd=True, forbid_entities=True, forbid_external=True)

    builder = ET.TreeBuilder()
    parser = xml.parsers.expat.ParserCreate(namespace_separator=" ")

    def _tag(name: str) -> str:
        if " " in name:
            uri, local = name.rsplit(" ", 1)
            return f"{{{uri}}}{local}"
        return name

    parser.StartElementHandler = lambda name, attrs: builder.start(_tag(name), {_tag(k): v for k, v in attrs.items()})
    parser.EndElementHandler = lambda name: builder.end(_tag(name))
    parser.CharacterDataHandler = builder.data

    def _reject(*_args, **_kwargs):
        raise ValueError("DTD and entity declarations are not accepted")

    parser.StartDoctypeDeclHandler = _reject
    parser.EntityDeclHandler = _reject
    parser.UnparsedEntityDeclHandler = _reject
    parser.ExternalEntityRefHandler = lambda *_a, **_k: False
    try:
        parser.Parse(text.encode("utf-8"), True)
    except xml.parsers.expat.ExpatError as exc:
        raise ET.ParseError(str(exc)) from exc
    return builder.close()
