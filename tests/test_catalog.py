"""Catalog search — no Qt needed."""

from glyphpop.catalog import ENTRIES, search


def test_catalog_has_all_kinds():
    kinds = {e.kind for e in ENTRIES}
    assert kinds == {"emoji", "nerd", "kaomoji"}


def test_search_otter():
    hits = search("otter")
    assert any(e.glyph == "🦦" for e in hits)


def test_search_shrug():
    hits = search("shrug")
    assert any("ツ" in e.glyph for e in hits)


def test_kind_filter():
    hits = search("", kind="kaomoji")
    assert hits
    assert all(e.kind == "kaomoji" for e in hits)
