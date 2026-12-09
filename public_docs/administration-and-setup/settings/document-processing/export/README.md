# Export

For ERP-specific setup and acceptance checks, see [Infor LN Integration](../../../../infor-integration-and-configuration/exporting-to-infor/ln/README.md) and [Infor CSD Integration](../../../../infor-integration-and-configuration/exporting-to-infor/csd/README.md). These document exports are separate from [Supplier Portal export](../../supplier-setting/README.md).

Exports send approved documents and their extracted data to a target system: your ERP, an archive such as Infor IDM, a file server, or any system that accepts a webhook. You define one or more export configurations per document type here. Which configuration runs for a document depends on its document type and, optionally, its sub-organization.

## Where to find it

**Settings → Document Processing → Export** (sidebar group **Document Processing**).

<figure><img src="../../../../.gitbook/assets/s150-export_settings_menu_access.png" alt="The Export entry in the Document Processing group of the settings sidebar"><figcaption><p>Open the export configurations from the Document Processing group in Settings.</p></figcaption></figure>

## The export list

The Export page shows all configured exports and whether they are active. Each row shows:

* **Status indicator**: green means the export is active, red means it is deactivated.
* **Name**: the name of the export configuration.
* **Document Type**: the document type the export is configured for.
* **Sub-Organization**: set if the export is limited to a sub-organization.
* **Export Method**: where the document is sent (for example Infor, IDM, SFTP).
* **Actions**: edit, delete, or activate/deactivate the configuration.

### Rules for active exports

For each document type within an organization or sub-organization:

* You can have **only one active Infor export**.
* You can have **only one active non-Infor export** (for example Webhook or SFTP).

You can have one active Infor export and one active non-Infor export at the same time for the same document type. You can also configure different exports for different sub-organizations, for example one Infor export for Sub-Org A and another for Sub-Org B.

## Create a new export

1. Select **New**.
2. Select the **Export Type** (see the table below).
3. Fill in the common fields and the fields specific to the export type.
4. Save the configuration.

<figure><img src="../../../../.gitbook/assets/s150-export_create_new_button.png" alt="The New export configuration form with its basic information"><figcaption><p>The form for a new export configuration.</p></figcaption></figure>

## Which export type do I need?

| Export type | Use it when |
| --- | --- |
| **Webhook** | A system of yours accepts documents via an HTTP URL. |
| **SFTP** | You deliver files to an SFTP server, optionally transformed with an XSLT file. |
| **SMB** | You deliver files to a Windows network share, optionally transformed with a JPL mapping file. |
| **Infor Export to SFTP** | You send Infor mapping output (IDM and BOD) to an SFTP folder. |
| **Infor IDM** | You archive documents in Infor IDM. |
| **Infor ION** | You send documents to Infor via ION as a BOD. |
| **Infor IDM + ION BOD** | You archive in IDM and send a BOD via ION in one configuration. |
| **Infor IDM + LN** | You archive in IDM and book in Infor ERP (LN) for CloudSuite. |
| **Infor IDM + M3** | You archive in IDM and book in Infor M3 for CloudSuite. |
| **Infor IDM + M3 (toml)** | As above, but the M3 mapping is a TOML file (for example created with the rule manager). |

## Common fields

These fields exist in every export type:

| Field | Description |
| --- | --- |
| **Title** | Name of the export configuration, shown in the export list. |
| **Sub-Organization** (optional) | If empty, the export applies to the main organization. If selected, it applies only to that sub-organization. |
| **Document Type** | The document type this export applies to. |

## Fields by export type

### Webhook

<figure><img src="../../../../.gitbook/assets/prior-t006-en.png" alt="Webhook export configuration"><figcaption><p>Webhook export configuration</p></figcaption></figure>

| Field | Description |
| --- | --- |
| **Export URL** | The destination URL to which the document is sent. |

### SFTP

<figure><img src="../../../../.gitbook/assets/prior-t007-en.png" alt="SFTP export configuration"><figcaption><p>SFTP export configuration</p></figcaption></figure>

