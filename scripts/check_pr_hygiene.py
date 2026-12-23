# SPDX-License-Identifier: MIT
# Copyright (c) 2026 The QuantV2 contributors

"""Check pull request title, linked issue, checklist and size from environment values."""

from __future__ import annotations

import os
import re
import sys

TITLE_PATTERN = re.compile(
    r"^(feat|fix|docs|test|tests|ci|chore|refactor|perf|build|revert)"
    r"(\([a-z0-9_./-]+\))?!?: .+",
    re.IGNORECASE,
)
LINKED_ISSUE_PATTERN = re.compile(
    r"\b(close[sd]?|fix(e[sd])?|resolve[sd]?)\s+#\d+\b",
    re.IGNORECASE,
)
UNCHECKED_PATTERN = re.compile(r"^\s*[-*]\s+\[\s\]\s+", re.MULTILINE)
BOT_AUTHORS = {"dependabot[bot]", "github-actions[bot]"}


def hygiene_errors(
    title: str,
    body: str,
    author: str,
    additions: int = 0,
    deletions: int = 0,
    changed_files: int = 0,
) -> list[str]:
    """Return hygiene errors. Size is reported by the caller as a warning."""
    errors: list[str] = []
    if not TITLE_PATTERN.match(title.strip()):
        errors.append(
            "Title must use Conventional Commits form, for example: fix(engine): handle empty input"
        )
    if author not in BOT_AUTHORS:
        if not LINKED_ISSUE_PATTERN.search(body or ""):
            errors.append("Body must link an issue with wording such as: Fixes #123")
        if UNCHECKED_PATTERN.search(body or ""):
            errors.append("Every checklist item in the body must be completed before merge")
    return errors


def size_warning(additions: int, deletions: int, changed_files: int) -> str | None:
    """Return a warning for unusually large pull requests."""
    changed_lines = additions + deletions
    if changed_lines > 1000 or changed_files > 50:
        return (
            f"Large pull request: {changed_lines} changed lines across "
            f"{changed_files} files. Consider splitting it for safer review."
        )
    return None


def _int_from_env(name: str) -> int:
    try:
        return int(os.environ.get(name, "0"))
    except ValueError:
        return 0


def main() -> int:
    additions = _int_from_env("PR_ADDITIONS")
    deletions = _int_from_env("PR_DELETIONS")
    changed_files = _int_from_env("PR_CHANGED_FILES")
    warning = size_warning(additions, deletions, changed_files)
    if warning:
        print(f"::warning::{warning}")
    errors = hygiene_errors(
        title=os.environ.get("PR_TITLE", ""),
        body=os.environ.get("PR_BODY", ""),
        author=os.environ.get("PR_AUTHOR", ""),
        additions=additions,
        deletions=deletions,
        changed_files=changed_files,
    )
    for error in errors:
        print(f"::error::{error}")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
