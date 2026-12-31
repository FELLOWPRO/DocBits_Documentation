# Settings

[Setup and acceptance](../../practice/implementation.md) · [Invoice Automation Testing with DocBits](../../end-user-and-partner-section/partner-section/invoice-automation-testing-with-docbits.md)

[Infor LN](../../practice/erp-ln.md) · [Infor M3](../../practice/erp-m3.md) · [Infor CSD](../../practice/erp-csd.md) · [SAP](../../practice/erp-sap.md)

Check pending imports and exports daily. Group errors by source and rule weekly. Review group permissions and delegations monthly. Record the organisation, original value and expected effect for each change.

[What do you want to do in DocBits?](../../practice/README.md) · [Settings Assistant](settings-assistant/README.md) · [50 practical cases by task](../../practice/50-cases.md)

Need help with a setting? Ask the [Settings Assistant](settings-assistant/README.md).

## Video tutorial: Settings hub and modules

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/settings-hub-modules-admin/v1/en.mp4" %}
Settings Overview and Modules in DocBits
{% endembed %}

The video shows the five groups of the Settings Overview, the search and Quick Links, and what the three Module pages control.

<figure><img src="../../.gitbook/assets/site-extra-settings-overview-en.png" alt="Settings overview with the five groups, the search field and the Quick Links"><figcaption><p>The Settings overview with its five groups and Quick Links.</p></figcaption></figure>

**Settings** is where administrators configure DocBits for their organisation: who may work in it, how documents are imported, processed and exported, which messages are sent, and how DocBits connects to other systems. Settings is intended for administrators. A change affects live documents and other users as soon as it is saved, so try new configurations in a test organisation first.

## Where do I start?

| I want to... | Open Settings → | Page |
|---|---|---|
| Change the company name, address or legal identifiers | Organization & Access → Company Information | [Company Information](global-settings/company-information/README.md) |
| Add a user or change a role | Organization & Access → Users | [Users](global-settings/groups-users-and-permissions/users/README.md) |
| Limit who sees which documents | Organization & Access → Groups and Permissions | [Groups and Permissions](global-settings/groups-users-and-permissions/groups-and-permissions/README.md) |
| Give the app my company's colours | Organization & Access → Appearance | [Appearance](appearance.md) |
| Set up a new kind of document (fields, tables, scripts) | Document Processing → Document Types | [Document Types](global-settings/document-types/README.md) |
| Receive documents by e-mail, FTP or upload | Document Processing → Import | [Import](document-processing/import/README.md) |
| Send processed documents to the ERP | Document Processing → Export | [Export](document-processing/export/README.md) |
| Get an API key or set up single sign-on | System & Administration → Integration & SSO | [Integration](global-settings/integration/README.md) |
| Connect DocBits to Infor ION or Vertex Tax | System & Administration → Third-party integrations | [Third-party integrations](third-party-integrations.md) |
| Change who receives e-mail alerts | Communication & Notifications → Email Notification | [Email Notification](global-settings/email-notification/README.md) |

Use the search field at the top of the Settings overview to find any page by name; the Quick Links jump to the pages used most often.

## The five groups

The left menu and the overview group the pages by purpose. Some pages have sub-pages, for example Document Types contains Classification and Extraction and OCR Settings.

## 1. Organization & Access

Manage your company profile and control who can access what.

* **Company Information**: company name, address, tax ID and other legal identifiers. See [Company Information](global-settings/company-information/README.md).
* **Users**: add, edit or deactivate user accounts and assign roles (Admin, System Admin). See [Users](global-settings/groups-users-and-permissions/users/README.md).
* **Sub-Organizations**: create and manage sub-organizations for multi-entity setups. See [Sub-Organizations](global-settings/groups-users-and-permissions/sub-organizations/README.md).
* **Groups and Permissions**: define user groups and configure granular permissions for each group. See [Groups and Permissions](global-settings/groups-users-and-permissions/groups-and-permissions/README.md).
* **Subscription Plan**: your plan, the apps it includes and your usage. See [Subscription Plan](global-settings/subscription-plan.md).
* **Infrastructure**: the DocBits components and the region your organisation runs in. See [Infrastructure](infrastructure.md).
* **Appearance**: the organisation's colours, corner radius, density and font; the whole app follows this theme in light and dark mode. See [Appearance](appearance.md).

## 2. Document Processing

