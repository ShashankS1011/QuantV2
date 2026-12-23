# SPDX-License-Identifier: MIT
# Copyright (c) 2026 The QuantV2 contributors

"""Offline tests for repository automation helper scripts."""

import importlib.util
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def load_script(name):
    path = ROOT / "scripts" / f"{name}.py"
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


pr_hygiene = load_script("check_pr_hygiene")
release_version = load_script("check_release_version")


def test_pr_hygiene_accepts_complete_human_pull_request():
    errors = pr_hygiene.hygiene_errors(
        title="fix(engine): handle empty input",
        body="Fixes #12\n\n- [x] Tests pass",
        author="contributor",
    )
    assert errors == []


def test_pr_hygiene_rejects_bad_title_missing_link_and_open_checklist():
    errors = pr_hygiene.hygiene_errors(
        title="Update stuff",
        body="- [ ] Tests pass",
        author="contributor",
    )
    assert len(errors) == 3


def test_pr_hygiene_exempts_dependabot_from_link_and_checklist():
    errors = pr_hygiene.hygiene_errors(
        title="chore(deps): bump example from 1 to 2",
        body="",
        author="dependabot[bot]",
    )
    assert errors == []


def test_pr_size_warning_threshold():
    assert pr_hygiene.size_warning(10, 5, 2) is None
    assert pr_hygiene.size_warning(900, 200, 2) is not None
    assert pr_hygiene.size_warning(10, 5, 51) is not None


def test_release_version_matches_citation():
    assert release_version.version_errors("v1.2.3", 'version: "1.2.3"\n') == []


def test_release_version_rejects_mismatch_and_missing_version():
    assert release_version.version_errors("v1.2.3", "version: 1.2.4\n")
    assert release_version.version_errors("v1.2.3", "title: QuantV2\n")
    assert release_version.version_errors("release-one", "version: 1.2.3\n")
