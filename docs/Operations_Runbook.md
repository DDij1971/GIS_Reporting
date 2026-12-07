# Operations Runbook

## Objective

Operational guide for running and troubleshooting the FME reporting solution in production-like environments.

## Normal operation

1. FME workspace reads user parameter JSON.
2. Workspace queries parent and related layers.
3. Workspace prepares context and file attributes.
4. PythonCaller renders DOCX and converts to PDF.
5. Paths and status attributes are written back per feature.

## Monitoring points

1. Count of features processed versus expected count.
2. Ratio of OK/ERROR in render_status.
3. Presence of generated DOCX and PDF files.
4. Runtime trend over repeated runs.

## Common incidents

1. UndefinedError during rendering
Cause: template references missing context key.
Action: compare template placeholders with generated context keys.

2. PDF missing while DOCX exists
Cause: dxpdf conversion dependency or permissions.
Action: verify converter availability and write permissions.

3. Image insertion failures
Cause: invalid image path or unsupported extension.
Action: inspect context image fields and attachment extraction logic.

## Change protocol

1. Add new business rendering behavior in src/report_gis modules.
2. Keep Report_GIS.py and adapter contract stable.
3. Update smoke tests and documentation in same change set.
4. Execute FME validation checklist before release.

## Rollback strategy

1. Revert to previous tagged repository version.
2. Re-deploy known-good template versions.
3. Re-run baseline feature set to confirm service recovery.
