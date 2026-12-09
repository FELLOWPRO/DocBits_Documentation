# Import and export data with the DocBits API

Use the DocBits API to import master data and to retrieve processed document data after a notification. Your integration sends the API requests and transfers the results to your destination system. The API's interactive Swagger documentation describes the operations available in your DocBits environment.

## Admin and integrator checklist

**DocBits administrator**

- Identify the production or sandbox environment, organisation and any sub-organisation, the document types, and the master-data datasets in scope. Provision a dedicated API key with the required document and master-data access and pass it through an approved secret channel. Plan ownership, rotation and revocation.
- Agree on the webhook contract and receiving endpoint, including authentication, payload, event trigger and failure handling. Test with non-production data first. Configure only the integration required for the agreed flow.
- Identify the intended original or processed file and attachments, the receiving-system mapping, and who monitors and resolves failures.

**Customer integrator**

- Store the key securely; restrict its use and avoid logging credentials or document contents. Confirm connectivity and access to the intended organisation and sub-organisation.
- Implement the receiver, API calls, mapping, downstream transfer, duplicate handling, error monitoring and recovery. Record document IDs and transfer outcomes for reconciliation.
- Verify the agreed trigger and payload in a test environment, then test upload, status, retrieval, file access, master-data import, read-back and destination transfer with representative records.

![Setup responsibilities for the DocBits API integration](../../.gitbook/assets/api-integration-setup-en.png)

## Before you start

