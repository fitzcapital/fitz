# Fitz

Fitz is a terminal-first live system status dashboard.

## Install

```bash
python -m pip install .
fitz status
```

## Development

```bash
python -m pip install -e .
python -m pytest
```

## Homebrew

The Homebrew tap formula should point at:

- `https://github.com/fitzcapital/fitz.git`

Install target:

```bash
brew tap fitzcapital/tap
brew install --HEAD fitzcapital/tap/fitz
fitz status
```
