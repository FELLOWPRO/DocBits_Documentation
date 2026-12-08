# Module

<figure><img src="../../../../.gitbook/assets/site-extra-modules-order-finance-en.png" alt="Order and finance modules in their existing configuration."><figcaption><p>Order and finance modules in their existing configuration.</p></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/site-extra-modules-document-integration-en.png" alt="Document-integration modules: scripts, document scanning, barcode extraction and custom master data."><figcaption><p>Document-integration modules: scripts, document scanning, barcode extraction and custom master data.</p></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/module-dashboards-card-en-20261109.png" alt="The Dashboards card of Settings → Document Processing → Module → Dashboards &amp; Analytics: the Advance Shipment Dashboard, Invoice Dashboard with its Invoice Date Limit, Fact Sheet PDF, Invoice Document, Full text search, Analytics dashboard, Change log and Touchless Intelligence switches, and below the last switch the four Touchless report fields."><figcaption><p>The Dashboards card with the switches and the Touchless report fields.</p></figcaption></figure>

Modules are optional features that you switch on or off for your organization. Switching a module on makes its function available to users; some modules also need further setup or an additional subscription, as noted below.

Open them under **Settings → Document Processing → Module** (sidebar group **Document Processing**). The modules are spread over three pages: **Order & Finance**, **Dashboards & Analytics** and **Document Integration**. Where a module has its own guide, it is linked in the tables.

Each page consists of cards that you can open and close. The search field **Search Settings** above the menu dims the cards that do not match. Switches save immediately: there is no **Save** button, and a message confirms each change. Only organisation administrators can open these pages.

Switches that start a paid function (**Workflow Builder**, **Document scan**, **DocBits Operator**, **AI Workforce**, **Supplier Portal** and **BOD Connection Stream**) first show a confirmation or plan dialog. The switch stays off until you confirm. Check the plan and your contract terms in the dialog.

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

This card is on the **Document Integration** page. It is closed by default; open it to see the switch.

| Setting | Description |
|---------|-------------|
| **Supplier Portal** | Switches on the supplier portal for supplier collaboration. **Effect:** the switch only makes the portal available to your organisation; it does not invite or register any supplier. **Dependencies:** switching on opens a subscription dialog, and the setting is saved only after you confirm; switching off saves directly. **Default:** off. See the [Supplier Portal guide](../../../setup/supplier-portal/README.md) for the setup of the portal and the invitations. |

## Document Type

This card is on the **Document Integration** page and is open by default. The settings appear in the order of the table. Unless a row says otherwise, a switch is **off** until an administrator turns it on, and it saves immediately.

