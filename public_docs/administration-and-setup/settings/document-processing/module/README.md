# Module

<figure><img src="../../../../.gitbook/assets/site-extra-modules-order-finance-en.png" alt="Order and finance modules in their existing configuration."><figcaption><p>Order and finance modules in their existing configuration.</p></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/site-extra-modules-document-integration-en.png" alt="Document-integration modules: scripts, document scanning, barcode extraction and custom master data."><figcaption><p>Document-integration modules: scripts, document scanning, barcode extraction and custom master data.</p></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/module-dashboards-card-en-20261109.png" alt="The Dashboards card of Settings → Document Processing → Module → Dashboards &amp; Analytics: the Advance Shipment Dashboard, Invoice Dashboard with its Invoice Date Limit, Fact Sheet PDF, Invoice Document, Full text search, Analytics dashboard, Change log and Touchless Intelligence switches, and below the last switch the four Touchless report fields."><figcaption><p>The Dashboards card with the switches and the Touchless report fields.</p></figcaption></figure>

Modules are optional features that you switch on or off for your organization. Switching a module on makes its function available to users; some modules also need further setup or an additional subscription, as noted below.

Open them under **Settings → Module** (sidebar group **Document Processing**). The modules are spread over three pages: **Order & Finance**, **Dashboards & Analytics** and **Document Integration**. Only administrators can open these pages. Where a module has its own guide, it is linked in the tables.

{% hint style="info" %}
**Changes are saved at once.** Every switch and list on these pages is saved the moment you change it, and a short confirmation appears. There is no page-level **Save** button; the exceptions are named in the tables. Settings apply to the whole organization, not to a single document type. Use **Search Settings** to find a setting: cards without a match are dimmed.
{% endhint %}

## Order & Finance

This page controls everything around purchase orders, accounting and customer orders. It has four cards. **Purchase Order** is open when you arrive; the others are collapsed until you click them:

| Card | What it is for |
|------|----------------|
| **Purchase Order** (*PO Matching & Validation*) | Auto export after PO matching, the PO and shipment dashboards, the shipment panel in PO matching |
| **Auto accounting** | Automatic account assignment for invoices |
| **Vertex Tax Integration** | Only a notice: Vertex is configured under **Settings → Third-party integrations** |
| **Order Intake** | Customer orders by e-mail or pasted text. Shown only if your organization has AI Workforce (DocNet). See [Order Intake](../../../../end-user-and-partner-section/end-user-section/order-intake.md) |

### Purchase Order

Use this card to decide how far purchase order matching may act on its own and which purchase order dashboards your users see. All switches are off until you switch them on.

| Setting | Default | What it does | Who should change it |
|---------|---------|--------------|----------------------|
| **Auto Export if PO matched 100%** | Off | Lets DocBits export an invoice by itself right after **Auto Match** on the Purchase Order matching screen. When a user opens the matching screen (from the **PO** button in the validation screen or from the dashboard), DocBits matches the invoice with the purchase order and, if the match is complete and nothing is pending, exports it without another click. It does not change how documents are exported during import or in DocFlow workflows. Invoices are then exported without a human look at the match, so enable it only when your matching rules are reliable. See [Auto Export if PO matched 100%](auto-export-if-po-matched-100.md). | A finance administrator who trusts the PO matching rules |
| **PO dashboard** | Off | Adds the **Purchase Order** dashboard to the left menu. It changes no data. | Administrators |
| **PO Date Limit** | Empty | Appears next to the **PO dashboard** switch while that switch is on. Suppliers who open their purchase orders in the supplier portal see only purchase orders created after this date. Click the calendar, pick the date and click **Save**; click **Close** to leave without saving. Empty means that all purchase orders are shown. It does not filter your own dashboard. | Administrators who work with the supplier portal |
| **PO Shipment Order** | Off | Shows the **PO Shipment Order** panel (shipped, invoiced and open quantity per item) on the Purchase Order matching screen. It needs delivery data from your ERP and has no effect on export. See [PO Shipment Order](po-shipment-order-setting.md). | Administrators whose ERP delivers goods-receipt data |
| **Shipment Order Dashboard** | Off | Adds the **Shipment Order** dashboard to the left menu. It works independently of **PO Shipment Order**. | Administrators |

Besides **Auto Export if PO matched 100%**, each document type has its own permission **Auto Match and Export permission** (document type **More settings → Purchase Order**). Check both when auto export does not behave as expected.

