# llm-anki-search

[![PyPI](https://img.shields.io/pypi/v/llm-anki-search.svg)](https://pypi.org/project/llm-anki-search/)
[![Tests](https://github.com/andrewsanchez/ankihub-llm-tools/actions/workflows/test.yml/badge.svg)](https://github.com/andrewsanchez/ankihub-llm-tools/actions/workflows/test.yml)
[![License](https://img.shields.io/badge/license-Apache%202.0-blue.svg)](https://github.com/andrewsanchez/ankihub-llm-tools/blob/main/LICENSE)

LLM tools for searching AnkiHub notes using semantic search.

## Installation

```bash
llm install llm-anki-search
```

## Usage

### Using the template

The plugin provides an `anki:search` template that searches for relevant Anki notes based on input text:

```bash
llm -t anki:search "The citric acid cycle is a series of chemical reactions..."
```

### Using the tool directly

You can also use the `search_notes` tool directly in chat or with other templates:

```bash
llm chat -T search_notes
```

Or reference it in your own templates:

```yaml
name: my-template
tools:
  - search_notes
prompt: |
  Find notes related to: $input
```

## Configuration

The plugin requires a [Mixedbread](https://mixedbread.ai/) API key. Set it via environment variable:

```bash
export MIXEDBREAD_API_KEY=your-api-key
```

## Development

Install for development:

```bash
git clone https://github.com/andrewsanchez/ankihub-llm-tools
cd ankihub-llm-tools
pip install -e '.[test]'
```

Run tests:

```bash
python -m pytest
```

## License

Apache 2.0
