# Script Activation and Management

## Video guide: manage scripts

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/doc-config-manage-scripts/v4/en.mp4" %}
Manage the scripts of a document type
{% endembed %}

The video shows the script list with filter and sort, switching scripts on and off, copying, the version history and deleting with a confirmation.

Administrators use **Scripts** to manage processing rules for a document type. This guide shows where to find scripts, how to switch them on or off, and how to change a published script safely.

## Find a script

**Prerequisites:** the module **Document Script** must be enabled for your organization (otherwise the **Scripts** link is not shown), and the editor needs an administrator account. Without access, the editor shows a **No access** card.

1. Open **Settings → Document Processing → Document Types**.
2. On the document type you want to manage, select **Scripts**. The page lists scripts for that document type. You can also open the list from the scripts icon in the validation screen.
3. Search by name, document type, sub document type or trigger, or use **All**, **Active**, and **Inactive** (with counters) to narrow the list.
4. Open the **filter** popover to filter by **Document type**, **Trigger event** and a **Modified from / to** date range. **Apply** applies the filter, **Clear** resets it.
5. Choose the sort order with the sort buttons: **Execution order** (default), **A-Z**, **Z-A**, modified newest or oldest first.

<figure><img src="../../../../../.gitbook/assets/scripts-filter-popover-20261207.png" alt="The open filter popover of the Scripts list with Trigger Event, Modified From and Modified To, Clear Filters and Apply"><figcaption><p>The filter popover: Trigger Event and a modified date range. Apply filters the list, Clear Filters resets it.</p></figcaption></figure>

Each card shows the script name, its execution order as a numbered chip, trigger, version, who created and last modified it, and status. A **Standard** badge marks a default script that DocBits provides: it is read-only and cannot be deleted. The pencil opens the editor; the copy icon duplicates the script (the dialog suggests the name "<name> (Copy)"); the bin icon deletes the script after a confirmation. **New** opens the editor for a new script. When no script exists yet, the page shows **No scripts yet** with a button to create one.

### Work on several scripts at once

Select several cards to show the selection bar. It offers **Activate**, **Deactivate**, **Copy** and **Delete** for all selected scripts; deleting asks for confirmation ("Delete Multiple Scripts?") and skips **Standard** scripts. An **Export** button is visible in the bar, but export is not available yet.

<figure><img src="../../../../../.gitbook/assets/core2170-script-execution-order-list.png" alt="Scripts list of a document type, sorted by execution order, each card showing a numbered execution-order chip next to the script name"><figcaption><p>The numbered chip on each card is the script's execution order.</p></figcaption></figure>

## Set the execution order

Use **Execution order** to control the sequence of scripts that have the **same trigger**: lower numbers run first. Scripts with different triggers run in the order of the processing steps (for example **After Extraction** before **Before Validation**), whatever their numbers. Scripts with the trigger **All** run after the scripts of the specific triggers.

1. Open the script in the editor.
2. Enter a whole number in **Execution order**, from 0 upwards. Leave the field empty to keep 0.
3. Save the script. Letters, decimals and negative numbers are rejected with an error on the field, and nothing is saved.

If you change the execution order and then activate a version, DocBits saves the script first and activates the version only when that save succeeds.

## Activate or deactivate a script

Use the **Active/Inactive** switch on the script card. The change is saved immediately; the list counts update to show the result. An inactive script remains available to inspect or edit, but it does not run during document processing.

**Check the status after creating a script.** After saving a new script, look at the **Active/Inactive** switch on its card and switch it to **Inactive** if the script is only a draft or a test example.

## Change an existing script

1. Select the script card or its pencil icon. A published version is read-only, so you cannot type over it directly.
2. In **Version History**, select the pencil icon on the version you want to change. This creates a **Draft** based on that version.
3. Edit the draft and select the **Save** icon. Review the name, document type, trigger, and code before saving.
4. Test the changed script by processing representative documents in a test environment (the editor has no **Test** button). When it is ready, select the check icon for the draft in **Version History** to make that version active. DocBits warns that unsaved changes are lost when you activate another version.
5. Return to the Scripts list and check the card's **Active/Inactive** switch. The version marked **ACTIVE** in Version History identifies the selected version; the card switch controls whether the script runs.

<figure><img src="../../../../../.gitbook/assets/dbdc157-script-published-version-en.png" alt="Published script version displayed as read-only with a message to clone it as a draft"><figcaption><p>A published version cannot be edited directly. Use the pencil in Version History to create a draft.</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/dbdc157-script-editable-draft-en.png" alt="Editable draft in Version History next to the currently active script version"><figcaption><p>Save and check the draft before making it the active version.</p></figcaption></figure>

### Version History

**Show Version History** opens a list of all versions of the script. Each version shows its status (**DRAFT**, **ACTIVE** or **APPROVED**), the user and the following actions; use **Load more** to see older versions.

* **Mark as Active** (check icon): makes the version the active one.
* **Restore Version**: restores an older version. It is not offered for the active or approved version.
* **Create Draft** (pencil icon): creates an editable draft from the version.
* **Delete Draft**: removes a draft. It is offered only for drafts, and only while the script has more than one version.

When you make another version active, DocBits warns that unsaved changes are lost. **Undo Unsaved Changes** in the toolbar discards your unsaved edits.

<figure><img src="../../../../../.gitbook/assets/script-editor-version-history-20261207.png" alt="The script editor with name, document type, trigger and execution order, the code, and the open Version History panel listing the active version 2 and the approved version 1"><figcaption><p>The editor of a published script with the Execution order field and the Version History panel.</p></figcaption></figure>

For scripting examples and available functions, see [Scripting in DocBits](scripting-in-docbits/README.md).
