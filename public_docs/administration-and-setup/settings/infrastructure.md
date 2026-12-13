# Infrastructure

The **Infrastructure** page gives administrators a read-only view of where every part of the platform runs (EU or US), how a document flows through DocBits, and whether processing is healthy. Nothing on this page is configured here; the only actions are links to the pages where you change something (**Activate**, **Edit**) and **Refresh** or **Retry** buttons.

> **Access:** Infrastructure is an admin-only page. Open **Settings → Organization & Access → Infrastructure**.

The page has six tabs. **Document flow** opens by default. Each tab can be opened directly through a link, so other settings pages can send you to the right place.

| Tab | Answers |
|-----|---------|
| **Document flow** | How does a document travel through DocBits, and which optional steps are active for your organization? |
| **Import channels** | Which FTP folders and email inboxes feed documents into your organization? |
| **Search index** | Is the search index active, and how many of your documents are indexed? |
| **Architecture** | Where does each component run, and are the critical ones healthy? (Formerly called **Topology**.) |
| **Processing** | Are the document-processing steps running, and is work backing up? |
| **Scheduled Tasks** | Are the recurring background jobs firing on schedule? |

## Document flow

The **Document flow** tab shows a static diagram of the path a document takes. It is not animated.

<figure><img src="../../.gitbook/assets/infrastructure-document-flow-20261207.png" alt="Document flow diagram from Email inbox, FTP folder and Web upload through API, OCR, Extraction, PO Matching, Auto Accounting and Export, with the Datastores bar"><figcaption><p>The Document flow tab.</p></figcaption></figure>

* **Entry:** **Email inbox**, **FTP folder** and **Web upload**. Email and FTP show a counter such as "2 of 3 active", or "not set up", plus a region badge; clicking them opens **Import channels**. Web upload is always on.
* **Stages:** API, OCR, Extraction, PO Matching, Auto Accounting and Export.
* **Datastores:** a bar underneath shows **Database** and **File storage**.

PO Matching and Auto Accounting are optional. Each carries an **Active** or **Inactive** chip. An inactive stage is greyed out and offers an **Activate** link: for PO Matching it leads to **Document Types**, for Auto Accounting to the **Order & Finance** module settings.

## Import channels

The **Import channels** tab lists the sources that feed your organization. Use the switch at the top to show **FTP folder** or **Email inbox**. The **Edit** button opens the import settings, where you change them.

<figure><img src="../../.gitbook/assets/infrastructure-import-channels-20261207.png" alt="Import channels tab with the FTP folder switch, the region banner and one inactive source"><figcaption><p>The Import channels tab showing FTP folders.</p></figcaption></figure>

* **FTP folder:** a region banner shows whether the FTP target runs in your organization's region and names the target host. Below it, each source shows its type and server URL, an **Active** or **Inactive** chip, the import directory, the archive directory, whether subfolders are included, and a region override if one is set. Credentials are never shown.
* **Email inbox:** each mailbox shows its address, protocol, folder, whether it is a shared mailbox, and an **Active** or **Inactive** chip.

If nothing is configured, the tab says so. If loading fails, use **Retry**.

## Search index

The **Search index** tab shows how far your documents are indexed for search.

<figure><img src="../../.gitbook/assets/infrastructure-search-index-20261207.png" alt="Search index tab with Postgres and Spaces feeding the OpenSearch index and the slim, text and vector coverage bars"><figcaption><p>The Search index tab with its coverage bars.</p></figcaption></figure>

* If the full-text search module is switched off, a banner says it is not active and offers **Activate**, which leads to the **Dashboards & Analytics** module settings.
* Otherwise the tab shows the path from the database to the search index with region badges, and three coverage bars: **slim**, **text** and **vector**. Each bar compares the indexed documents with the documents in the database and shows a percentage. The vector bar reads **off** when vector search is not enabled for your organization.
* A hint appears when database and search index run in different regions. Use **Retry** if loading fails.

## Architecture

The **Architecture** tab draws the platform as lanes of component cards: Edge / Web, Core API, Import, Background Services, Modules, Data and Authentication. Arrows show the connections between the cards. There is no view toggle and no live or play control; the diagram is a snapshot taken when you open the tab.