| Field | Description |
| --- | --- |
| **Username** | Username for the SFTP server. |
| **Password** | Password of the SFTP account. The account needs write access to the folder. |
| **Server URL** | Hostname or IP address of the SFTP server. |
| **Port** | Port of the SFTP server. |
| **Folder** | Path on the server where documents are uploaded (for example `/incoming/invoices/`). The folder must exist and be writable. |
| **XSLT File (optional)** | Transforms the default DocBits export format. Use it only if the receiving system needs a different structure. Leave it empty if the default format is sufficient. |

**Advanced settings**

| Setting | Description |
| --- | --- |
| **Filename Export Mode** | Whether the exported file keeps its original filename or is renamed with the DocBits document ID. |
| **Include Document History** | If enabled, the exported file includes the document history, based on the logs available on the dashboard. |

<figure><img src="../../../../.gitbook/assets/prior-u016-en.png" alt="Advanced SFTP export options"><figcaption><p>Advanced SFTP export options.</p></figcaption></figure>

### Infor Export to SFTP

<figure><img src="../../../../.gitbook/assets/prior-u017-en.png" alt="Infor Export to SFTP configuration"><figcaption><p>Infor Export to SFTP configuration</p></figcaption></figure>

| Field | Description |
| --- | --- |
| **IDM Mapping File** | Select a mapping file from the file manager. See the [IDM Mapping Guide](../../../../infor-integration-and-configuration/exporting-to-infor/creating-an-idm-mapping-file.md). |
| **BOD Mapping File** | Select a mapping file from the file manager. See the [BOD Mapping Guide](../../../../infor-integration-and-configuration/exporting-to-infor/creating-a-bod-mapping-file.md). |
| **Folder** | Path on the server where documents are uploaded (for example `/incoming/invoices/`). The folder must exist and be writable. |

### SMB

<figure><img src="../../../../.gitbook/assets/prior-u018-en.png" alt="SMB export configuration"><figcaption><p>SMB export configuration</p></figcaption></figure>

| Field | Description |
| --- | --- |
| **Username** | Username for the SMB share. |
| **Password** | Password for SMB authentication. |
| **Server URL** | Address of the SMB server. |
| **Port** | Port of the SMB share. |
| **Folder** | Folder path within the share where documents are saved (for example `/incoming/invoices/`). The folder must exist and be writable. |
| **JPL Mapping File (optional)** | Transforms the exported data before it is written to the share. Use it only if the data must match external formatting or system expectations. Leave it empty if no transformation is needed. |

### Infor IDM

<figure><img src="../../../../.gitbook/assets/prior-u019-en.png" alt="Infor IDM export configuration"><figcaption><p>Infor IDM export configuration</p></figcaption></figure>

| Field | Description |
| --- | --- |
| **ION Mapping File** | Select a mapping file from the file manager. |
| **IDM Mapping File** | Select a mapping file from the file manager. See the [IDM Mapping Guide](../../../../infor-integration-and-configuration/exporting-to-infor/creating-an-idm-mapping-file.md). |
| **Cloud / On-Prem toggle** | Cloud: select this for Infor CloudSuite. On-Prem: select this if Infor is self-hosted. |

### Infor ION

<figure><img src="../../../../.gitbook/assets/prior-u020-en.png" alt="Infor ION export configuration"><figcaption><p>Infor ION export configuration</p></figcaption></figure>

| Field | Description |
| --- | --- |
| **ION Mapping File** | Select a mapping file from the file manager. |
| **BOD Mapping File** | Select a mapping file from the file manager. See the [BOD Mapping Guide](../../../../infor-integration-and-configuration/exporting-to-infor/creating-a-bod-mapping-file.md). |
| **Cloud / On-Prem toggle** | Cloud: select this for Infor CloudSuite. On-Prem: select this if Infor is self-hosted. |

### Infor IDM + ION BOD

<figure><img src="../../../../.gitbook/assets/prior-u021-en.png" alt="Infor IDM + ION BOD export configuration"><figcaption><p>Infor IDM + ION BOD export configuration</p></figcaption></figure>

| Field | Description |
| --- | --- |
| **ION Mapping File** | Select a mapping file from the file manager. |
| **IDM Mapping File** | Select a mapping file from the file manager. See the [IDM Mapping Guide](../../../../infor-integration-and-configuration/exporting-to-infor/creating-an-idm-mapping-file.md). |
| **BOD Mapping File** | Select a mapping file from the file manager. See the [BOD Mapping Guide](../../../../infor-integration-and-configuration/exporting-to-infor/creating-a-bod-mapping-file.md). |
| **Cloud / On-Prem toggle** | Cloud: select this for Infor CloudSuite. On-Prem: select this if Infor is self-hosted. |