1. Obtain the API base URL, Swagger/OpenAPI URL, an [API key](../../administration-and-setup/settings/global-settings/integration/api-key-management.md) and the organisation ID for your **test environment** from your DocBits administrator. Use the same environment and organisation for the webhook and API requests.
2. Give the integration account access to the relevant documents and master data. Store the key in a secret manager; do not put it in source code, screenshots or logs.
3. Open [production Swagger](https://api.docbits.com/docs), select **Authorize**, enter the API key itself under `X-API-KEY` without a `Bearer` prefix, and inspect each operation’s parameters and responses. DocBits API examples use the `X-API-KEY` header. The deployed Swagger contract takes precedence if an operation or field differs from the examples below.
4. Agree on the webhook destination and the exact notification contract with your DocBits contact. Confirm the finished-status trigger, authentication of the incoming notification, the document ID field, and the expected response and failure handling before implementing the receiver.

The examples below use `DOCBITS_API_BASE_URL`, `DOCBITS_API_KEY` and `DOCBITS_ORG_ID` as environment variables, and `DOC_ID` for the ID received in the notification. Set them to the values for your environment. The base URL must include any environment-specific path prefix; do not add a trailing slash.

For production, the API base URL is `https://api.docbits.com/prod-api`; the [production OpenAPI contract](https://api.docbits.com/prod-api/openapi.json) describes available operations. Use the URL provided by your administrator for other environments. Swagger is interactive: **Try it out** enables editing and **Execute** sends a real request to the selected environment.

To confirm connectivity and permissions with a read-only call:

```bash
curl --fail-with-body --get "$DOCBITS_API_BASE_URL/document_type/get_document_types" \
  --data-urlencode "org_id=$DOCBITS_ORG_ID" \
  -H "X-API-KEY: $DOCBITS_API_KEY"
```

A successful response contains `success: true` and a `data` array of document types; inspect the returned types and the response body. A successful connection alone does not establish access to every dataset or document.

## Find the operation

Paths below are relative to the API base URL. Dataset and document access depends on your organisation and permissions.

| Method and path | Required inputs | Use |
| --- | --- | --- |
| `GET /document_type/get_document_types` | Authenticated key | [Test the connection](#before-you-start) and list types. |
| `POST /document/process_documents` | Form: `org_id`, `files` | [Upload](#upload-a-document-and-check-its-status) one or more files. |
| `GET /document/status/by-id/{doc_id}` | Path `doc_id`, query `org_id` | [Check status](#upload-a-document-and-check-its-status). |
| `GET /document/by-id/{doc_id}` | Path `doc_id`, query `org_id` | [Retrieve extracted data](#export-receive-a-notification-and-retrieve-a-document). |
| `GET /master_data_lookup/get_dataset_types` | Authenticated key | [List datasets](#import-send-supplier-and-purchase-order-data). |
| `GET /master_data_lookup/get_dataset_fields` | Query `dataset_name` | [Inspect fields](#import-send-supplier-and-purchase-order-data). |
| `POST /master_data_lookup/import_data` | Form `data_type` and CSV in `file` or `csv_data` | [Import master data](#import-send-supplier-and-purchase-order-data). |
| `GET /master_data_lookup/get_data` | Query `data_type` | [Read a page](#read-back-and-reconcile). |
| `GET /master_data_lookup/download_csv` | Query `data_type`, set `delimiter` | [Download CSV](#read-back-and-reconcile). |
| `GET /resource/document/{doc_id}/{filename}` | Path `doc_id`, `filename`; query `token` for authentication | [Retrieve a file](#export-receive-a-notification-and-retrieve-a-document). |

## Upload a document and check its status

Upload is a separate inbound flow. With an approved test PDF `invoice.pdf`, send a multipart request. Repeat `files` for additional files. `org_id` and `files` are required; an optional `sub_org_id` must belong to the organisation.

```bash
curl --fail-with-body --request POST \
  "$DOCBITS_API_BASE_URL/document/process_documents" \
  -H "X-API-KEY: $DOCBITS_API_KEY" \
  -F "org_id=$DOCBITS_ORG_ID" \
  -F "files=@invoice.pdf;type=application/pdf"
```

The response is a list of per-file results; capture each returned `doc_id` and inspect each result for errors. A returned ID identifies the submitted document; it does not mean processing or export is complete. For retries, `X-Idempotency-Key` provides **best-effort** duplicate protection, not an exactly-once guarantee: the OpenAPI contract describes a Redis-backed, fail-open implementation. Track submissions and investigate uncertain outcomes before resending.

To inspect a known ID without retrieving the full extraction:

```bash
curl --fail-with-body --get \
  "$DOCBITS_API_BASE_URL/document/status/by-id/$DOC_ID" \
  --data-urlencode "org_id=$DOCBITS_ORG_ID" \
  -H "X-API-KEY: $DOCBITS_API_KEY"
```

An abbreviated successful response has this shape; actual status and filename depend on the document:

```json
{"success": true, "status": "<status>", "name": "<filename>", "is_locked": false}
```

A missing document can return `{"success": false, "message": "No record found"}`. Inspect the response body as well as the HTTP status. Poll only at an agreed rate and stop or escalate on an error or timeout. Do not change the document to finished as an acknowledgement of receipt.

## Export: receive a notification and retrieve a document

![Webhook notification and document retrieval flow](../../.gitbook/assets/api-integration-export-en.png)

**Distinguish the two webhook flows.** A configured DocBits export webhook can send transformed document data as JSON during export; it is not automatically an ID-only finished-status notification. It may run before the final finished status. Receive and acknowledge that request promptly, queue work asynchronously, and avoid waiting for finished within the request: the export may need your response before it can finish. For a finished-status notification containing an ID, agree and configure the specific trigger and payload with DocBits. Do not assume the standard export webhook has that contract. The administrative `POST /export-configurations/webhook` operation is a separate configuration contract; inspect its schema and permissions in Swagger before use.


The notification is a signal for your integration to retrieve the document. For a finished-document flow, configure the agreed webhook and use the document ID provided in the notification. The exact JSON structure and delivery behavior must be confirmed for your setup; do not assume that the notification itself contains the extracted data or the document file.

1. Receive and authenticate the notification according to the agreed contract. Extract the document ID and record it with the event for troubleshooting.
2. Retrieve the document using the ID and the organisation ID. URL-encode parameter values when constructing requests programmatically:

   ```bash
   curl --fail-with-body --get \
     "$DOCBITS_API_BASE_URL/document/by-id/$DOC_ID" \
     --data-urlencode "org_id=$DOCBITS_ORG_ID" \
     -H "X-API-KEY: $DOCBITS_API_KEY"
   ```

3. Inspect the response in your environment's Swagger and compare the extracted header fields, tables, document type and status with the document in DocBits. Proceed with the finished-document export only if the returned status is the expected finished status; investigate unexpected statuses. Map the fields required by your receiving system. Check the response body for errors, including `success: false` even when the HTTP status is 200. A successful HTTP response alone does not establish that the downstream transfer succeeded.
4. For a document file, inspect `GET /resource/document/{doc_id}/{filename}` in Swagger. It takes `token`, `org_id` and optional `download` query parameters and returns a file stream. This route validates the query token through the same token validator used by API-key header authentication; the `X-API-KEY` header alone is not read by this file route. Confirm the accepted credential and exact filename for your environment with DocBits. For a test with an approved token and filename, set `DOCBITS_FILE_TOKEN` and export `DOCBITS_FILENAME` as an environment variable, then URL-encode the path component before constructing the URL:

   ```bash
   ENCODED_FILENAME=$(python3 -c 'import os, urllib.parse; print(urllib.parse.quote(os.environ["DOCBITS_FILENAME"], safe=""))')
   curl --fail-with-body --get \
     "$DOCBITS_API_BASE_URL/resource/document/$DOC_ID/$ENCODED_FILENAME" \
     --data-urlencode "org_id=$DOCBITS_ORG_ID" \
     --data-urlencode "token=$DOCBITS_FILE_TOKEN" \
     --data-urlencode "download=true" \
     --output downloaded-document
   ```

   Query credentials may appear in client process arguments, proxy logs, browser history and monitoring; restrict and redact them. Confirm which file represents the original or processed document and whether attachments are needed. The implementation can try alternate file paths, so verify the returned content rather than inferring its provenance from the requested name.
5. Transfer the data and file to your destination and record the result against the DocBits document ID. Make your receiver and downstream transfer resilient to duplicate notifications; check whether the destination already contains the document before repeating a transfer.

Test a known finished document end to end. Compare its ID and extracted values in DocBits, the webhook, API response and destination. Also test a missing or unauthorized document, a temporary destination failure and a repeated notification. Agree how missed or failed notifications are identified and recovered; do not assume a particular DocBits retry policy.

## Import: send supplier and purchase order data

![Master-data import and verification flow](../../.gitbook/assets/api-integration-import-en.png)

The master-data import accepts CSV as multipart form data. The calling system supplies the data; DocBits does not pull it from the source system in this flow. The import uses the organisation associated with the authenticated API key; an optional `sub_org_id` selects a sub-organisation where permitted. In Swagger, find `POST /master_data_lookup/import_data` and check its schema and supported types for your environment.

| Form field | Purpose |
| --- | --- |
| `data_type` | Select `supplier` or `purchase_order`. |
| `file` | CSV file to import. Leave `csv_data` empty when using a file: a non-empty `csv_data` takes precedence. |
| `delimiter` | CSV separator: `,` or `;`. Set it to match the file. |
| `replace_all` | Defaults to `false`. `true` removes existing data of the selected type before import; for suppliers and purchase orders this can affect the organisation's existing records. Do not use it for an incremental import. |
| `on_conflict` | Defaults to `REPLACE`; `IGNORE` skips existing records where supported. This does not prevent deletion when `replace_all=true`. Confirm the behavior in your deployed version. |
| `sub_org_id` | Optional sub-organisation scope. Confirm the intended scope and access with your administrator. |

First discover the available datasets and fields. For example, list datasets and then inspect the supplier dataset:

```bash
curl --fail-with-body --get "$DOCBITS_API_BASE_URL/master_data_lookup/get_dataset_types" \
  -H "X-API-KEY: $DOCBITS_API_KEY"
curl --fail-with-body --get "$DOCBITS_API_BASE_URL/master_data_lookup/get_dataset_fields" \
  --data-urlencode "dataset_name=supplier" \
  -H "X-API-KEY: $DOCBITS_API_KEY"
```

If a sub-organisation is in scope, add `--data-urlencode "sub_org_id=$DOCBITS_SUB_ORG_ID"` to applicable GET requests and include `-F "sub_org_id=$DOCBITS_SUB_ORG_ID"` in the import. Confirm dataset names, field mapping and permissions in your own environment.

### Design the supplier and order feed

Start by defining stable identifiers and how each source field maps to DocBits. Import suppliers before orders and verify the corresponding supplier is present. Agree with your DocBits administrator how the order's `supplier_id` refers to the supplier in your configuration; do not assume a source ERP identifier automatically matches. A typical mapping plan is:

| Source value | Supplier CSV | Purchase-order CSV | Integration check |
| --- | --- | --- | --- |
| Supplier identifier | `supplier_number` | `supplier_id` | Confirm the identifier relationship in DocBits before importing orders. |
| Supplier name | `supplier_name` | `supplier_name` | Keep names consistent with the identified supplier. |
| Company/customer identifier | `customer_number` | As agreed for your mapping | Keep organisation and company scope consistent. |
| Order identifier | — | `purchase_order_number` | Use a stable value and repeat it for every line. |
| Line identifier | — | `line_number` | Use a stable distinct value per order line. |
| Item, quantity, unit and price | — | `item_id`, `quantity`, `unit_of_measure`, `unit_price` | Map source units and decimals and verify matching in DocBits. |

For an initial load, test a small batch, validate records and expand in controlled batches. For recurring updates, send changed records with `replace_all=false`, and select the conflict behavior deliberately. `REPLACE` is not a partial PATCH: the importer assigns mapped values from the supplied row, so omitted fields can overwrite existing values with empty values. Send a complete agreed record for updates and test against your deployed version. Existing purchase-order lines omitted from a later CSV are not automatically deleted by this importer; agree and test a separate lifecycle strategy for removed or closed lines. Avoid `replace_all=true` for a delta: it deletes the selected existing dataset before loading, even with `IGNORE`.

Start with a small, approved test file. For example, save the following as `suppliers.csv`, replacing the fictional values with suitable test data:

```csv
customer_number,supplier_number,supplier_name,country_code
TEST-CUSTOMER,SUP-001,Example Supplier,DE
```

Send it with an incremental import:

```bash
curl --fail-with-body --request POST \
  "$DOCBITS_API_BASE_URL/master_data_lookup/import_data" \
  -H "X-API-KEY: $DOCBITS_API_KEY" \
  -F "data_type=supplier" \
  -F "file=@suppliers.csv;type=text/csv" \
  -F "delimiter=," \
  -F "replace_all=false" \
  -F "on_conflict=REPLACE"
```

For a purchase order, create a separate CSV, for example `purchase-orders.csv`. Each row represents an order line. The first row for an order supplies its header values; repeat the same order number and consistent header values for every line. These are illustrative fields, not a complete production mapping:

```csv
purchase_order_number,supplier_id,supplier_name,line_number,item_id,description,quantity,unit_of_measure,unit_price,currency
PO-001,SUP-001,Example Supplier,10,ITEM-001,Example item,2,EA,12.50,EUR
PO-001,SUP-001,Example Supplier,20,ITEM-002,Second item,1,EA,5.00,EUR
```

Send this purchase order using:

```bash
curl --fail-with-body --request POST \
  "$DOCBITS_API_BASE_URL/master_data_lookup/import_data" \
  -H "X-API-KEY: $DOCBITS_API_KEY" \
  -F "data_type=purchase_order" \
  -F "file=@purchase-orders.csv;type=text/csv" \
  -F "delimiter=," \
  -F "replace_all=false" \
  -F "on_conflict=REPLACE"
```
 Consult the [CSV field reference](../importing-supplier-and-purchase-order-data-into-docbits-from-csv-files.md#csv-specifications-for-purchase-order) and obtain the complete field mapping for your organisation, especially supplier identifiers, units, statuses and line identifiers. Verify the created header and each line in DocBits before automating further imports.

For a new two-line purchase order, the implementation counts the header and both lines as three inserted records. The import returns a JSON success flag and message, for example for one newly inserted supplier, `{"success": true, "message": "Record(s) inserted: 1,  updated: 0 successfully"}`; the counts are in the message. Inspect the response body as well as the HTTP status, including any success flag, errors and inserted/updated counts. Check the actual supplier or purchase order and its lines in DocBits, then repeat a controlled import to verify the chosen conflict behavior. Preserve source identifiers and compare counts so that failed or incomplete batches can be investigated. Schedule further imports in the customer integration only after the mapping and update behavior have been verified.

### Read back and reconcile

Retrieve the first page of supplier records; use `purchase_order` to inspect orders. Increase `skip` by the page size until all relevant pages have been checked. Use the same organisation and, where applicable, sub-organisation as the import. Compare stable IDs and actual fields, not just row counts. Confirm filtering and response structure in your environment's Swagger; master-data reads can be cached.

```bash
curl --fail-with-body --get "$DOCBITS_API_BASE_URL/master_data_lookup/get_data" \
  --data-urlencode "data_type=supplier" \
  --data-urlencode "skip=0" \
  --data-urlencode "limit=10" \
  -H "X-API-KEY: $DOCBITS_API_KEY"
```

For a CSV snapshot, the following operation writes the response to a local file; select the appropriate dataset and delimiter. The checked implementation caps this export at 100,000 records. Use paginated `get_data` for larger reconciliations. Check the contents and scope before using it as reconciliation evidence:

```bash
curl --fail-with-body --get "$DOCBITS_API_BASE_URL/master_data_lookup/download_csv" \
  --data-urlencode "data_type=supplier" \
  --data-urlencode "delimiter=," \
  -H "X-API-KEY: $DOCBITS_API_KEY" \
  --output suppliers-export.csv
```

## Troubleshooting

| Symptom | Check |
| --- | --- |
| Authentication or access error | Base URL, environment, key, organisation and permissions; confirm the operation's authentication in Swagger. |
| Document not found | The ID from the notification, organisation, environment and document access. |
| CSV rejected or only one column detected | File encoding, header names and the selected delimiter. Leave `csv_data` empty when sending a file. |
| Import accepted but data is missing or unexpected | Response body and counts, organisation/sub-organisation, field mapping and conflict setting; inspect records in DocBits. |
| Notification received but destination is empty | Correlate by document ID; check retrieval, mapping and destination transfer separately. |

For support, provide the environment, operation, timestamp, document or batch identifier and a sanitized error response. Do not share API keys or unredacted sensitive document data. Integration implementation and assistance are subject to the agreed scope of services.

## Verification scope

The operation paths and parameters were checked against the published production OpenAPI contract and the implementation. The examples have not been executed against a customer organisation with live credentials; validate credentials, permissions, webhook behavior and file selection in your test environment.