<figure><img src="../../.gitbook/assets/infrastructure-architecture-20261207.png" alt="Architecture tab with the component lanes, region badges and health dots"><figcaption><p>The Architecture tab.</p></figcaption></figure>

A banner above the diagram summarizes the region check:

* **Green**: all components run in your organization's region, and the banner names that region (for example **EU**). It is not shown while an advisory is present.
* **Red**: a critical component runs outside your organization's region ("A component is in the WRONG region").
* **Amber**: **Cross-region (non-blocking)** names non-critical components that sit in another region. That is a region difference, not a failure.

Each card shows the component name and a region badge, with the host in a tooltip. Critical components (Database, Cache/Queue and Search Store) also show a health dot: green with the latency in milliseconds when the component answers, red when it does not.

| Badge | Meaning |
|-------|---------|
| **EU ✓** / **US ✓** | The component runs in your organization's region. |
| **SHARED** | A global component such as the CDN that has no single region. This is expected. |
| **EU ⓘ** / **US ⓘ** | The component runs in another region and is reported as an advisory. |
| **EU ⚠** / **US ⚠** | The component runs in another region and is reported as an error. Raise it with support. |
| **N/A** | The region of this component is not known. |

### Optional modules

The cards of Full-Text Search, DocFlow, Auto-Accounting and DocNet carry an **Active** or **Inactive** chip. An inactive module offers **Activate**, which leads to the module settings: **Dashboards & Analytics** for Full-Text Search, **Document Integration** for DocFlow and DocNet, and **Order & Finance** for Auto-Accounting. PO Matching appears only on the **Document flow** tab.

## Processing

The **Processing** tab shows when each document-processing step last ran for your organization. **Refresh** reloads the numbers.

<figure><img src="../../.gitbook/assets/infrastructure-processing-20261207.png" alt="Processing tab with the processing steps, last run times and status badges"><figcaption><p>The Processing tab.</p></figcaption></figure>

| Column | Description |
|--------|-------------|
| **Process** | The processing step: Document Processing, OCR, TR-OCR, Barcode Split, Barcode Extraction, Extraction and PO Match. A step is listed only once it has data. |
| **Last run** | How long ago the step last ran. Hover for the exact timestamp. **Never run yet** means no document has reached this step. |
| **Status** | One or more badges (see below). |

The status badges are independent signals, and the numbers count tasks:

* Red **Errors (N)**: `N` tasks failed at this step within the last 24 hours.
* Amber **In progress (N)**: `N` tasks are open (pending or started), regardless of age. Tasks that have been stuck for a long time are included, so a persistently high number is worth investigating.
* Green **OK**: no errors in the last 24 hours and no open tasks.

Because errors and open tasks are counted separately, a step can show both badges at once.

## Scheduled Tasks

The **Scheduled Tasks** tab lists the recurring background jobs that keep DocBits running, for example cache refreshes, status alerts, document timeouts and outbound syncs. These jobs belong to the whole DocBits instance, not to your organization, so the list is the same for every organization on it. **Refresh** reloads the numbers.

<figure><img src="../../.gitbook/assets/infrastructure-scheduled-tasks-20261207.png" alt="Scheduled Tasks tab listing the background jobs with last run and status"><figcaption><p>The Scheduled Tasks tab.</p></figcaption></figure>

| Column | Description |
|--------|-------------|
| **Task** | The name of the scheduled job, with separators replaced by spaces. |
| **Last run** | How long ago it last ran. Hover for the exact timestamp. **Never run yet** means it has not fired. |
| **Status** | Schedule health (see below). |

| Status | Meaning |
|--------|---------|
| **On schedule** (green) | The task runs at its expected interval. |
| **Delayed** (red) | The next run is overdue. Investigate or raise it with support. |
| **Unknown** (grey) | The schedule status could not be determined. |

**Related guides** · [Document Flow](../../end-user-and-partner-section/end-user-section/dashboard/document-flow.md) · [Infor Infrastructure](../../overview-and-basics/infor-infrastructure.md)
