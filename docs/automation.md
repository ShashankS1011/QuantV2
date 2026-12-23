# Repository automation

This page records the automation added in files and the GitHub settings that a repository admin still needs to verify in the web interface. Settings cannot be applied by uploading these files alone.

## Added in files

| Automation | Use and advantage |
|---|---|
| CI Python 3.11 and 3.12 matrix | Catches version specific breakage before merge. |
| Read only workflow permissions and no persisted checkout credentials | Limits damage if a workflow step is compromised. |
| Concurrency cancellation on pull requests and job timeouts | Saves runner time and stops stuck jobs. |
| Ruff lint plus format check in one lint workflow | Keeps style consistent and removes duplicate lint work from CI. |
| Coverage floor, XML, HTML, JUnit and step summary | Makes test quality visible and blocks large coverage drops. |
| CodeQL Python and Actions with security extended queries | Finds code and workflow injection risks earlier. |
| Dependency review on pull requests | Blocks newly introduced high severity vulnerable dependencies. |
| Scheduled pip audit | Finds vulnerabilities in existing requirements even without a pull request. |
| Grouped Dependabot updates with cooldown and staggered days | Reduces pull request noise and avoids same day supply chain surprises. |
| Devcontainer Dependabot updates | Keeps the development image current. |
| Path based pull request labels | Speeds triage and review routing. |
| Pull request title, linked issue, checklist and size checks | Keeps history searchable and reviews focused. |
| Stale issue and pull request handling | Keeps the backlog honest while exempting pinned and security items. |
| YAML issue forms | Collects complete bug and feature details the first time. |
| Release verification, draft release, checksum, SBOM and provenance | Proves what was released and lets a maintainer inspect it before publishing. |
| Scheduled failure issues for CodeQL and security scan | Makes silent scheduled failures visible. |

## Admin settings to verify and enable

1. Create a ruleset for the main branch. Require a pull request, require conversation resolution, block force pushes and deletion, dismiss stale approvals, and require these checks after their first successful runs: Tests Python 3.11, Tests Python 3.12, Ruff lint and format, Dependency review, and Title, linked issue and checklist. Advantage: broken or unreviewed code cannot reach main by accident.
2. Require code owner review only if both owners can review each other. Advantage: sensitive files get a second pair of eyes without blocking the sole owner.
3. Enable secret scanning, push protection, Dependabot alerts, Dependabot security updates, and private vulnerability reporting. Advantage: leaked secrets and known vulnerable dependencies surface fast.
4. Create a release environment and add a required reviewer. Advantage: packaging a tagged release needs a deliberate human approval.
5. Set the default workflow token permission to read only, require approval for workflows from forks, and allow only verified action creators where practical. Advantage: third party code gets the least access possible.
6. Choose squash merging, enable auto delete of head branches, and enable auto merge only after required checks are trusted. Advantage: history stays readable and merged branches clean themselves up.
7. Create labels used by automation if they do not exist yet: documentation, tests, ci, dependencies, python, quant-engine, streamlit-ui, stale, bug, enhancement, pinned, security, help wanted, and good first issue. Advantage: label automation succeeds instead of warning.
8. Before the next release, add a version field to CITATION.cff that matches the planned tag, for example version: "1.0.0" for tag v1.0.0. Advantage: the release gate can prove the tag and citation metadata agree.
9. Pin third party actions to full commit SHAs after verifying each SHA from the action repository. Do not guess SHAs. Advantage: a moved tag cannot silently change workflow code.
10. Audit old open issues that automation has already implemented, then close duplicates with a comment linking the merged pull request. Advantage: contributors do not redo finished work.

## Files to delete when uploading

Delete the old Markdown issue templates after the YAML forms are uploaded, otherwise contributors will see duplicate choices:

- .github/ISSUE_TEMPLATE/bug_report.md
- .github/ISSUE_TEMPLATE/feature_request.md

## First run notes

- The pull request hygiene workflow reads its script from the base branch, so it becomes active for pull requests opened after this automation reaches main. Advantage: pull request code is never executed by the hygiene check.
- The labeler workflow uses pull_request_target without checking out pull request code. Advantage: labels work on fork pull requests without running untrusted code.
- Ruff format check may require one formatting pass over existing files. Advantage: after that pass, formatting stays consistent without manual debate.
- The coverage floor is set to 40 percent as a starting guard. Raise it gradually as tests improve. Advantage: coverage can only move in the right direction.
