# Korte Uitleg Voor Gebruikers

## Wat doet de reporting module

De module maakt automatisch een rapport per object (feature) in twee vormen:
- Word-document (DOCX)
- PDF-document

## Welke input is nodig

- Een templatebestand.
- Een context met velden en waarden.
- Eventueel een statische kaart en bijlagen.

## Wat krijg je terug

- Pad naar DOCX.
- Pad naar PDF.
- Statusinformatie bij fouten.

## Wat betekent een foutmelding

- UndefinedError: template gebruikt veld dat niet in de context staat.
- Bestand niet gevonden: template, bijlage of outputpad klopt niet.
- PDF niet aangemaakt: conversiecomponent kon niet afronden.

## Waarvoor contact opnemen met het technische team

- Nieuwe templatevelden of logica.
- Nieuwe rapportvarianten.
- Structurele performance- of conversieproblemen.
