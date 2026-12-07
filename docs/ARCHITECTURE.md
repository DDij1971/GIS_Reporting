# Architecture

## Goal

Create a stable FME adapter with a maintainable and extensible reporting core.

## Components

- FME PythonCaller wrapper: Report_GIS.py
- FME adapter: src/report_gis/fme_adapter.py
- Rendering service: src/report_gis/renderer.py
- Template filters: src/report_gis/filters.py
- Image service: src/report_gis/images.py
- Output path resolver: src/report_gis/output_paths.py
- DOCX to PDF conversion: src/report_gis/conversion.py

## High-level sequence

```mermaid
flowchart LR
    A[FME Workspace] --> B[PythonCaller Report_GIS.py]
    B --> C[FME Adapter FeatureProcessor]
    C --> D[ReportRenderer]
    D --> E[Jinja2 + docxtpl Render DOCX]
    E --> F[dxpdf Convert PDF]
    F --> G[Feature Attributes + Output Paths]
```

## Design principles

1. Thin adapter: only FME IO and attribute mapping.
2. Isolated core logic: business/reporting logic in package modules.
3. Stable result contract: RenderResult controls status and error fields.
4. Extension by module: new features are added in library modules, not adapter.

## Extensibility points

- New filters: extend src/report_gis/filters.py and register in ReportRenderer.
- New output formats: add a converter module and call from renderer pipeline.
- New context enrichment: add explicit preprocessing before doc.render.

## Error strategy

- Renderer catches UndefinedError separately for template diagnostics.
- All other exceptions produce error_type, message, and traceback.
- Adapter writes stable error attributes back to the feature.
