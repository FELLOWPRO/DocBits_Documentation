# Documents Expiry

**Documents Expiry** controls how long DocBits keeps your documents. After the period you choose, DocBits deletes the documents automatically. Use it to meet your own retention rules and data protection requirements, and to keep the amount of stored data under control.

{% hint style="warning" %}
Deletion happens automatically and applies to every document that exceeds the chosen period. Agree on the periods with the departments that need the documents, and make sure that the exported copy in your ERP or archive is complete before documents expire.
{% endhint %}

## Where to find it

**Settings → Document Processing → Documents Expiry**. Changing a dropdown saves the value immediately.

<figure><img src="../../../.gitbook/assets/document_expiry_settings_overview.png" alt="Documents Expiry settings"><figcaption><p>The two retention settings of Documents Expiry.</p></figcaption></figure>

## The two settings

| Setting | Applies to |
| --- | --- |
| **Delete document after** | Documents in general. |
| **Delete finished document after** | Documents that are finished, that is fully processed and exported. |

Use the second setting if finished documents should be removed earlier than documents that are still in process. For each setting choose a period from the dropdown:

<figure><img src="../../../.gitbook/assets/document_expiry_options.png" alt="Documents Expiry options"><figcaption><p>The available retention periods.</p></figcaption></figure>

| Option | Meaning |
| --- | --- |
| *(empty)* | No value is set for this setting. |
| **Default** | The system default retention period applies. |
| **48 Hours** | Documents are deleted after 48 hours. |
| **1 Week** | Documents are deleted after one week. |
| **2 Weeks** | Documents are deleted after two weeks. |
| **4 Weeks** | Documents are deleted after four weeks. |

## What to consider

* **Export is not retention.** A successful export does not mean the document has already been deleted in DocBits. Deleting a document in DocBits does not remove the copy in your ERP or archive.
* **Backups have their own schedule.** Deleting a document in DocBits does not remove backup copies at the same moment. They expire when the retention period of the respective backup ends.
* **Other data follows other rules.** Temporary OCR files, logs and backups are not controlled by this setting. The page [Data storage, retention and deletion](../../../security/data-storage-and-retention.md) explains the differences.
* **Check the effective values.** Your DocBits contact can tell you which period **Default** stands for in your environment, and from when the period is counted.
* **Test first.** Choose a long period first and shorten it only when you are sure that nobody needs the documents any longer.
