# Release Process

This document defines the release flow for Report GIS.

## Versioning

- Use Semantic Versioning: MAJOR.MINOR.PATCH.
- Update version in pyproject.toml.
- Add a new section in CHANGELOG.md.

## Pre-release checklist

1. Run smoke tests:
   python -m pytest -q
2. Confirm no editor diagnostics in repository files.
3. Validate documentation consistency:
   - README
   - ARCHITECTURE
   - Team technical guide
   - Reporting JSON contract
4. Execute one FME validation run using docs/FME_Validation_Checklist.md.

## Release steps

1. Create a release branch.
2. Bump version in pyproject.toml.
3. Update CHANGELOG.md with release notes.
4. Open PR and pass CI checks.
5. Merge PR to main.
6. Create git tag vX.Y.Z.
7. Publish GitHub release with changelog summary.

## Post-release checks

1. Verify tag and release notes are visible in GitHub.
2. Confirm latest commit hash matches release tag.
3. Run a baseline FME workspace execution and archive logs.
