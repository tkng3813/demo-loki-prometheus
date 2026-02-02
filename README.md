# Demo Loki Prometheus

A simple Python project to demonstrate Prometheus issue fixing capabilities.

## Features

- `slugify()` - Convert text to URL-friendly slugs
- `truncate()` - Truncate text to a maximum length
- `word_count()` - Count words in text

## Known Issues

The `slugify()` function has a bug where multiple consecutive spaces result in multiple hyphens instead of a single hyphen.

## Running Tests

```bash
pip install -r requirements.txt
pytest test_utils.py -v
```
