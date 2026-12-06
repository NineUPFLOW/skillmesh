---
name: jupyter
description: Read, modify, execute, and convert Jupyter notebooks programmatically. Use when working with .ipynb files for data science workflows, including editing cells, clearing outputs, or converting to other formats.
license: MIT
triggers: [ipynb, jupyter]
metadata:
  origin: upstream
  source: OpenHands/extensions
  source_path: skills/jupyter/SKILL.md
  source_commit: fc9ff13a13e5cd588348ccc369b2b9ff37f53785
  source_url: "https://github.com/OpenHands/extensions/tree/fc9ff13a13e5cd588348ccc369b2b9ff37f53785/skills/jupyter"
  upstream_name: jupyter
  upstream_license: MIT
  attribution: OpenHands
  tier: core
  synced_at: "2026-12-06T11:42:45Z"
  upstream_tags: ipynb, jupyter
---

# Jupyter Notebook Guide

Notebooks are JSON files. Cells are in `nb['cells']`, each has `source` (list of strings) and `cell_type` ('code', 'markdown', or 'raw').

## Modifying Notebooks
```python
import json
with open('notebook.ipynb') as f:
    nb = json.load(f)
# Modify nb['cells'][i]['source'], then:
with open('notebook.ipynb', 'w') as f:
    json.dump(nb, f, indent=1)
```

## Executing & Converting
```bash
jupyter nbconvert --to notebook --execute --inplace notebook.ipynb  # Execute in place
jupyter nbconvert --to html notebook.ipynb      # Convert to HTML
jupyter nbconvert --to script notebook.ipynb    # Convert to Python
jupyter nbconvert --to markdown notebook.ipynb  # Convert to Markdown
```

## Finding Code
```bash
grep -n "search_term" notebook.ipynb
```

PowerShell equivalent:

```powershell
Select-String -Path notebook.ipynb -Pattern "search_term"
```

## Cell Structure
```python
# Code cell
{"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": ["code\n"]}
# Markdown cell
{"cell_type": "markdown", "metadata": {}, "source": ["# Title\n"]}
```

## Clear Outputs
```python
for cell in nb['cells']:
    if cell['cell_type'] == 'code':
        cell['outputs'] = []
        cell['execution_count'] = None
```
