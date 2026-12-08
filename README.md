# Report GIS

Report GIS is a maintainable Python reporting library used from an FME PythonCaller.
It renders DOCX reports from Jinja-enabled templates and converts each report to PDF per feature.

## Python compatibility

- Supported interpreter range: Python >=3.10
- Validated with Python 3.13.16
- Primary Windows virtual environment: .venv

## Why this structure

The FME entry file is intentionally thin.
All report-specific behavior is implemented in reusable library modules under src/report_gis.
This minimizes risk in FME workspaces and keeps extension work isolated in Python modules.

## Repository structure

- Report_GIS.py: stable FME PythonCaller wrapper.
- src/report_gis: report library package.
- tests/smoke: baseline smoke tests.
- docs: architecture and operating documentation.
- presentations: presentation source material and generated PowerPoint files.

## Core flow

1. FME feature enters PythonCaller.
2. Adapter reads template path, output path, and JSON context.
3. Renderer builds Jinja2 environment and custom filters.
4. DOCX is rendered with docxtpl.
5. DOCX is converted to PDF with dxpdf.
6. Result attributes are written back to the feature.

## Local development

1. Install dependencies:
   pip install -e .[dev]
2. Run smoke tests:
   pytest -q

## FME integration contract

Expected feature attributes:
- template_file
- output_file
- context (JSON string)
- staticMap.create
- static_map_file (only when staticMap.create is true)

Produced feature attributes:
- render_status
- render_error_type
- render_error_message
- docx_path
- pdf_path
- render_result (JSON)

## Extending functionality

- Add or update template filters in src/report_gis/filters.py.
- Add preprocess or postprocess behavior in src/report_gis/renderer.py.
- Keep FME-facing behavior stable in src/report_gis/fme_adapter.py.

See docs in docs/ARCHITECTURE.md and docs/Team_Technical_Guide.md.

## Operational documentation

- docs/FME_Validation_Checklist.md
- docs/Operations_Runbook.md

## Presentation deliverables

- presentations/ICT_Manager_Presentation_NL.pptx
- presentations/End_User_Presentation_NL.pptx

## Release and versioning

- Changelog: CHANGELOG.md
- Release process: docs/Release_Process.md
- Git workflow: docs/Git_Workflow.md
- Git cheat sheet: docs/Git_Cheat_Sheet.md
