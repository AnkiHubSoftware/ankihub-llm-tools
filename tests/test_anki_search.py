import pytest

import llm_anki_search


def test_template_loader_search():
    template = llm_anki_search.anki_template_loader("search")
    assert template.name == "anki-search"
    assert template.model == "gpt-5"
    assert template.tools == ["search_notes"]
    assert template.schema_object is not None
    assert "results" in template.schema_object["properties"]


def test_template_loader_invalid():
    with pytest.raises(ValueError) as exc_info:
        llm_anki_search.anki_template_loader("nonexistent")
    assert "nonexistent" in str(exc_info.value)
    assert "Available" in str(exc_info.value)


def test_search_notes_is_async():
    import asyncio
    assert asyncio.iscoroutinefunction(llm_anki_search.search_notes)


def test_register_tools():
    registered = []

    def register(tool, name=None):
        registered.append((tool, name))

    llm_anki_search.register_tools(register)
    assert len(registered) == 1
    assert registered[0][0] == llm_anki_search.search_notes


def test_register_template_loaders():
    registered = []

    def register(prefix, loader):
        registered.append((prefix, loader))

    llm_anki_search.register_template_loaders(register)
    assert len(registered) == 1
    assert registered[0][0] == "anki"
    assert registered[0][1] == llm_anki_search.anki_template_loader
