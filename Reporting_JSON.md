# Reporting JSON Contract

This document describes the FME user parameter JSON used to initialize the reporting process.

## Scope and usage

- The JSON is read in the FME workspace before the PythonCaller stage.
- The workspace resolves source data, attachments, and template selections.
- The PythonCaller receives a prepared feature context via the `context` attribute.

The Python package in this repository does not parse the full user parameter JSON directly.
It consumes the processed context and file attributes produced by FME.

## Versioning

- Contract name: Reporting
- Current documented version: 0.1.0
- Type: object

## Field reference

| Field | Type | Required | Description | Rules |
|---|---|---|---|---|
| `bufferDistance` | integer | Yes | Buffer size around parent feature. | Unit: meters |
| `staticMap` | object | Yes | Static map configuration. |  |
| `staticMap.create` | boolean | Yes | Enable static map generation. |  |
| `staticMap.label` | string | Yes | Label shown on static map. |  |
| `staticMap.imageHeight` | integer | Yes | Static map pixel height. | Default: 300 |
| `staticMap.imageWidth` | integer | Yes | Static map pixel width. | Default: 400 |
| `staticMap.scale` | integer | Yes | Map scale value. |  |
| `featureLayerUrl` | string | Yes | Parent feature layer URL. | ArcGIS feature service layer URL |
| `outputReportBaseName` | string | Yes | Base output name template. | Supports placeholders such as `{objectid}` |
| `relatedLayers` | array of object | Yes | Related layer definitions. |  |
| `relatedLayers[].featureLayerUrl` | string | Yes | Child feature layer URL. | ArcGIS feature service layer URL |
| `relatedLayers[].keyField` | string | Yes | Child key field used for joins. |  |
| `relatedLayers[].name` | string | Yes | Related layer alias used in templates. | Must match template expectations |
| `relatedLayers[].parentKeyfield` | string | Yes | Parent key field used for joins. |  |
| `relatedLayers[].whereClause` | string | Yes | Additional SQL filter on child layer. | Applied on top of key field relation |
| `relatedLayers[].downloadAttachments` | boolean | No | Download child attachments. | Default: true |
| `templateDoc` | string | Yes | DOCX template file name/path reference. | Must resolve in workspace runtime |
| `whereClause` | string | Yes | SQL filter for parent layer query. |  |
| `downloadAttachments` | boolean | No | Download parent attachments. | Default: true |

## Example

```json
{
  "bufferDistance": 0,
  "staticMap": {
    "create": false,
    "label": "Site map",
    "imageHeight": 300,
    "imageWidth": 400,
    "scale": 0
  },
  "featureLayerUrl": "https://example.com/arcgis/rest/services/MyService/FeatureServer/0",
  "outputReportBaseName": "report_{objectid}",
  "relatedLayers": [
    {
      "featureLayerUrl": "https://example.com/arcgis/rest/services/MyService/FeatureServer/1",
      "keyField": "parent_id",
      "name": "inspections",
      "parentKeyfield": "id",
      "whereClause": "status = 'active'",
      "downloadAttachments": true
    }
  ],
  "templateDoc": "inspection_report.docx",
  "whereClause": "1=1",
  "downloadAttachments": true
}
```

## Mapping to PythonCaller input

After FME preprocessing, the PythonCaller expects these runtime attributes:

- `template_file`
- `output_file`
- `context` (JSON string)
- `staticMap.create`
- `static_map_file` (when static map generation is enabled)

The `output_file` can contain placeholders in `{name}` format. Placeholders are resolved against `context` by the output path parser in the reporting library.

## Validation recommendations in FME

1. Validate that `templateDoc` resolves to an existing DOCX template.
2. Validate that required keys for template rendering are present in generated `context`.
3. Validate that output base names do not produce invalid Windows file names.
4. Validate that static map files exist when `staticMap.create = true`.
