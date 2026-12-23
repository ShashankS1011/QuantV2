# SPDX-License-Identifier: MIT
# Copyright (c) 2026 The QuantV2 contributors

"""Verify that a release tag matches the version recorded in CITATION.cff."""

from __future__ import annotations

import re
import sys
from pathlib import Path

VERSION_PATTERN = re.compile(r"^version:\s*[\"']?([^\"'\s]+)[\"']?\s*$", re.MULTILINE)
TAG_PATTERN = re.compile(r"^v\d+\.\d+\.\d+(?:[-+][0-9A-Za-z.-]+)?$")


def citation_version(text: str) -> str | None:
    """Extract the top level version value from citation text."""
    match = VERSION_PATTERN.search(text)
    return match.group(1) if match else None


def version_errors(tag: str, citation_text: str) -> list[str]:
    """Return release version errors for a tag and citation text."""
    errors: list[str] = []
    if not TAG_PATTERN.match(tag):
        errors.append(f"Release tag must look like v1.2.3, got: {tag}")
        return errors
    recorded = citation_version(citation_text)
    if recorded is None:
        errors.append(
            "CITATION.cff has no version field. Add the release version before tagging."
        )
    elif recorded.lstrip("v") != tag.lstrip("v"):
        errors.append(
            f"Tag {tag} does not match CITATION.cff version {recorded}."
        )
    return errors


def main(argv: list[str]) -> int:
    if len(argv) != 2:
        print("Usage: python scripts/check_release_version.py v1.2.3")
        return 2
    citation_path = Path("CITATION.cff")
    try:
        citation_text = citation_path.read_text(encoding="utf-8")
    except OSError as error:
        print(f"::error::Could not read CITATION.cff: {error}")
        return 1
    errors = version_errors(argv[1], citation_text)
    for error in errors:
        print(f"::error::{error}")
    if not errors:
        print(f"Release tag {argv[1]} matches CITATION.cff")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
