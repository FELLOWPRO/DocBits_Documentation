# Dashboard

## Overview

The Dashboard settings let administrators control how the DocBits dashboard behaves for the organization: when filters are cleared, who may assign or restart documents, which status filters are offered and how long delivered orders stay visible. Changes affect all users of the organization, so agree on them with the people who work on the dashboard every day.

<figure><img src="../../../../.gitbook/assets/dbdc-121-dashboard-general-history-action-en-20261101.png" alt="Dashboard General controls for filter reset, automatic refresh and dashboard export, followed by Action permissions and document controls"><figcaption><p>The General and Action sections of the Dashboard settings.</p></figcaption></figure>

## Accessing the Dashboard Settings

To access the dashboard settings, navigate to:\
**Settings → System & Administration → Dashboard**

Expand a section to review its controls. Settings are saved when a switch, selection or number value is changed; **Apply** saves the custom status selection.

## **General**

* **Reset filters**: Three switches (**After document upload**, **After document restart**, **After document export**) decide when the filters that a user has set on the dashboard are cleared. All three are off by default, so filters stay as the user left them. Switch one on if users should see the complete list again after that step.
* **Dashboard data**:
  * **Auto refresh dashboard on document updates**: A toggle switch that controls whether the dashboard automatically reloads its data when documents are updated. When enabled, changes to documents — for example a status change made by another user — are picked up automatically, so the list always shows the current state without a manual refresh.
  * **Export Dashboard Data**: This feature adds a new **Export** button to the dashboard toolbar, allowing you to export the current dashboard view as a **.csv** or **.xlsx** file. For a step-by-step guide, see [Export Dashboard Data](../../document-processing/module/export-dashboard-data.md).

## **Export History**

In the **Export History**, you will see a table listing all past exports along with key information about each request.

<figure><img src="../../../../.gitbook/assets/core-6845-export-history-compact-en.png" alt="Export History table with one-line filter chips"><figcaption><p>Export History rows with filter chips and +N counters for additional filters. Recipient addresses are hidden.</p></figcaption></figure>

The following details are included:

* **Email**: The recipient email address recorded for the export.
* **Status**: The current status of the export (Pending, Completed, or Failed).
* **Requested At**: The date and time when the export was initiated.
* **Completed At**: The date and time when the export was completed.
* **Format**: The file format used for the export (CSV, XLSX).
* **Filters Used**: Up to three active filters appear as chips on one line. If more filters were applied, a **+N** chip shows how many more there are. Point to the filter cell to see the full list in a tooltip. Filters with the value **None** are omitted.

{% hint style="info" %}
To export dashboard data, the option **Export Dashboard Data** in the [General](./#general) section must be active.
{% endhint %}

## **Action**

* **Assign to**: Defines who may assign documents. The default is **Only for Admin**.
  * **Only for Admin**: Only admin-users can assign documents, regardless of permissions granted to non-admin users.
  * **All Users**: All users who have been granted the necessary [permissions](../groups-users-and-permissions/groups-and-permissions/activating-permissions.md) can assign documents.
* **Restart**: Defines who may restart documents. The default is **Only Admin and Assignee**.
  * **Only for Admin**: Only users with Admin privileges can restart documents, regardless of permissions granted to non-admin users.
  * **Only Admin and Assignee**: Only users with Admin privileges and the assigned user can restart the document. The assigned user can restart it from the document's action menu and through the bulk **Restart** action; documents assigned to someone else stay protected.
  * **All Users**: All users who have been granted the necessary [permissions](../groups-users-and-permissions/groups-and-permissions/activating-permissions.md) can restart documents.
  * What a restart discards and when the entry is offered is described in [Row actions](../../../../end-user-and-partner-section/end-user-section/dashboard/row-actions.md#restart).

* **Pending Input access (days)**: Sets how many days a user who was asked for input in the Activity Stream can open the document read-only; after that the link no longer works. The default is 14 days, and access also ends as soon as the document moves on. See [Pending Input](../../../../end-user-and-partner-section/end-user-section/pending-input.md).
* **Return to Validation (Exported Docs)**: A switch that allows exported documents to be sent back to validation, for example to correct a value after export. It is off by default.
* **Lock finished documents**: The help text explains that finished documents can only be archived or set to an error status once locked. Workflows that must continue after export use the **Exported** status.
* **Keep failed exports as error until repeated**: For an inactive export configuration started by a workflow, retains **export error** until that configuration exports successfully again. Restarting the export alone does not clear the failure, as explained in the control's help text.

## **Filters**

**Status filter style** controls which status filters the dashboard offers: **All**, **Static** (a shorter, predefined list) or **Custom** (the statuses you choose and save with **Apply**). The steps are described on [Dashboard status filter](status-filter.md).

<figure><img src="../../../../.gitbook/assets/dbdc-121-dashboard-filters-advance-shipment-en-20261101.png" alt="Dashboard Filters with Custom style, status selection and Apply, followed by Delivered Orders Visibility"><figcaption><p>The Filters section and the Advance Shipment Dashboard setting.</p></figcaption></figure>

## Advance Shipment Dashboard

* **Delivered Orders Visibility**: The number of days that delivered orders stay visible on the Advance Shipment dashboard. Enter a whole number of days. This setting only matters if your organization uses the Advance Shipment dashboard.
