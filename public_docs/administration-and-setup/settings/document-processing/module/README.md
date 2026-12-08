# Module

<figure><img src="../../../../.gitbook/assets/site-extra-modules-order-finance-en.png" alt="Order and finance modules in their existing configuration."><figcaption><p>Order and finance modules in their existing configuration.</p></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/site-extra-modules-document-integration-en.png" alt="Document-integration modules: scripts, document scanning, barcode extraction and custom master data."><figcaption><p>Document-integration modules: scripts, document scanning, barcode extraction and custom master data.</p></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/module-dashboards-card-en-20261109.png" alt="The Dashboards card of Settings → Document Processing → Module → Dashboards &amp; Analytics: the Advance Shipment Dashboard, Invoice Dashboard with its Invoice Date Limit, Fact Sheet PDF, Invoice Document, Full text search, Analytics dashboard, Change log and Touchless Intelligence switches, and below the last switch the four Touchless report fields."><figcaption><p>The Dashboards card with the switches and the Touchless report fields.</p></figcaption></figure>

Modules are optional features that you switch on or off for your organization. Switching a module on makes its function available to users; some modules also need further setup or an additional subscription, as noted below.

Open them under **Settings → Document Processing → Module** (sidebar group **Document Processing**). The modules are spread over three pages: **Order & Finance**, **Dashboards & Analytics** and **Document Integration**. Where a module has its own guide, it is linked in the tables.

## Purchase Order

PO Matching & Validation settings.

| Setting | Description |
|---------|-------------|
| **Auto Export if PO matched 100%** | Automatically exports the document when PO matching reaches 100%. See [Auto Export if PO matched 100%](auto-export-if-po-matched-100.md). |
| **PO Dashboard** | Enables the Purchase Order dashboard. Includes a **PO Date Limit** field to restrict PO data by date. |
| **PO Shipment Order** | Enables shipment order processing linked to purchase orders. See [PO Shipment Order](po-shipment-order-setting.md). |
| **Shipment Order Dashboard** | Enables a dedicated dashboard for shipment orders. |

## Auto Accounting

| Setting | Description |
|---------|-------------|
| **Auto Accounting** | Enables automatic accounting for documents. Select the ERP type (for example Infor ERP / SAP or M3). |

## Dashboards

The page **Dashboards & Analytics** has four cards in this order: **Dashboards**, **AI Dashboard**, **Analytics** and **Database Access**. Only **Dashboards** is open when you arrive; click a card header to open the others (the cards close again the next time you open the page). Use **Search Settings** to find a setting; cards without a match are dimmed. Every switch on this page saves as soon as you click it; there is no Save button. The sections below follow the cards. A setting is changed by an administrator and applies to the whole organization.

The **Dashboards** card switches on the dashboards and search functions that users see in the application.

| Setting | Default | What it does | Good to know |
|---------|---------|--------------|--------------|
| **Advance Shipment Dashboard** | Off | Shows the Advance Shipment (ASN) dashboard and its menu entry. | Switch it on when you receive advance shipment notices and want to monitor them. The same setting also appears in the Shipping & Supplier settings, so changing it in one place changes it in both. |
| **Invoice Dashboard** | Off | Gives your suppliers and users the invoice dashboard. While it is on, three more items appear: **Invoice Date Limit**, **Fact Sheet PDF** and **Invoice Document**. | Switching it off hides the dashboard and the three items. Switch it on only when invoice data should be visible to the people who use the dashboard. |
| **Invoice Date Limit** | Empty (shown as "-") | Limits the dashboard to invoices created after the date you pick. | Click the calendar icon, choose a date and click **Save** in the popup. **Close** leaves the stored value unchanged. The date is shown in your own date format. The (i) icon next to the field says: "If date is set, suppliers will be shown invoices created after this date." A date that is too late hides invoices from your suppliers. |
| **Fact Sheet PDF** | Off | Shows each invoice as a generated fact sheet PDF as the invoice preview. | Only one of **Fact Sheet PDF** and **Invoice Document** can be on. Switching one on switches the other one off and resets the stored invoice preview. |
| **Invoice Document** | Off | Shows the original invoice document as the invoice preview. | See **Fact Sheet PDF**. Choose this when suppliers should see the document as it arrived. |
| **Full text search** | Off | Switches on search across the content of your documents. | Switching on opens a subscription dialog; the search index is created after you confirm. Switching off saves at once, **deletes the search index** and also switches off the vector search options of the Fulltext Search settings. Switching on again does not switch the vector options back on, and the index has to be rebuilt. Plan the switch-off with your administrators. See [Fulltext Search](fulltext-search.md). |
| **Analytics dashboard** | Off | Switches on the analytics area and the Touchless Intelligence report. | Needs the **AI Document Warehouse** from the **AI Dashboard** card. While that is off, the switch is greyed out and the orange information icon says "Requires AI Document Warehouse subscription". Users can open the analytics only if they are administrators or their role has been granted the Analytics Dashboard permission. |
| **Change log** | Off | Switches on the Change Log, the history of changes to your objects. | Needs the **AI Document Warehouse** as well and is greyed out in the same way. If the warehouse is switched off later, **Analytics dashboard** and **Change log** keep their last value but cannot be changed until the warehouse is switched on again. |
| **Touchless Intelligence** | Off | Shows the Touchless Intelligence pages in the application. | Works together with **Analytics dashboard**: the report opens only when **Analytics dashboard** is on and the user has access. Unlike the two switches above, this switch is not greyed out while the warehouse is off. |

