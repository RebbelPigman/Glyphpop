"""Catalog search — no Qt needed."""

from collections import Counter

from glyphpop.catalog import ENTRIES, KINDS, search


def test_catalog_has_all_kinds():
    assert {e.kind for e in ENTRIES} == set(KINDS)


def test_no_duplicate_glyphs_within_kind():
    dupes = [k for k, n in Counter((e.kind, e.glyph) for e in ENTRIES).items() if n > 1]
    assert dupes == []


def test_nerd_glyphs_are_private_use():
    for e in ENTRIES:
        if e.kind == "nerd":
            assert len(e.glyph) == 1 and 0xE000 <= ord(e.glyph) <= 0xF8FF, e.name


def test_search_otter():
    assert search("otter")[0].glyph == "🦦"


def test_search_shrug():
    assert search("shrug")[0].glyph == "¯\\_(ツ)_/¯"


def test_empty_query_lists_every_kind():
    assert {e.kind for e in search("")} == set(KINDS)


def test_kind_filter():
    hits = search("", kind="kaomoji")
    assert hits
    assert all(e.kind == "kaomoji" for e in hits)


def test_multi_word_is_and():
    hits = search("heart red")
    assert [e.glyph for e in hits] == ["❤️"]


def test_unicode_name_searchable():
    # Not in our name/tags; comes from unicodedata ("FACE WITH TEARS OF JOY").
    assert any(e.glyph == "😂" for e in search("tears of joy"))


def test_exact_name_ranks_first():
    hits = search("star")
    assert hits[0].name == "star"


def test_case_and_whitespace_insensitive():
    assert search("  OTTER ") == search("otter")
