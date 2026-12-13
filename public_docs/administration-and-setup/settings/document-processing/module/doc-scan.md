---
description: Create documents in DocBits using a local scanner and Doc Scan.
---

# Doc Scan

## Download and install the scanner software

On the DocBits dashboard, click Scan Document.

<figure><img src="../../../../.gitbook/assets/doc_scan_dashboard_button.png" alt="Scan Document button on the DocBits dashboard"><figcaption></figcaption></figure>

If the local scanner software is not installed, DocBits displays a download prompt. Choose the download for your operating system.

<figure><img src="../../../../.gitbook/assets/doc_scan_download_prompt.png" alt="Prompt to download the local scanner software"><figcaption></figcaption></figure>

Open the downloaded installation file. The illustrated installer is for macOS; follow the instructions for your operating system.

<figure><img src="../../../../.gitbook/assets/doc_scan_installer_start.png" alt="Start of the scanner software installer"><figcaption></figcaption></figure>

In the illustrated installer, click Continue, accept the software license with Agree, and continue. Check the destination and required space, then click Install. The displayed 33.6 MB applies to that installer version; the space required can change with the version.

When installation is complete, close the installer.

<figure><img src="../../../../.gitbook/assets/doc_scan_installation_complete.png" alt="Scanner software installation complete"><figcaption></figcaption></figure>

Open https://local.polydocs.io:12500/ in your browser to test the local service. If the browser cannot reach it and you use a FRITZ!Box, check the DNS rebind settings described below.

<figure><img src="../../../../.gitbook/assets/doc_scan_browser_test_error.png" alt="Browser error while testing the local scanner service"><figcaption></figcaption></figure>

When the local service page appears, click DocBits to open DocBits.

<figure><img src="../../../../.gitbook/assets/doc_scan_browser_test_success.png" alt="Local scanner service page after a successful connection"><figcaption></figcaption></figure>

Sign in on the DocBits login page to access your dashboard.

<figure><img src="../../../../.gitbook/assets/doc_scan_login_redirect.png" alt="DocBits login page reached from the local service"><figcaption></figcaption></figure>

Activate Doc Scan as an administrator under **Settings → Document Processing → Module → Document Integration → Document Type**: switch on **Document scan**. A subscription dialog opens first; the switch stays off until you confirm it. Only organisation administrators can change this setting. Without the switch, the **Scan Document** button is not available on the dashboard.

<figure><img src="../../../../.gitbook/assets/modules-doc-scan-row-20261207.png" alt="The Document scan switch in the Document Type card of Settings → Module → Document Integration, switched on."><figcaption><p>The <strong>Document scan</strong> switch in the Document Type card.</p></figcaption></figure>

## FRITZ!Box network settings

If https://local.polydocs.io:12500/ cannot be reached because a FRITZ!Box blocks DNS responses referring to private addresses, the browser may report a DNS timeout. The FRITZ!Box uses this protection against DNS rebinding. For this local service, add a hostname exception:

1. In the German FRITZ!Box interface, open Heimnetz (home network), then Netzwerk (network).
2. Open the Netzwerkeinstellungen (network settings) tab.
3. Under DNS-Rebind-Schutz (DNS rebind protection), add local.polydocs.io to the hostname exceptions.
4. Click Übernehmen (apply) and test the local service again.

## Uninstall Doc2Scan Service Manager

To uninstall Doc2Scan Manager on macOS, run:

```bash
sudo bash /Library/doc2scan/uninstall.sh
```

## Scanner compatibility

sane-airscan is a SANE backend for Apple AirScan/eSCL and Microsoft WSD (WS-Scan, Web Services for Devices). These are network scanning protocols.

Consult the [maintained sane-airscan compatibility information](https://github.com/alexpevzner/sane-airscan) for reported device and protocol support. Protocol availability or a report for sane-airscan does not guarantee that every device feature works in Doc Scan. Test your scanner with the required Doc Scan workflow.

**Related guides** · [Module](README.md)
