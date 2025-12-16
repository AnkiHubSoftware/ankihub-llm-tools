from pathlib import Path
from typing import Any

import llm
import yaml


TEMPLATES_DIR = Path(__file__).parent / "templates"


async def search_notes(query: str) -> list[dict[str, Any]]:
    """
    Search for Anki notes using semantic search.

    Args:
        query: The search query

    Returns:
        A list of dictionaries with the text, score, and anki_id of each result
    """
    from mixedbread import AsyncMixedbread

    async with AsyncMixedbread() as client:
        resp = await client.stores.search(
            query=query,
            store_identifiers=["ankingmed-anking-step-deck"],
            top_k=15,
        )
        return [
            {
                "score": c.score,
                "text": c.text,
                "anki_id": c.metadata.get("anki_id"),
            }
            for c in resp.data
        ]


def anki_template_loader(template_name: str) -> llm.Template:
    """
    Load Anki-related templates from YAML files.

    Available templates:
    - search: Search for relevant Anki notes based on input text
    """
    template_path = TEMPLATES_DIR / f"{template_name}.yaml"
    if not template_path.exists():
        available = [p.stem for p in TEMPLATES_DIR.glob("*.yaml")]
        raise ValueError(
            f"Template '{template_name}' not found. Available: {', '.join(available)}"
        )

    data = yaml.safe_load(template_path.read_text())
    return llm.Template(
        name=data.get("name", template_name),
        prompt=data.get("prompt"),
        system=data.get("system"),
        model=data.get("model"),
        options=data.get("options"),
        schema_object=data.get("schema_object"),
        tools=data.get("tools"),
        defaults=data.get("defaults"),
        fragments=data.get("fragments"),
        system_fragments=data.get("system_fragments"),
    )


@llm.hookimpl
def register_tools(register):
    register(search_notes)


@llm.hookimpl
def register_template_loaders(register):
    register("anki", anki_template_loader)