### Auto accounting

Auto accounting proposes account and dimension assignments for invoices. Switch it on only when the master data for your ERP is available. The info icon next to the switch reminds you that it works for **invoices** only.

| Setting | Default | What it does |
|---------|---------|--------------|
| **Auto accounting** | Off | Makes the **Auto Accounting** action available on invoices. |
| **Type** | LN | Your accounting model, **LN** or **M3**. It decides which fields appear below. If the type was never saved, **LN** is shown, so check the type before you switch Auto accounting on; a wrong type breaks the account assignment. |
| **Accounts** | Empty | The master-data list that holds your accounts, for example *chartofaccounts*. Appears when Auto accounting is on. |
| **Dimension Range Dropdown** | Empty | The master-data list with the dimension ranges. Shown for both types; can be cleared with the x. |
| **Dimension List Name** (LN only) | Empty | The master-data list with the dimensions. |
| **General Dropdown** (M3 only) | Empty | The master-data list with the general dimensions. Can be cleared. |
| **PO Account List Name** (M3 only) | Empty | The master-data list with the accounts used for PO-based bookings. |
| **Clear accounting lines when tax data is edited** | Off | On: if an invoice already has accounting lines and a user changes **Net Amount**, **Tax Code** or **Tax Country** of a tax line, DocBits asks for confirmation and then removes the accounting lines, so that no outdated lines are exported. **Cancel** keeps the original value. Off: such edits leave the lines unchanged. Changing the **Invoice Sub Type** always clears the lines. Users lose manual accounting work when they confirm. |

The lists you can choose come from the master data you import under **Settings → Lookup Master Data**. See the guides for [LN](../../../../infor-integration-and-configuration/importing-customer-master-data/ln/auto-accounting.md) and [M3](../../../../infor-integration-and-configuration/importing-customer-master-data/m3/auto-accounting.md), and the [test guide](../../../setup/testing/auto-accounting/README.md).

### Vertex Tax Integration

The **Vertex Tax Integration** card on this page no longer holds any fields. It shows the note *Vertex Tax is now configured under Third-party integrations* and the button **Open Vertex Tax**, which takes you to **Settings → Third-party integrations → Vertex Tax** (sidebar group **System & Administration**). Connection data, tolerance and trigger are described in [Vertex Tax Verification](../../global-settings/document-types/more-settings/vertex-tax-verification.md).

### Order Intake

