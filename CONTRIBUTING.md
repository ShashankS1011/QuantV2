# Contributing to QuantEngine v2 (`QuantV2`)

Thank you for your interest in contributing to **QuantEngine v2**!

This repository is created and owned by **Ujan Ganguli** (`@UjanGanguli`) with **Shashank Singh** (`@ShashankS1011`) as Lead Developer & Core Maintainer. Every contribution helps improve open quantitative research tooling for NSE equities while respecting original authorship and project integrity.

## Governance & Attribution Safeguards

1. **Creator Attribution & Copyright Integrity**
   - Original copyright belongs to **Ujan Ganguli** (`Copyright (c) 2026 Ujan Ganguli`, see [LICENSE](LICENSE)).
   - Pull requests must not alter, remove, or weaken [LICENSE](LICENSE), [NOTICE](NOTICE), [AUTHORS.md](AUTHORS.md), or [CITATION.cff](CITATION.cff) without explicit approval from `@UjanGanguli`.
2. **Inbound Contribution Licensing (Developer Certificate of Origin)**
   - By submitting a pull request or patch to this repository, you certify that:
     - The contribution is your own original work, or you have full rights and permission to submit it under the project's [MIT License](LICENSE).
     - You agree that your submitted code and documentation will be distributed under the [MIT License](LICENSE).
   - Optionally sign off your commits with `git commit -s` (`Signed-off-by: Your Name <you@example.com>`).
   - Do **not** submit proprietary trading code, third-party copyleft snippets incompatible with MIT, API keys, credentials, or undisclosed non-public market data.

## Finding Something to Work On

We maintain an active backlog of **`good first issue`** items across bugs, features, and documentation (Issues #46, #51, and #63–#74).
- Browse open issues labelled [`good first issue`](https://github.com/UjanGanguli/QuantV2/issues?q=is%3Aissue+is%3Aopen+label%3A%22good+first+issue%22).
- Comment on any issue to claim it, and we will gladly assign it to you!

## Development Workflow

1. **Open or Pick an Issue First**: For new features or architectural changes, start with a GitHub Issue using our templates before writing a large PR so maintainers can align on scope.
2. **Fork and Branch**:
   ```bash
   git checkout -b feat/short-descriptive-name
   ```
3. **Set Up Environment**:
   ```bash
   python -m venv .venv
   # Windows: .venv\Scripts\Activate.ps1
   # macOS/Linux: source .venv/bin/activate
   pip install -r requirements.txt
   pip install -r requirements-dev.txt
   ```
4. **Code & Style Conventions**:
   - Target Python 3.11+ syntax and follow Ruff configuration in [pyproject.toml](pyproject.toml) (`line-length = 120`, rules `E`, `F`, `I`, `W`).
   - Keep quantitative logic decoupled in `quant_engine.py`, Yahoo Finance / I/O in `data_layer.py`, Plotly figures in `charts.py`, and UI rendering in `views/`.
   - Avoid look-ahead bias: signal-to-fill execution must respect next-bar execution timing (`next_open` / `next_close`).
   - **Zero-Emoji Rule**: Do not use emojis or pictographs in code, config, tests, or documentation (enforced by `test_no_emojis_or_pictographs_in_repo_files`).
5. **Run All Verification Checks Locally Before Opening a PR**:
   ```bash
   python -m ruff check .
   python -m py_compile quant_engine.py app.py charts.py data_layer.py views/__init__.py views/helpers.py views/single_stock.py views/cross_sectional.py views/news.py views/glossary.py
   python -m pytest -v --cov=. --cov-report=term-missing
   ```
   Unit tests run fully offline using synthetic OHLCV data and mocked network calls (`AppTest`).
6. **Submit a Pull Request**: Fill out `.github/PULL_REQUEST_TEMPLATE.md`, reference the linked issue (`Closes #...`), and keep PRs focused.

## Security Reports

Do **not** open public issues for security vulnerabilities. Report them privately via GitHub Security Advisories as described in [SECURITY.md](SECURITY.md).
