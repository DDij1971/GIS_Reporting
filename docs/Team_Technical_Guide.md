# Team Technical Guide

## Purpose

Detailed technical reference for the reporting solution used by FME.

## Runtime context

- FME workspace collects source data and builds feature attributes.
- User parameter JSON initializes reporting behavior.
- PythonCaller executes Report_GIS.py, which delegates to report_gis package.

## Detailed flow

1. Feature enters adapter with template path, output path, and JSON context.
2. Adapter injects static_map path when enabled.
3. Renderer builds strict Jinja2 environment.
4. Custom filters are registered: nl_getal, date, image, checked.
5. docxtpl renders DOCX.
6. dxpdf converts DOCX to PDF.
7. Status and diagnostics are mapped to feature attributes.

## FME to library mapping

Input attributes:
- template_file -> renderer template_path
- output_file -> renderer output_path
- context -> renderer context dict
- staticMap.create/static_map_file -> context.static_map

Output attributes:
- render_status
- render_error_type
- render_error_message
- docx_path
- pdf_path
- render_result (JSON blob for diagnostics)

## Template filter behavior

- nl_getal: Dutch decimal/thousand formatting.
- date: ArcGIS epoch milliseconds to local formatted date.
- image: validates path, corrects EXIF orientation, embeds InlineImage.
- checked: creates checkbox output with configurable placement.

## External documentation

- Jinja2 documentation: https://jinja.palletsprojects.com/
- Jinja2 template designer docs: https://jinja.palletsprojects.com/en/latest/templates/
- docxtpl documentation: https://docxtpl.readthedocs.io/

## Troubleshooting

- UndefinedError: template references missing context key.
- Missing PDF: verify dxpdf availability and write permissions.
- Missing images: verify attachment paths and supported extensions.
- Unexpected dates: verify epoch value is milliseconds.

## Operational notes

- Keep Report_GIS.py stable for FME workspace compatibility.
- Add new report behavior in src/report_gis first.
- Update smoke tests when output contract changes.

## Related operation documents

- FME validation checklist: docs/FME_Validation_Checklist.md
- Operations runbook: docs/Operations_Runbook.md
