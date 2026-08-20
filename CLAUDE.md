# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this repository is

A template repository (GitHub "template" flag set), not an application. It exists to be
cloned as the starting point for new `uv`-based Python projects. See `README.md` for the
full rationale and the rename checklist. Do not add application logic or runtime
dependencies here — this repo should stay generic; project-specific code belongs in the
repos created *from* it.

## Commands

```bash
uv sync                        # install dev + docs groups
uv run ruff format . / --check .
uv run ruff check .
uv run mypy src
uv run pytest
uv run pre-commit install      # once per clone, to run the above on every commit
uv run --group docs mkdocs serve
```

## Structure

- `src/app/` — the placeholder package. Deliberately named `app`, not something
  project-specific — it's the thing every new project renames first (see README).
- `pyproject.toml` — `dependencies = []` on purpose; `[dependency-groups] dev`/`docs` hold
  the tooling that should stay constant across every project started from this template.
- `.github/workflows/ci.yml` — format-check → lint → test only (no Docker build/deploy,
  since this template has no runtime app to containerize).