### Infor IDM + LN (CloudSuite)

<figure><img src="../../../../.gitbook/assets/prior-u022-en.png" alt="Infor IDM + LN export configuration"><figcaption><p>Infor IDM + LN export configuration</p></figcaption></figure>

| Field | Description |
| --- | --- |
| **ION Mapping File** | Select a mapping file from the file manager. |
| **IDM Mapping File** | Select a mapping file from the file manager. See the [IDM Mapping Guide](../../../../infor-integration-and-configuration/exporting-to-infor/creating-an-idm-mapping-file.md). |
| **LN Mapping File** | Select a mapping file from the file manager. See the [LN Mapping Example](../../../../infor-integration-and-configuration/exporting-to-infor/ln/example-export-ln/). |

### Infor IDM + M3 (CloudSuite)

<figure><img src="../../../../.gitbook/assets/prior-u023-en.png" alt="Infor IDM + M3 export configuration"><figcaption><p>Infor IDM + M3 export configuration</p></figcaption></figure>

| Field | Description |
| --- | --- |
| **ION Mapping File** | Select a mapping file from the file manager. |
| **IDM Mapping File** | Select a mapping file from the file manager. See the [IDM Mapping Guide](../../../../infor-integration-and-configuration/exporting-to-infor/creating-an-idm-mapping-file.md). |
| **M3 Mapping File** | Select a mapping file from the file manager. See the [M3 Mapping Example](../../../../infor-integration-and-configuration/exporting-to-infor/m3/example-export-m3.md). |

### Infor IDM + M3 (toml) (CloudSuite)

For the mapping structure, setup and verification, see [M3 export with a TOML mapping](../../../../infor-integration-and-configuration/exporting-to-infor/m3/toml-mapping.md).

<figure><img src="../../../../.gitbook/assets/prior-u024-en.png" alt="Infor IDM + M3 export configuration with TOML"><figcaption><p>Infor IDM + M3 export configuration with TOML</p></figcaption></figure>

| Field | Description |
| --- | --- |
| **ION Mapping File** | Select a mapping file from the file manager. |
| **IDM Mapping File** | Select a mapping file from the file manager. See the [IDM Mapping Guide](../../../../infor-integration-and-configuration/exporting-to-infor/creating-an-idm-mapping-file.md). |
| **M3 toml Mapping File** | Select a mapping file from the file manager, or use the **Select TOML** option to use a TOML file created with the rule manager. See the [Rule Manager Guide](../rule-manager/). |

## Video tutorial: Configure and test an ERP export

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/erp-export-admin/v1/en.mp4" %}
Configure and test an ERP export
{% endembed %}

[Watch with subtitles and chapter navigation](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/erp-export-admin/v1/en.html)

The video uses a dedicated test configuration with synthetic invoices and a test receiver that makes no postings in a production ERP. Some native product labels may remain in another language; technical field IDs are preserved.

### Steps shown in the video

1. In the export configuration, check the document type, the organization and the export type. The example uses a generic API export in the cloud. Credentials (JSON) and the TOML field mapping are separate files.
2. Upload the corrected TOML mapping file and save the configuration. Reopen it to confirm the change was saved.
3. Return to the invoice with the failed export and restart the export once. Wait for processing to finish; an accepted request alone does not prove a successful transfer.
4. Check that DocBits shows the invoice as finished and that the receiver's receipt matches the invoice (invoice number, supplier, amount, currency).

<figure><img src="../../../../.gitbook/assets/admin-configuration-en-recovery-export-v1.png" alt="Export configuration scoped to the training document type"><figcaption><p>Export configuration scoped to the training document type.</p></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/admin-receipt-en-recovery-export-v1.png" alt="Receipt at the test receiver; no ERP posting"><figcaption><p>Receipt at the test receiver. A receipt confirms the transfer, not an ERP posting.</p></figcaption></figure>

{% hint style="info" %}
In the video, the invoice number sent to the receiver comes from the DocBits field `invoice_id`. The test covers header data only. Line items and ERP postings need their own business checks for each project. In real projects, the target system, permissions and sub-organization must match the intended process.
{% endhint %}
