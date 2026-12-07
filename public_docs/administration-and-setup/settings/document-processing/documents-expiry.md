# Documents Expiry

**Documents Expiry** controls how long DocBits keeps your documents. After the period you choose, DocBits deletes the documents automatically. The settings apply to the whole organization and only administrators can change them. Use it to meet your own retention rules and data protection requirements, and to keep the amount of stored data under control.

{% hint style="warning" %}
Deletion happens automatically and applies to every document that is older than the chosen period. It also applies **retroactively**: when you save a period, documents that are already older than that period are deleted at the next run of the cleanup, which follows within minutes and gives no advance warning. With **Delete document after**, this includes documents that are still in process, for example in review, in approval or waiting for export.

The deleted documents are marked as deleted (soft delete). The application offers no way to restore them. Agree on the periods with the departments that need the documents, and make sure that the exported copy in your ERP or archive is complete before documents expire.
{% endhint %}

## Where to find it

**Settings → Document Processing → Documents Expiry**. The page is titled **General Document Settings** and contains one collapsible card, **Documents Expiry**, which is open by default. It is available to administrators only.

There is no **Save** button. Changing a dropdown saves the value immediately and shows the message *Saved Successfully!*.

<figure><img src="../../../.gitbook/assets/documents-expiry-full-20261207.png" alt="General Document Settings page with the Documents Expiry card and its two settings, Delete document after (48 Hours) and Delete finished document after (4 Weeks)"><figcaption><p>The two retention settings of Documents Expiry.</p></figcaption></figure>

## The two settings

| Setting | Applies to |
| --- | --- |
| **Delete document after** | Documents in general, in any status. |
| **Delete finished document after** | Documents that are finished: those with the status classified, error, export error, e-invoice validation failed or finished. Documents with the status **exported** are **not** covered by this setting. |

Both periods count from the **upload** of the document, not from its last change or its completion. The two settings are independent of each other: if both are set, a finished document is deleted as soon as it is older than the shorter of the two periods.

Use the second setting if finished documents should be removed earlier than documents that are still in process. For each setting choose a period from the dropdown:

<figure><img src="../../../.gitbook/assets/documents-expiry-dropdown-20261207.png" alt="The opened dropdown of Delete finished document after with the entries (empty), Default, 48 Hours, 1 Week, 2 Weeks and 4 Weeks; 4 Weeks is selected"><figcaption><p>The available retention periods.</p></figcaption></figure>

| Option | Meaning |
| --- | --- |
| *(empty)* | No automatic deletion by this setting. |
| **Default** | No automatic deletion by this setting. |
| **48 Hours** | Documents are deleted after 48 hours. |
| **1 Week** | Documents are deleted after one week. |
| **2 Weeks** | Documents are deleted after two weeks. |
| **4 Weeks** | Documents are deleted after four weeks. |

## What to consider

* **Export is not retention.** A successful export does not mean the document has already been deleted in DocBits. Deleting a document in DocBits does not remove the copy in your ERP or archive.
* **Backups have their own schedule.** Deleting a document in DocBits does not remove backup copies at the same moment. They expire when the retention period of the respective backup ends.
* **Other data follows other rules.** Temporary OCR files, logs and backups are not controlled by this setting. The page [Data storage, retention and deletion](../../../security/data-storage-and-retention.md) explains the differences.
* **The shortest period is 48 hours.** The dropdown offers no shorter period.
* **Check the effective values.** **Default** and the empty option do not delete anything on their own. Choose one of the periods if documents are to be deleted.
* **Test first.** Choose a long period first and shorten it only when you are sure that nobody needs the documents any longer.
