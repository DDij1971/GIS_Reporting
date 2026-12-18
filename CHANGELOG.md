# Changelog

All notable changes to this project will be documented in this file.

The format is based on Keep a Changelog.
Versioning follows Semantic Versioning.

## [0.1.0] - 2026-12-07

### Added
- Refactored monolithic PythonCaller logic into reusable package modules under src/report_gis.
- Thin stable FME entrypoint in Report_GIS.py delegating to library adapter.
- Structured rendering pipeline with dedicated modules for filters, paths, images, conversion, and result contracts.
- Smoke tests for path resolution and template filter behavior.
- Architecture, operations, and technical documentation set.
- Management and end-user presentations in markdown and generated PowerPoint format.
- GitHub CI workflow for lint and smoke test validation.

### Changed
- Standardized feature output attributes through a stable render result contract.
- Improved local development compatibility by isolating runtime-specific FME imports.

## [0.1.1] - 2026-12-18
- parse_string function added to parse string with placeholders.