The **Order Intake** card controls the agent that turns customer orders into checked sales orders: activation, which mismatches the agent may ask the customer about, what it may send or export on its own, required order data, matching thresholds, the price check and the ERP export. Every item is explained in [Order Intake](../../../../end-user-and-partner-section/end-user-section/order-intake.md#how-to-activate).

## Dashboards

| Setting | Description |
|---------|-------------|
| **Advance Shipment Dashboard** | Dashboard for monitoring advanced shipment activities. |
| **Invoice Dashboard** | Dashboard for invoice monitoring and analytics. With the switch on, **Invoice Date Limit** limits the invoices the dashboard loads to those from that date onwards. |
| **Full Text Search** | Enables full-text search across documents. See [Fulltext Search](fulltext-search.md). |
| **Analytics Dashboard** | Enables the analytics overview dashboard and its Touchless Intelligence report. |
| **Change log** | Enables the Change Log. |
| **Touchless Intelligence** | Enables the Touchless Intelligence report. The target and cost values of the report are set in the fields below the switch. |

### Touchless report settings

The Touchless report shows how many documents passed without a processing intervention and what an intervention costs. It needs two groups of values: the target it measures against and the cost view. Both are organisation settings.

The four fields below the **Touchless Intelligence** switch are shown while **Analytics dashboard** is on. Leave a field empty to use the default shown in its placeholder — 70 %, 6 min, 40 per hour, EUR. DocBits saves a field as soon as you leave it, and it does not save a value it cannot use.

<figure><img src="../../../../.gitbook/assets/module-touchless-report-settings-en-20261109.png" alt="The Touchless Intelligence switch of the Dashboards card with the hint “Leave a field empty to use the default (70 %, 6 min, 40 per hour, EUR)” and the fields Touchless target (pure rate) with a percent sign, Minutes per AP intervention with a min suffix, Cost per AP hour and Currency (ISO code)."><figcaption><p>The Touchless report fields appear below the Touchless Intelligence switch.</p></figcaption></figure>

| Setting | Default | What it controls |
|---------|---------|------------------|
| **Touchless target (pure rate)** | 70 % | The share of documents that should pass without a processing intervention. The report uses it as the target mark in the rate chart. |
| **Minutes per AP intervention** | 6 min | The time an AP employee needs to correct and release one document. |
| **Cost per AP hour** | 40 | The cost of one hour of AP work, in the currency below. |
| **Currency (ISO code)** | EUR | The currency of the cost view, as a three-letter ISO 4217 code such as `EUR`, `CHF` or `USD`. DocBits stores the code in upper case and rejects a value that is not a currency code. |

The report and its calculation are described in the [Touchless Intelligence guide](../../../analytics-dashboard/touchless-intelligence/README.md).

## Database Access

| Setting | Description |
|---------|-------------|
| **DB Access** | Enables direct database access for the organization. See [Direct database access](how-to-create-database-access-for-a-specific-organization-user/README.md). |

## AI Dashboard

These toggles are grouped under the **AI Dashboard** section on the **Settings → Document Processing → Module → Dashboards & Analytics** page. **AI Document Warehouse** requires a Clickhouse subscription; **Clickhouse Direct Access** and **Supplier Statistics** only appear after **AI Document Warehouse** is turned on.

| Setting | Description |
|---------|-------------|
| **AI Document Warehouse** | AI-powered document warehouse analytics. |
| **Clickhouse Direct Access** | Enables direct Clickhouse database access. |
| **Supplier Statistics** | Enables supplier-level statistics and reporting. See the [Supplier Statistics](../../../../end-user-and-partner-section/end-user-section/supplier-statistics.md) user guide. |

## Shipping & Supplier

| Setting | Description |
|---------|-------------|
| **Supplier Portal** | Enables the supplier portal for supplier collaboration. |

## Document Type

| Setting | Description |
|---------|-------------|
| **Workflow Builder** | Build and customize document processing workflows. |
| **Annotation Mode** | Allows users to annotate documents in the validation view. See [Annotation Mode](annotation-mode.md). |
| **Show Report** | Enables report generation for documents. |
| **Inbound Emails** | Enables inbound email handling per document type. See [Inbound Emails](inbound-emails.md). |
| **Models & Labels** | Manage AI models and labels for document recognition. |
| **Document Script** | Enables custom scripting for document processing. |
| **Document Scan** | Enables document scanning functionality. See [Doc Scan](doc-scan.md). |
| **Bar-Code/QR Code Extraction** | Extracts barcode/QR code data from documents. Select supported code types. See [Bar-Code/QR Code Extraction](bar-code-qr-code-extraction/README.md). |
| **Custom Master Data** | Enables custom master data fields. |
| **Tasks & Notifications** | Enables task management and notification features. Includes **Dashboard Tasks Count** toggle. See [Tasks & Notifications](tasks-and-notifications.md). |
| **DocBits Operator** | Enables the DocBits Operator browser automation feature. |
| **DocNet** | Enables DocNet document networking. |
| **IDM ACL Updater** | Updates Infor Document Management access control lists. Upload an ION-Mapping file and configure Infor-Doctype to ACL mappings. See [IDM ACL Updater](idm-acl-updater.md). |
| **Barcode Assignment** | Enables barcode assignment to documents. See [Barcode Assignment](barcode-assignment.md). |
| **Set Negative Sign For Credit Notes** | Automatically applies negative signs to credit note amounts. See [Set Negative Sign For Credit Notes](set-negative-sign-for-credit-notes.md). |

## BOD Connection Stream

| Setting | Description |
|---------|-------------|
| **BOD Connection Stream** | Enables BOD (Business Object Document) integration. Shows the **Stream Name** used for the connection. |

## Analytics

| Setting | Description |
|---------|-------------|
| **Use PostgreSQL for Quality Analytics** | Switch between Prometheus (real-time, resets on deploy) and PostgreSQL (persistent 90 days, trend analysis, worst-performing fields). |

## Video tutorial: Settings hub and modules

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/settings-hub-modules-admin/v1/en.mp4" %}
Settings Overview and Modules in DocBits
{% endembed %}

The video shows the five groups of the Settings Overview, the search and Quick Links, and what the three Module pages control.
