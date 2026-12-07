# ICT Manager Presentatie - Reporting Module

## Slide 1 - Doel en waarde

- Automatische rapportproductie per feature.
- Output in DOCX en PDF.
- Minder handwerk, meer consistente rapportage.

## Slide 2 - End-to-end proces

```mermaid
flowchart LR
    A[Data Source] --> B[FME Workspace]
    B --> C[JSON parameter + context]
    C --> D[PythonCaller]
    D --> E[report_gis library]
    E --> F[Jinja2/docxtpl]
    F --> G[DOCX]
    G --> H[dxpdf]
    H --> I[PDF]
```

## Slide 3 - Componentverantwoordelijkheden

- FME: dataverzameling, contextopbouw, orchestration.
- Adapter: feature IO en foutattribuut mapping.
- Library: renderlogica en uitbreidingen.
- Jinja2/docxtpl: template rendering.
- Pillow: afbeeldingrotatie.
- dxpdf: PDF-conversie.

## Slide 4 - Beheer en uitbreidbaarheid

- Nieuwe functionaliteit in librarymodules.
- Stabiele adapter voorkomt workspace-impact.
- Smoke tests beperken regressierisico.

## Slide 5 - Risico en beheersing

- Template mismatch: strict validatie + foutdetails.
- Dependency drift: pinning en releasebeheer.
- Kennisborging: teamhandleiding en code-docstrings.
