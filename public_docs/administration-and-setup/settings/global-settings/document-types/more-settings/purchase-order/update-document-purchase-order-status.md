# Update Document Purchase Order Status

**Update Document Purchase Order Status** keeps the purchase order status that is shown on the dashboard in step with the order. When the status of the linked purchase order changes, the **PO Status** value of the document changes with it, so users can see on the dashboard whether the order is still open, received or closed without opening the document.

The switch is configured per document type. To see the PO status on the dashboard, the field must also be available and visible as a column.

You need administrator access to edit document type settings. A purchase order must be linked to the document before its status can be updated.

## Turn on the setting

1. Open **Settings → Document Processing → Document Types**.
2. Find the document type used for the PO-linked documents, such as **Invoice**, and select the gear on its card to open **More Settings**.
3. Expand **Purchase Order**. Find **Update Document Purchase Order Status** and turn it on. The help icon next to the switch explains the option in the application.

<figure><img src="../../../../../../.gitbook/assets/dbdc125_document_types_en.png" alt="Document Types page with the Invoice card and its More Settings gear"><figcaption>Open the settings for the document type you use.</figcaption></figure>

<figure><img src="../../../../../../.gitbook/assets/dbdc125_po_settings_en.png" alt="Purchase Order section of More Settings with Update Document Purchase Order Status switch"><figcaption>The status update switch in the Purchase Order settings.</figcaption></figure>

## Show a PO status on the dashboard

1. Return to the dashboard and select the gear above the document table.
2. Open **Columns settings** from the **Advanced settings** menu.
3. Select **Add field from document type**, choose the document type, and search for **PO Status**. If that field is available, select it, choose **Add to visible columns**, then select **Done**.

The column dialog contains **Hidden columns** and **Visible columns**. Use the arrows to move a selected column between them. See [Change Document Columns](../../../../../../end-user-and-partner-section/end-user-section/dashboard/change-document-columns.md) for the full column guide. If **PO Status** is absent for the selected type, ask an administrator to check its field and lookup configuration; the display switch alone does not create a missing field.

<figure><img src="../../../../../../.gitbook/assets/dbdc125_dashboard_columns_en.png" alt="Dashboard Columns settings dialog with Hidden columns, Visible columns, and Add field from document type"><figcaption>Choose which columns appear in the dashboard.</figcaption></figure>

## Check the purchase order lookup

In **Settings → Document Processing → Document Types → Fields → Master Data Settings**, expand **Lookup Master Data**, then **Purchase Order Header**. Check that the required PO field mapping exists and that the relevant lookup has **Auto Trigger** when automatic lookup is needed. The screenshot below shows the configuration list. A red cross means that **Auto Trigger** is off for that row.

<figure><img src="../../../../../../.gitbook/assets/dbdc125_lookup_po_header_en.png" alt="Purchase Order Header lookup configuration showing Searchable and Auto Trigger status for each field"><figcaption>Check the actual lookup rows for the document type.</figcaption></figure>

For help setting up a lookup, see [Fuzzy Data Configuration with Master Data](../../../../../setup/document-types/fuzzy-data-configuration-with-master-data.md).

## Verify with a known document

Use a document that is linked to a test purchase order. Change that purchase order's status through your normal process, refresh the dashboard, and check the **PO Status** column of the document. If the status does not update, check the document's PO link, the lookup configuration, and whether the field was added to the dashboard.