Configure how documents are imported, processed and exported.

* **Documents Expiry**: set automatic deletion rules for documents (for example delete after 48 hours or 1 week). See [Documents Expiry](document-processing/documents-expiry.md).
* **Document Types**: define and configure the document types DocBits processes (Invoices, Orders, Delivery Notes and so on), including fields, table columns and scripts. See [Document Types](global-settings/document-types/README.md).
  * **Classification and Extraction**: document splitting, amount formatting, table extraction methods, classification rules and AI models. See [Classification and Extraction](document-processing/classification-and-extraction/README.md).
  * **OCR Settings**: OCR quality thresholds, E-Text usage, AI OCR version and table extraction behaviour. See [OCR Settings](document-processing/ocr-settings.md).
* **Import**: how documents enter DocBits, via e-mail (IMAP/Office 365), FTP or file upload, including file types and page limits. See [Import](document-processing/import/README.md).
* **Lookup Master Data**: how extracted data is validated against master data from your ERP system (for example supplier accounts and purchase orders). See [Master Data Lookup](document-processing/master-data-lookup.md).
  * **List of Values**: predefined value lists used in dropdowns and data validation. See [List of Values](document-processing/list-of-values.md).
  * **Rule Management**: conflict resolution rules for invoice-to-PO reconciliation, including tolerance settings and approval workflows. See [Rule Manager](document-processing/rule-manager/README.md).
* **E-Documents**: validation rules, notification routing and tax code mapping for electronic invoices. See [E-Documents](document-processing/e-documents/README.md).
* **Export**: how and where processed documents are sent, via Webhook, SFTP, SMB or the Infor integrations (IDM, ION, M3). Infor ERP / SAP targets are configured here. See [Export](document-processing/export/README.md).
* **Due Date Calculation**: how invoice and discount due dates are calculated. See [Due Date Calculation](document-processing/due-date-calculation.md).
* **Module**: switch optional features on or off, such as PO Dashboard, Auto Accounting, Supplier Portal, Workflow Builder and QR-Code Extraction. See [Module](document-processing/module/README.md).
* **Decision Trees**: rule-based decision logic built in a visual designer, with several policies (Unique, First, Priority, Collect and others). See [Decision Trees](document-processing/decision-trees/README.md).

## 3. Communication & Notifications

Control how DocBits communicates with users.

* **Email Notification**: e-mail alerts for document processing events and status changes. See [Email Notification](global-settings/email-notification/README.md).
* **Email Templates**: reusable e-mail templates for notifications, organised by document type. See [E-Mail templates](global-settings/e-mail-templates.md).

## 4. System & Administration

Manage integrations, monitor system activity and maintain security.

* **Integration & SSO**: API keys for external integrations and Single Sign-On with identity providers. See [Integration](global-settings/integration/README.md).
* **Third-party integrations**: connections to external systems such as Infor ION and Vertex Tax. See [Third-party integrations](third-party-integrations.md).
* **Watchdog**: automated document import from local directories. See [Watchdog](../setup/watchdog/README.md).
* **Dashboard**: dashboard behaviour such as filters, export settings, action permissions and status display. See [Dashboard](global-settings/dashboard/README.md).
* **Activity & Audit**: system events and audit trails of sign-ins and changes across your organisation. See [Access Audit](log-settings/access-audit.md) and [Analytics](log-settings/analytics.md).
* **System Licenses**: API license information and usage. See [System Licenses](api-licenses.md).
  * **Cache Management**: automatic cache clearing intervals (TTL). See [Cache Management](cache-management.md).
  * **Fulltext Search Settings**: full-text search across your documents and data (requires the Fulltext Search module). See [Fulltext Search Settings](log-settings/fulltext-search-settings.md).

## 5. Supplier Settings

Configure the Supplier Portal and supplier-related workflows. See [Supplier Settings](supplier-setting/README.md).

* **Supplier General Settings**: invitation fields, workflow statuses (Not Invited, Open, Pending Registration, Approved, Rejected) and approval settings.
* **Email Templates**: e-mail templates for supplier communication.
* **Supplier Layout**: layout and appearance of the Supplier Portal.
* **Export Configuration**: how supplier data is exported to external systems.
* **Supplier Group**: groups that categorise your suppliers.
* **User and Supplier Group Mapping**: link internal users to supplier groups to control visibility and access.
