# Webhook

En test uniquement. Utilisez des variables locales et une clé de test. Après expiration du délai, vérifiez la réception avant de réessayer. Même avec HTTP 200, contrôlez erreurs et identifiant par fichier.

[Planifier votre intégration API DocBits](../../../advanced-functions-and-tools/api-integration/README.md) · [Importer et exporter des données avec l’API DocBits](../../../advanced-functions-and-tools/api-integration/import-and-export.md) · [OpenAPI](https://sandbox.api.docbits.com/docs)

## cURL

`https://sandbox.api.docbits.com/sandbox-api` · `DOCBITS_ORG_ID` · `DOCBITS_API_KEY` · `invoice.pdf`

```bash
curl --fail-with-body --max-time 60 \
  -H "X-API-KEY: ${DOCBITS_API_KEY:?}" \
  -F "org_id=${DOCBITS_ORG_ID:?}" \
  -F "files=@invoice.pdf;type=application/pdf" \
  "https://sandbox.api.docbits.com/sandbox-api/document/process_documents"
```

## Python · requests

```python
import os
import requests

with open("invoice.pdf", "rb") as pdf:
    result = requests.post(
        "https://sandbox.api.docbits.com/sandbox-api/document/process_documents",
        headers={"X-API-KEY": os.environ["DOCBITS_API_KEY"]},
        data={"org_id": os.environ["DOCBITS_ORG_ID"]},
        files={"files": ("invoice.pdf", pdf, "application/pdf")},
        timeout=(5, 60), allow_redirects=False,
    )
result.raise_for_status()
for item in result.json():
    if item.get("error") or not item.get("doc_id"):
        raise ValueError("Upload failed")
    print(item["doc_id"])
```

## Postman

* `POST https://sandbox.api.docbits.com/sandbox-api/document/process_documents`
* Headers → `X-API-KEY` → `{{DOCBITS_API_KEY}}`
* Body → form-data → `org_id` (Text) → `{{DOCBITS_ORG_ID}}`
* Body → form-data → `files` (File) → `invoice.pdf`

## GET · `doc_id` → `DOC_ID`

```bash
curl --fail-with-body --max-time 30 --get \
  -H "X-API-KEY: ${DOCBITS_API_KEY:?}" \
  --data-urlencode "org_id=${DOCBITS_ORG_ID:?}" \
  "https://sandbox.api.docbits.com/sandbox-api/document/status/by-id/${DOC_ID:?}"
```

```json
{"success": true, "status": "ready_for_validation", "name": "invoice.pdf", "is_locked": false}
```

```json
{"success": false, "message": "No record found"}
```

* `401 / 403` → `X-API-KEY` · `org_id`
* `400 / 422` → `form-data` · `org_id` · `files`
* `success: false` → `message` · `org_id` · `doc_id`


[Statut des documents](../dashboard/document-status.md) · [Diagnostic par symptôme](../../../practice/diagnosis.md)
