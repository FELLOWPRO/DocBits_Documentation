# EDI Mappings

The EDI mapping pages are reference tables. Each row names a DocBits field, the EDI element (segment and position, for example `BIG02`) that usually supplies its value, and a short description. Rows marked "not mapped yet" have no source element in the reference. Use the tables when you prepare or review the transformation and extraction paths for an EDI document type; see [EDI settings](../README.md) for how EDI is configured.

To find the mapping hierarchy in the current application:

1. Open **Settings → Document Types** and find the document type you use for the electronic document, such as **Invoice**.
2. Select **E-Doc** in that document type's card. The next view groups the available mapping parts by electronic document format.
3. Find **EDI** in the format list and expand the group. The illustrated hierarchy contains **Structure Descriptor**, **Transformation**, **Preview**, and **Extraction Paths**. The columns show each part's name, status, type, version, and last modification date.

<figure><img src="../../../../../../../.gitbook/assets/dbdc226228-invoice-card-en-20261030.png" alt="English Invoice document type card with the E-Doc link in its footer"><figcaption>Select E-Doc on the relevant document type card. This example uses Invoice.</figcaption></figure>

<figure><img src="../../../../../../../.gitbook/assets/dbdc228-edi-hierarchy-en-20261030.png" alt="Expanded EDI mapping group with Structure Descriptor, Transformation, Preview and Extraction Paths, showing JSON and XSLT types"><figcaption>The expanded EDI group. The Status column shows whether a file is the Default or a Custom version for your organization.</figcaption></figure>

Open the page for the message type you work with:

* [EDI 810 (Invoice) Mapping](edi-810-invoice-mapping.md)
* [EDI 850 (Purchase Order) Mapping](edi-850-purchase-order-mapping.md)
* [EDI 855 (Purchase Order Acknowledgement) Mapping](edi-855-purchase-order-acknowledgement-mapping.md)
* [EDI 856 (Advance Shipment Notice) Mapping](edi-856-advance-shipment-notice-mapping.md)

The tables are illustrative. Check each mapping against your partner's implementation guide and test with a representative file before relying on it.