| Setting | What it does and when to change it | Dependencies, effect and risk |
|---------|------------------------------------|-------------------------------|
| **Workflow Builder** | The master switch for DocFlow, the workflow engine for routing, approval steps, conditions and follow-up actions. Switch it on when documents must follow defined steps. A dialog asks for the plan (DocFlow Standard, optionally DocFlow Advanced). | Switching on starts a subscription; the setting is activated only after you confirm. **Switching off cancels the subscription and stops all workflows of the organisation.** Agree on it with the owners of the workflows and the contract first. See [Workflow Builder](workflow-builder.md). |
| **Annotation Mode** | Users can place notes on a document in validation and approval. Annotations are included when the document is exported to Infor IDM. Switch it on if reviewers need to comment directly on the document. | No dependency. Low risk. See [Annotation Mode](annotation-mode.md). |
| **Show report** | Adds **Report** to the main menu so that users can open the reporting page. Switch it off to remove the entry from the menu. | No dependency. Low risk. See [Show Report](show-report.md). |
| **Inbound Emails** | Shows the **Inbound Emails** section under **Settings → Document Processing → Import** with the import address, the list of allowed senders and the failure reply. Switch it on before you forward documents to the import address. | The switch itself only shows the section; the import address and the allowed senders are configured there. Medium risk: it opens a mailbox through which documents enter your organisation, so keep the list of allowed senders current. See [Inbound Emails](inbound-emails.md). |
| **Models & Labels** | Shows the **AI Models** tab on **Settings → Document Processing → Classify & Extract**, where custom models are managed. Switch it on only if your organisation trains or maintains its own models. | No dependency. Switching it off hides the tab. See [Models & Labels](models-and-labels.md). |
| **Document script** | Allows custom document scripts. When it is on, the document types list offers a **Scripts** link for each document type, and the validation and approval screens show a script log button with the number of script errors. Switch it on only if your organisation uses document scripts. | Only for administrators who know the effect of a script. Switching it off removes these entry points. |
| **Document scan** | Adds the **Scan Document** button to the dashboard so that users can create documents with a local scanner. | Switching on opens a subscription dialog; the setting is saved after you confirm. The scanner software must be installed on the user's PC. See [Doc Scan](doc-scan.md). |
| **Bar-Code/QR Code extraction** | Reads barcodes and QR codes while a document is processed. After you switch it on, the field **Select** appears; choose the code types DocBits should read (QR-CODE, EAN-2, EAN-5, EAN-8, EAN-13, UPC-A, UPC-E, ISBN-10, ISBN-13, COMPOSITE, I25, DATABAR, DATABAR-EXP, CODABAR, CODE-39, CODE-93, CODE-128, PDF-417 and SQ-CODE). | Choose only the code types your documents really contain. The extracted values are the basis for [Barcode Assignment](barcode-assignment.md). See [Bar-Code/QR Code Extraction](bar-code-qr-code-extraction/README.md). |
| **Custom Master Data** | Lets you connect your own API as a master data source: it unlocks the custom master data dialog under Lookup Master Data (**ERP API Data**). Switch it on when your master data is not delivered by one of the standard connections. | Needs an API endpoint of your own system. See [Custom Master Data](../../../../infor-integration-and-configuration/importing-customer-master-data/custom-master-data.md). |
| **Tasks & Notifications** | Turns on task management: users assign documents to each other and receive notifications. Four more rows appear below it while the switch is on: **Dashboard Tasks Count**, **Allow "All" filter for non-admins**, **Non-admin task deletion** and **Non-admin task completion**. | Switching it off also switches off **Dashboard Tasks Count**. The deletion and completion options decide what users who are not admins may do with tasks; admins are never restricted. **Non-admin task completion** also affects the approval flow: with a restriction, open tasks are rejected automatically when a document in approval is sent back to validation. All options and their defaults are explained in [Tasks & Notifications](tasks-and-notifications.md). |
| **DocBits Operator** | Switches on the DocBits Operator, the browser automation that performs tasks from instructions. It then appears in the main navigation. | Switching on opens a subscription dialog; the setting is saved after you confirm. See [DocBits Operator](../../../../advanced-functions-and-tools/docbits-operator/README.md). |
| **AI Workforce** | Switches on the AI Workforce app (the earlier name was DocNet): an AI team that handles the cases your rules miss. | Switching on opens a subscription dialog; the setting is saved after you confirm. While it is off, the AI Workforce pages cannot be opened. See [AI Workforce](../../../../advanced-functions-and-tools/ai_workforce/README.md). |
| **Company Brain** | Switches on Company Brain: chat with your own documents, with knowledge bases, agents and automations. After you switch it on, Company Brain appears in the left menu and the **Functions** block appears below the switch. | Saves directly, without a dialog. Only administrators see the **Functions** block. Company Brain processes your documents with AI, so involve your data-protection owner before you switch it on. See [Company Brain](../../../../advanced-functions-and-tools/knowledge-assistant/README.md) and the functions below. |
| **IDM ACL Updater** | Maps the ACL status of documents that are exported to Infor IDM. After you switch it on, you can upload an **ION-Mapping File** and maintain the table with the columns Infor-Doctype, Old-ACL, New-ACL and Actions. **Add** opens the dialog **Add IDM ACL Mapping** (IDM Document Type, Current IDM ACL status, New IDM ACL status). | Only for the Infor IDM export. High risk: a wrong mapping gives exported documents the wrong access rights, so let the Infor administrator check it. See [IDM ACL Updater](idm-acl-updater.md). |
| **Barcode Assignment** | Adds a barcode button to the validation toolbar so that validators can assign a barcode value to a field. | Works best together with **Bar-Code/QR Code extraction**. Low risk. See [Barcode Assignment](barcode-assignment.md). |
| **Set Negative Sign For Credit Notes** | For invoices whose invoice type is **credit note**, amounts are made negative; if the type is changed back to **invoice**, they are positive again. Switch it off only if your downstream system handles the sign itself. | Depends on a correct invoice type. Medium risk: it changes the amounts that are booked. If the setting was never saved, processing treats it as on although the switch may be shown as off. See [Set Negative Sign For Credit Notes](set-negative-sign-for-credit-notes.md). |
| **Skip Hybrid PDF XML Extraction** | Processes ZUGFeRD/Factur-X PDFs through OCR and ignores the embedded XML invoice. The original PDF with its XML stays stored. It is meant for organisations without an e-invoicing mandate, such as US organisations. | Leave it **off** in the EU and in Germany, where the structured e-invoice is the legally relevant invoice. See [Skip Hybrid PDF XML Extraction](skip-hybrid-pdf-xml-extraction.md). |

### Company Brain functions

Below **Company Brain**, the block **Functions** (visible for administrators while Company Brain is on) lets you choose which functions of Company Brain your organisation uses. A change applies after you reopen Company Brain; a message under the list reminds you of this. A row that says **Not available in this version.** cannot be switched on. A row that says **Switch on "..." first.** needs another function first (**Skills** needs **Code sandbox**). If the list cannot be loaded, the block shows an error with a **Try again** button.

| Function | What it does |
|----------|--------------|
| **Web search** | Answers can use a web search when the question needs current information. |
| **Import from web addresses** | Add web pages to a knowledge base by their address. |
| **Data sources** | Connect external sources and keep knowledge bases in sync. |
| **Code sandbox** | Agents can run code in an isolated environment. |
| **Skills** | Agents can use reusable skills. Needs the code sandbox. |
| **Local browser** | Agents can open and read pages in a browser. |
| **Memory** | The assistant remembers facts from earlier chats. Check your data-protection rules before you switch it on. |
| **Speech input** | Ask questions by voice. |
| **Own models** | Use language models your organisation connects itself. Check where the data goes before you switch it on. |
| **Channels** | Use the assistant from connected chat channels. |
| **MCP services** | Connect external tool services for agents. Check your security rules before you switch it on. |
| **Images and multimodal** | Understand images in documents and chats. |

## BOD Connection Stream

This card is on the **Document Integration** page and is closed by default. The info icon next to the switch says **Cloud only feature**: the stream is the data flow target for Infor cloud customers.

| Setting | Description |
|---------|-------------|
| **BOD Connection Stream** | Enables BOD (Business Object Document) integration. **Effect:** switching on opens a confirmation dialog; after you confirm, the connection is created as a subscription and DocBits generates the **Stream Name**. Switching off cancels the stream subscription. **Default:** off. |
| **Stream Name** | Appears while the switch is on. The field is read-only; use the copy icon to copy the name and enter it in Infor OS under **ION → Data Flows**. See [Stream for Cloud Customers](../../../../infor-integration-and-configuration/exporting-to-infor/stream-for-cloud-customers.md). |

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
