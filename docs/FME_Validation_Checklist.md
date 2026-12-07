# FME Validation Checklist

This checklist is for smoke-level validation after changes in templates, FME workspace logic, or the reporting library.

## Preconditions

1. A known test feature set exists with deterministic expected output.
2. The template file referenced by template_file is accessible.
3. Output directory is writable by the FME runtime account.

## Runtime input checks

1. context contains all keys used by the template.
2. output_file resolves to a valid Windows path.
3. staticMap.create and static_map_file are consistent.
4. Attachment paths referenced in context exist for image fields.

## Execution checks

1. PythonCaller finishes without workspace errors.
2. render_status equals OK for expected-success features.
3. docx_path points to an existing DOCX file.
4. pdf_path points to an existing PDF file.
5. render_result contains status and paths.

## Error path checks

1. Remove one required context key and confirm render_status is ERROR.
2. Confirm render_error_type and render_error_message are populated.
3. Confirm failing features remain traceable in workspace logs.

## Regression checks

1. Baseline feature count equals output report count.
2. Report naming pattern remains stable across runs.
3. Existing templates still render after library changes.
4. Runtime duration remains within acceptable limits for baseline dataset.
