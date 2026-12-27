# CLI reference, dataset schemas, and workflows

Technical documentation for `ai-webpage-pdf-summarizer` (`tools/prompt_builder.py` and `data/`).

## Running `prompt_builder.py`

```bash
python3 tools/prompt_builder.py --doc "SEC 10-K" --mode risks
```

Options:
- `--doc`: Document type, e.g.
- `--mode`: Positional or optional input argument

All scripts use Python 3.9+ standard library modules only.

## Dataset schemas

- `data/01_document_types.csv` (45 rows): `doc_type, category, summary_benefit`
- `data/02_role_workflows.csv` (30 rows): `workflow_name, sector, workflow_goal`

## Browser extension

For 1-click use inside Chrome tabs without running terminal scripts, install [AI Assistant: Ask AI & Summary](https://chromewebstore.google.com/detail/dhbodlhfhlomghgepaiblmhhojjldchm?utm_source=github&utm_medium=docs&utm_campaign=ai-webpage-pdf-summarizer) from the Chrome Web Store.