### Touchless report settings

The Touchless report shows how many documents passed without a processing intervention and what an intervention costs. It needs two groups of values: the target it measures against and the cost view. Both are organisation settings.

The four fields below the **Touchless Intelligence** switch are shown while **Analytics dashboard** is on. Under the switches, a hint reminds you that an empty field uses the default (70 %, 6 min, 40 per hour, EUR). DocBits saves a field as soon as you leave it, and it does not save a value it cannot use: a red message under the field means the value was not saved. A decimal comma or point is accepted.

<figure><img src="../../../../.gitbook/assets/module-touchless-report-settings-en-20261109.png" alt="The Touchless Intelligence switch of the Dashboards card with the hint “Leave a field empty to use the default (70 %, 6 min, 40 per hour, EUR)” and the fields Touchless target (pure rate) with a percent sign, Minutes per AP intervention with a min suffix, Cost per AP hour and Currency (ISO code)."><figcaption><p>The Touchless report fields appear below the Touchless Intelligence switch.</p></figcaption></figure>

| Setting | Default | Allowed values | What it controls |
|---------|---------|----------------|------------------|
| **Touchless target (pure rate)** | 70 % | More than 0 and up to 100 | The share of documents that should pass without a processing intervention. The report uses it as the target mark in the rate chart. Set it to the goal your organization has agreed for automation. |
| **Minutes per AP intervention** | 6 min | More than 0 and up to 480 | The time an AP employee needs to correct and release one document. Used for the cost view; use your own measured average. |
| **Cost per AP hour** | 40 | 0 to 10,000 | The cost of one hour of AP work, in the currency below. The value 0 is allowed. |
| **Currency (ISO code)** | EUR | A three-letter ISO 4217 code such as `EUR`, `CHF` or `USD` | The currency of the cost view. DocBits stores the code in upper case and rejects a value that is not a currency code. |

Changing these values changes the target mark and the cost figures of the report, not the processing of documents. The API checks the stored values again and uses the default for a value it cannot work with. The report and its calculation are described in the [Touchless Intelligence guide](../../../analytics-dashboard/touchless-intelligence/README.md).

## AI Dashboard

The **AI Dashboard** card holds the analytics warehouse. It is closed when you arrive.

| Setting | Default | What it does | Good to know |
|---------|---------|--------------|--------------|
| **AI Document Warehouse** | Off | Copies your document data into a Clickhouse warehouse for analytics. | Needs a Clickhouse subscription: a dialog asks you to confirm before the switch turns on; until you confirm, it stays off. It unlocks **Analytics dashboard** and **Change log** on the Dashboards card and the two settings below. Switching it off also switches the reporting engine off and clears its credentials. |
| **Reporting Engine** (shown only while the warehouse is on; older screenshots call it **Clickhouse Direct Access**) | Off | Creates read credentials so that BI tools can read the warehouse directly. | Shows **Username**, **Password**, **Database**, **Host**, **Port** and the list **Available tables for report**; click the copy icon next to a value to copy it. The password is shown in clear text: do not share screenshots of this card, and give the data only to people who may read your organization's analytics data. Switching it off clears the credentials. |
| **Supplier Statistics** (shown only while the warehouse is on) | Off | Switches on supplier statistics. | DocBits also switches on the purchase order grouping that the statistics use. See the [Supplier Statistics](../../../../end-user-and-partner-section/end-user-section/supplier-statistics.md) user guide. |

## Database Access

The **Database Access** card is closed when you arrive.

| Setting | Default | What it does | Good to know |
|---------|---------|--------------|--------------|
| **DB Access** | Off | Gives your organization a read-only database user for SQL and BI tools. | Switching it on opens a subscription dialog. After you confirm, **Username**, **Password**, **Database**, **Host**, **Port** and the list **Available tables for report** appear, each with a copy icon. Switching it off removes the credentials. See [Direct database access](how-to-create-database-access-for-a-specific-organization-user/README.md). |

**Reporting Engine** (AI Dashboard card) and **DB Access** are two different accesses: the first reads the analytics warehouse, the second reads the database of the application. Treat the credentials of either one as sensitive.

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

The **Analytics** card has one switch, **Use PostgreSQL for Quality Analytics**. It chooses where the quality analytics read their data. The change is saved at once and no confirmation message appears. The texts on this card are shown in English in every interface language.

| | Prometheus (switch off) | PostgreSQL (switch on) |
|---|---|---|
| Data persistence | Resets on every deployment | Kept for 90 days |
| Trend analysis | No | Yes |
| Worst fields list | No | Yes |
| Data freshness indicator | No | Yes |
| Real-time updates | Immediate | Refreshed every 15 minutes |

The default is off. Switch it on if you want trends and the list of worst-performing fields. Leave it off if you only need the live view.

## Vertex Tax Integration

| Setting | Description |
|---------|-------------|
| **Vertex Tax Integration** | Enables Vertex tax calculation. Configure **Base URL**, **Client ID**, and **Client Secret**. Use **Test Connection** to verify. |

## Video tutorial: Settings hub and modules

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/settings-hub-modules-admin/v1/en.mp4" %}
Settings Overview and Modules in DocBits
{% endembed %}

The video shows the five groups of the Settings Overview, the search and Quick Links, and what the three Module pages control.
