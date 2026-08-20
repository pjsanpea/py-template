# py-template

A personal starting point for new Python/`uv` projects: lint, type-check, test, docs and CI
already wired up, so a new project starts productive instead of starting from an empty
folder. This is the answer to "how do I get a BNPP-workspace-style pre-configured
environment every time I start a project" for `uv`, which — unlike Conda — doesn't support
one shared environment across projects by design (every project gets its own isolated
`.venv`). Two things combine to give the same practical result:

1. **uv's global package cache** (`~/.local/share/uv` on Linux/macOS, `%LOCALAPPDATA%\uv\cache`
   on Windows) means any package you've ever installed in *any* project installs into a new
   project's `.venv` almost instantly, no re-download. You already have this for free.
2. **This repo** is the "always start from here" piece: a project with the standard dev
   stack already declared in `pyproject.toml`, so `uv sync` in a brand-new project gives you
   the same tools (ruff, mypy, pytest, pre-commit, mkdocs) every time, pinned the same way.

## Starting a new project from this template

Mark this repo as a GitHub template (already done if you used the setup below), then:

```bash
gh repo create my-new-project --template pjsanpea/py-template --clone
cd my-new-project
```

or without `gh`: click **"Use this template"** on the GitHub repo page, or `git clone` this
repo and `rm -rf .git && git init`.

### Rename the placeholder package

Everything is under the neutral name `app` — rename it for the new project:

1. `git mv src/app src/your_project_name`
2. In `pyproject.toml`: update `name`, `[tool.hatch.build.targets.wheel].packages`, and
   `[tool.ruff.lint.isort].known-first-party`
3. Update `tests/test_main.py`'s import and `docs/index.md`
4. `uv sync`

## What's included

| Tool | Purpose | Command |
|---|---|---|
| [ruff](https://docs.astral.sh/ruff/) | Lint + format | `uv run ruff check .` / `uv run ruff format .` |
| [mypy](https://mypy-lang.org/) | Type checking | `uv run mypy src` |
| [pytest](https://docs.pytest.org/) | Tests | `uv run pytest` |
| [pre-commit](https://pre-commit.com/) | Run the above on every commit | `uv run pre-commit install` (once per clone) |
| [mkdocs-material](https://squidfunk.github.io/mkdocs-material/) | Docs site | `uv run --group docs mkdocs serve` |
| GitHub Actions | CI: format-check → lint → test | `.github/workflows/ci.yml` |

`pyproject.toml` intentionally has no runtime dependencies and no app framework baked in —
add FastAPI, LangChain, whatever the project needs, per project. The `dev` and `docs`
dependency groups are what stays constant across projects.

## License

MIT — see [LICENSE](LICENSE).
