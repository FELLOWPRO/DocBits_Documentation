# Plan your DocBits API integration

This roadmap helps a system integrator connect a customer system to DocBits. It covers supplier and purchase-order data going into DocBits and processed documents and data going out. Use the [step-by-step API guide](import-and-export.md) for operations, examples and precautions.

![DocBits integration roadmap from setup to monitoring](../../.gitbook/assets/api-integration-overview-en.png)

| Stage | Owner | Deliverable |
| --- | --- | --- |
| 1. Agree on scope | Customer, DocBits administrator and integrator | Approved environments, organisation, datasets, document types, mapping and ownership. |
| 2. Connect | Administrator and integrator | Working test credentials and a successful read-only connection check. |
| 3. Load suppliers | Integrator and source-system owner | Mapped supplier file, successful import and verified supplier records. |
| 4. Load purchase orders | Integrator and source-system owner | Mapped headers and lines, linked suppliers and verified records. |
| 5. Upload documents, if needed | Integrator | Test document IDs and checked processing status. |
| 6. Deliver finished document data and files | Administrator and integrator | Agreed notification, retrieval and destination transfer with recorded outcomes. |
| 7. Test and operate | Customer and integrator | Accepted test evidence, schedule, monitoring and recovery ownership. |

## 1. Agree on scope and handoff

The customer owns the source and destination systems and their mappings. The integrator implements requests, transformations, retries and monitoring. Agree on DocBits assistance and responsibilities before implementation.

The DocBits administrator provides:

- Test and production API base URLs and Swagger URLs, and the intended organisation and optional sub-organisation IDs.
- A dedicated API key with the required permissions, delivered through an approved secret channel, plus the owner responsible for rotation and revocation.
- Document types, supplier and purchase-order datasets, field definitions and the relationship between supplier identifiers in both datasets.
- The agreed notification trigger, payload, receiver authentication and response contract; for file retrieval, the accepted token and filename selection.
- The support contact, environment restrictions and expected handling of failures.

The integrator records the mapping and validates assumptions with representative test data. Follow the [setup checklist](import-and-export.md#admin-and-integrator-checklist).

## 2. Connect and inspect Swagger

Open the Swagger URL for the selected environment, authorize using `X-API-KEY`, and make a read-only request to list document types. Confirm organisation scope and permissions before any write. See [connection and operation examples](import-and-export.md#before-you-start).

## 3. Map and load suppliers

Agree on stable supplier and customer identifiers, then map source fields to DocBits CSV columns. Import a small supplier batch, examine the response and read the records back. Confirm which source changes require an update and how to handle removed suppliers. See [supplier mapping and import](import-and-export.md#import-send-supplier-and-purchase-order-data).

## 4. Map and load purchase orders

After verifying suppliers, map each order header and line, including stable order and line IDs, supplier reference, quantities, units and prices. Repeat header values for multiple lines. Test a two-line order and check both lines and the supplier relationship in DocBits. Agree on initial load, delta updates and the treatment of removed or closed lines. See [the worked example and reconciliation](import-and-export.md#design-the-supplier-and-order-feed).

## 5. Upload documents if required

If the customer integration supplies documents to DocBits, submit a test file and save its returned document ID. Check processing status and errors independently. See [upload and status](import-and-export.md#upload-a-document-and-check-its-status).

## 6. Retrieve and deliver document data and files

Agree whether the integration receives a configured export webhook with document data or a separately configured finished-status notification with an ID. The contracts and timing differ. Build a receiver, retrieve the required data and file where applicable, map them to the destination and record each outcome by document ID. See [webhook and retrieval](import-and-export.md#export-receive-a-notification-and-retrieve-a-document).

## 7. Test, schedule and monitor

Test normal and repeated notifications, missing access, an invalid CSV, updates and downstream failures. Compare source records, DocBits results and destination records; record IDs, errors and recovery actions without logging secrets. Agree on import schedules, alert ownership, reconciliation, safe retries and how to recover missed work before production. See [read-back](import-and-export.md#read-back-and-reconcile) and [troubleshooting](import-and-export.md#troubleshooting).
