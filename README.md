# markdown-toc

📑 Generate beautiful Table of Contents for Markdown files.

A Python CLI tool that scans Markdown files, extracts headings, and generates Table of Contents in multiple formats.

## Why

Long Markdown documents (READMEs, documentation, articles) benefit from a table of contents. `md-toc` automatically generates, formats, and even injects TOCs directly into your files.

## Quick start

```bash
# Generate TOC and print to stdout
python main.py --input README.md

# Save TOC to file
python main.py --input README.md --output toc.md

# Generate HTML TOC
python main.py --input samples/artigo_grande.md --format html --output toc.html

# Generate numbered TOC
python main.py --input README.md --format numbered

# Inject TOC directly into the file (requires <!-- TOC --> marker)
python main.py --input README.md --inject

# Filter heading levels
python main.py --input README.md --min-level 2 --max-level 4

# JSON output for programmatic use
python main.py --input docs.md --format json
```

## Output formats

| Format | Description | Example |
|--------|-------------|---------|
| `markdown` | Bullet list with links | `- [Intro](#intro)` |
| `html` | Nested `<ul>`/`<li>` with `<a>` | `<li><a href="#intro">Intro</a>` |
| `json` | Hierarchical JSON tree | `{"texto": "Intro", "children": []}` |
| `numbered` | 1. / 1.1 / 1.1.1 style | `1. Introducao` |

## Features

- **Anchor generation**: GitHub-compatible anchors from heading text
- **Level filtering**: Include only specific heading levels (h2-h4, etc.)
- **Auto-injection**: Inject TOC into files using `<!-- TOC -->` marker
- **Hierarchical numbering**: Proper sub-section numbering (1, 1.1, 1.1.1)
- **Directory scanning**: Process entire doc directories
- **Unique anchors**: Handles duplicate heading names

## Project structure

```
markdown-toc/
├── main.py                 # CLI entry point
├── config.py               # Regex patterns and settings
├── core/
│   ├── scanner.py          # Heading extraction from .md files
│   ├── generator.py        # TOC generation (4 formats)
│   ├── anchors.py          # URL-friendly anchor generation
│   ├── numberer.py         # Hierarchical numbering (1, 1.1, etc.)
│   └── injector.py         # TOC injection into markdown files
├── samples/
│   ├── artigo_grande.md    # 300+ line article example
│   └── documentacao.md     # Project documentation example
├── tests/
│   └── test_toc.py
└── requirements.txt
```

## License

MIT — Guilherme Crepaldi
