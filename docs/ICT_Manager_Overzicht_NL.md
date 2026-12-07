# ICT Manager Overzicht Reporting Module

## Doel

De reporting module levert per feature automatisch een Word-document en een PDF.
De FME workspace verzamelt data, bouwt context, en roept de PythonCaller aan.

## Hoog-over architectuur

```mermaid
flowchart LR
    A[Databronnen] --> B[FME Workspace]
    B --> C[Context JSON + Feature Attributes]
    C --> D[PythonCaller Adapter]
    D --> E[Reporting Library]
    E --> F[Jinja2 + docxtpl]
    F --> G[DOCX]
    G --> H[dxpdf]
    H --> I[PDF]
```

## Componentrollen

- FME Workspace: dataontsluiting, verrijking, parameterisatie.
- PythonCaller adapter: stabiele koppellaag met minimaal risico.
- Reporting library: alle templates, filters, renderlogica en uitbreiding.
- Jinja2/docxtpl: invullen en renderen van DOCX template.
- Pillow: correcte beeldoriëntatie via EXIF.
- dxpdf: DOCX naar PDF conversie.

## Waarom dit beheersbaar is

1. Wijzigingen voor nieuwe rapportwensen landen in de library, niet in de FME-koppeling.
2. Fouten worden uniform teruggegeven via vaste statusvelden.
3. Documentatie en smoke tests borgen overdraagbaarheid in het team.

## Belangrijkste risico's en beheersing

- Templatefouten (missende variabelen): StrictUndefined + foutdiagnostiek.
- Externe dependency-problemen: versiebeheer in pyproject.toml.
- Kennisconcentratie: technische teamdocumentatie en duidelijke modulegrenzen.
