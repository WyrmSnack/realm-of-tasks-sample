# Technical Ledger

Maintenance knowledge for the ChatGPT-to-Obsidian vault workshop.

## Dependencies

| Package | Version | Purpose |
|---------|---------|---------|
| pyyaml | >=6.0 | Load taxonomy.yaml for categorization |
| beautifulsoup4 | >=4.12.0 | Parse HTML exports (OpenAI format) |

Install: `pip install -r workspace/requirements.txt`

## Configuration

| Item | Location | Description |
|------|----------|-------------|
| Taxonomy | `workspace/ingestion/taxonomy.yaml` | Keyword→category mappings for rule-based categorization |
| Input | `workspace/input/` | Place ChatGPT exports here (JSON, HTML, MD) |
| Vault | `workspace/vault/` | Output Obsidian vault |

## Commands

| Command | Purpose |
|---------|---------|
| `python workspace/ingestion/run.py workspace/input -o workspace/ingestion/exchanges.jsonl -v` | Parse exports to JSONL |
| `python workspace/ingestion/categorize.py` | Categorize exchanges (reads exchanges.jsonl) |
| `python workspace/ingestion/to_vault.py` | Generate vault notes (reads categorized.jsonl) |
| `python workspace/ingestion/generate_mocs.py` | Regenerate MOCs |
| `python workspace/ingestion/pipeline.py` | Run full pipeline (ingest → categorize → to_vault → generate_mocs) |
| `python workspace/tools/validate_vault.py` | Validate vault notes |
| `python workspace/tools/search_vault.py "query"` | Search vault |
| `python workspace/tools/stats.py` | Vault statistics |
| `python workspace/tools/citation_benchmark.py` | Measure cited vs uncited paths in encyclopedia |
| `python workspace/tools/prioritize_uncited.py` | Rank uncited paths by lore value |
| `python workspace/tools/extraction_loop.py` | Get next extraction batch for synthesis |
| `python workspace/tools/bulk_add_citations.py` | Append uncited paths as (source: path) to Ch17 |
| `python workspace/tools/gather_elysia_paths.py` | Gather Elysia-related vault paths to elysia_paths.txt |

## Conventions

- **Filenames**: Hyphenated lowercase, no `# | ^ : % [ ]`
- **Tags**: Hierarchical `#category/subcategory` (e.g., `#topic/programming`, `#source/chatgpt`)
- **Frontmatter**: `tags`, `created`, `source`, `topic` on each note
- **Wikilinks**: Use `[[note-name]]` for internal links
- **Encyclopedia citations**: Use `(source: path)` format; multi-path citations use `;` not `,` (paths may contain commas)

## Troubleshooting

| Issue | Fix |
|-------|-----|
| `ImportError: beautifulsoup4` | Run `pip install beautifulsoup4` (needed for HTML parsing) |
| `ImportError: yaml` | Run `pip install pyyaml` (needed for categorization) |
| No files parsed | Ensure exports are in `workspace/input/` with .json, .html, or .md extension |
| Empty MOCs | Run `generate_mocs.py` after `to_vault.py` |
