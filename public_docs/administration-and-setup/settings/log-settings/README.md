# Activity Logging

<figure><img src="../../../.gitbook/assets/dbdc-855-activity-logs-service-en-20261031.png" alt="Activity Logging in the English interface: the log-table headings are Timestamp, Severity, Service and Message. Service identifies the generating service and matches the Service filter above. Log entries and export metadata are outside this view."><figcaption><p>Activity Logging in the English interface: the log-table headings are Timestamp, Severity, Service and Message. Service identifies the generating service and matches the Service filter above. Log entries and export metadata are outside this view.</p></figcaption></figure>

Activity Logging provides a real-time view of system events across all DocBits services. Use it to monitor processing activity, troubleshoot errors, and audit system behavior. Typical questions it answers: Why did a document fail to import or export? Which service reported an error, and when?

Open it from **Settings → System & Administration → Activity Logging**. The page is available to administrators.

## Related pages

| Page | What it shows |
|------|---------------|
| [Analytics](analytics.md) | Charts and metrics about the system, reached from the banner on this page. |
| [Access Audit](access-audit.md) | Who accessed what and when. |
| [Task Management](task-management.md) | Scheduled background tasks and their run times. |
| [Data Synchronization](data-synchronization.md) | When master data was last synchronized. |
| [Fulltext Search Settings](fulltext-search-settings.md) | What DocBits indexes for search. |

## Analytics Banner

At the top of the page, a banner links to the **Analytics Dashboard** for charts, metrics, and real-time monitoring.

## Filters

| Filter | Description |
|--------|-------------|
| **Time Range** | Select a time window (e.g., Today, Last 7 Days, Last 30 Days). |
| **Severity** | Toggle severity levels to include or exclude: **Debug**, **Info**, **Warning**, **Error**. Each chip shows the current count. |
| **Service** | Filter logs by service (e.g., api, auth, api-service). |
| **Search logs** | Free-text search across log messages. |

## Log Table

| Column | Description |
|--------|-------------|
| **Timestamp** | Date and time the event occurred. Sortable. |
| **Severity** | Color-coded badge: Info (blue), Warning (yellow), Error (red), Debug (gray). |
| **Service** | The service that generated the log (e.g., api, auth, ocr, export). |
| **Message** | The full log message with event details. |

Results are paginated — use the controls at the bottom to navigate pages.

## Log Details

Select a log row to open its detail view. The summary shows the severity, timestamp, service, and log ID, with the event message below it.

The **Log Details** section contains the complete event as formatted JSON. Depending on the event, this can include metadata such as the source, environment, user, resource, action, and network or client information. Fields without a value can appear as `null`.

Select the copy icon at the lower right of **Log Details** to copy the complete JSON record to the clipboard. Use the back arrow next to **Activity Logging** to return to the list.

## Footer Actions

| Action | Description |
|--------|-------------|
| **Auto-refresh** | Toggle to automatically refresh the log view at regular intervals. |
| **Refresh Now** | Manually refresh the log data. |
| **Export JSON** | Export the current filtered logs as a JSON file. Set the filters first to export only what you need. |
| **Download Logs** | Download the complete log data, regardless of the filters. |
