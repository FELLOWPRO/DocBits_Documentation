# Export

Die ERP-spezifische Einrichtung und Abnahme beschreiben [Infor-LN-Integration](../../../../infor-integration-and-configuration/exporting-to-infor/ln/README.md) und [Infor-CSD-Integration](../../../../infor-integration-and-configuration/exporting-to-infor/csd/README.md). Diese Dokumentexporte sind vom [Lieferantenportal-Export](../../supplier-setting/README.md) getrennt.

Exporte senden freigegebene Dokumente und ihre extrahierten Daten an ein Zielsystem: Ihr ERP, ein Archiv wie Infor IDM, einen Dateiserver oder jedes System, das einen Webhook akzeptiert. Hier legen Sie je Dokumenttyp eine oder mehrere Exportkonfigurationen fest. Welche Konfiguration für ein Dokument läuft, hängt von seinem Dokumenttyp und optional von seiner Unterorganisation ab.

## Wo Sie die Einstellung finden

**Einstellungen → Dokumentenverarbeitung → Exportieren** (Seitenleistengruppe **Dokumentenverarbeitung**).

<figure><img src="../../../../.gitbook/assets/s150-export_settings_menu_access-de.png" alt="Exportkonfiguration über die Gruppe Dokumentenverarbeitung in den Einstellungen öffnen."><figcaption><p>Exportkonfiguration über die Gruppe Dokumentenverarbeitung in den Einstellungen öffnen.</p></figcaption></figure>

## Die Exportliste

Die Exportseite zeigt alle konfigurierten Exporte und ob sie aktiv sind. Jede Zeile zeigt:

* **Statusanzeige**: Grün bedeutet, dass der Export aktiv ist, Rot, dass er deaktiviert ist.
* **Name**: der Name der Exportkonfiguration.
* **Dokumenttyp**: der Dokumenttyp, für den der Export konfiguriert ist.
* **Unterorganisation**: gesetzt, wenn der Export auf eine Unterorganisation beschränkt ist.
* **Exportmethode**: wohin das Dokument gesendet wird (zum Beispiel Infor, IDM, SFTP).
* **Aktionen**: die Konfiguration bearbeiten, löschen oder aktivieren/deaktivieren.

### Regeln für aktive Exporte

Für jeden Dokumenttyp innerhalb einer Organisation oder Unterorganisation gilt:

* Sie können **nur einen aktiven Infor-Export** haben.
* Sie können **nur einen aktiven Nicht-Infor-Export** haben (zum Beispiel Webhook oder SFTP).

Sie können für denselben Dokumenttyp gleichzeitig einen aktiven Infor-Export und einen aktiven Nicht-Infor-Export haben. Sie können auch unterschiedliche Exporte für unterschiedliche Unterorganisationen konfigurieren, zum Beispiel einen Infor-Export für Unterorganisation A und einen anderen für Unterorganisation B.

### Aktivierung im Bearbeitungsformular

Eine bestehende Exportkonfiguration hat im Fußbereich ihres Bearbeitungsformulars einen Schalter **Aktiv** direkt neben **Speichern**.

1. Öffnen Sie die Konfiguration über **Bearbeiten**.
2. Stellen Sie den Schalter **Aktiv** auf den gewünschten Zustand und wählen Sie **Speichern**.

DocBits aktiviert oder deaktiviert die Konfiguration danach mit derselben Prüfung, die auch die Liste verwendet: Ist für denselben Dokumenttyp bereits eine andere Konfiguration aktiv, wird das Aktivieren abgelehnt. Das Speichern des Formulars ändert den gespeicherten Status nicht mehr von selbst; der Schalter im Fußbereich und die Statusanzeige in der Liste zeigen immer denselben Zustand.

<figure><img src="../../../../.gitbook/assets/core2163-export-edit-active-toggle-de.png" alt="Der Schalter Aktiv neben Speichern im Bearbeitungsformular der Exportkonfiguration."><figcaption><p>Der Schalter Aktiv neben Speichern im Bearbeitungsformular der Exportkonfiguration.</p></figcaption></figure>

## Einen neuen Export erstellen

1. Wählen Sie **Neu**.
2. Wählen Sie den **Exporttyp** (siehe Tabelle unten).
3. Füllen Sie die gemeinsamen Felder und die Felder des Exporttyps aus.
4. Speichern Sie die Konfiguration.

<figure><img src="../../../../.gitbook/assets/s150-export_create_new_button-de.png" alt="Das Formular für eine neue Exportkonfiguration."><figcaption><p>Das Formular für eine neue Exportkonfiguration.</p></figcaption></figure>

## Welchen Exporttyp brauche ich?

Die Aufnahmen auf dieser Seite verwenden die deutsche Oberfläche. Technische Bezeichnungen, einige Platzhalter und **Deployment Type** bleiben im Produkt englisch. Der Exporttyp **SMB** wird in der Auswahl derzeit als **KMU** angezeigt.

| Exporttyp | Verwenden Sie ihn, wenn |
| --- | --- |
| **Webhook** | Ein System von Ihnen Dokumente über eine HTTP-URL entgegennimmt. |
| **SFTP** | Sie Dateien an einen SFTP-Server liefern, optional mit einer XSLT-Datei transformiert. |
| **SMB** | Sie Dateien an eine Windows-Netzwerkfreigabe liefern, optional mit einer JPL-Mapping-Datei transformiert. |
| **Infor Export to SFTP** | Sie die Ausgabe des Infor-Mappings (IDM und BOD) in einen SFTP-Ordner senden. |
| **Infor IDM** | Sie Dokumente in Infor IDM archivieren. |
| **Infor ION** | Sie Dokumente über ION als BOD an Infor senden. |
| **Infor IDM + ION BOD** | Sie in IDM archivieren und in einer Konfiguration ein BOD über ION senden. |
| **Infor IDM + LN** | Sie in IDM archivieren und in Infor ERP (LN) für CloudSuite buchen. |
| **Infor IDM + M3** | Sie in IDM archivieren und in Infor M3 für CloudSuite buchen. |
| **Infor IDM + M3 (toml)** | Wie oben, aber das M3-Mapping ist eine TOML-Datei (zum Beispiel mit dem Regelmanager erstellt). |

## Gemeinsame Felder

Diese Felder gibt es in jedem Exporttyp:

| Feld | Beschreibung |
| --- | --- |
| **Konfigurationstitel** | Name der Exportkonfiguration, angezeigt in der Exportliste. |
| **Unterorganisation** (optional) | Wenn leer, gilt der Export für die Hauptorganisation. Wenn gewählt, gilt er nur für diese Unterorganisation. |
| **Dokumenttyp** | Der Dokumenttyp, für den dieser Export gilt. |

## Felder je Exporttyp

### Webhook

<figure><img src="../../../../.gitbook/assets/export_webhook_configuration-de.png" alt="Webhook-Exportkonfiguration"><figcaption><p>Webhook-Exportkonfiguration</p></figcaption></figure>

| Feld | Beschreibung |
| --- | --- |
| **Export URL** | Die Ziel-URL, an die das Dokument gesendet wird. |

### SFTP

<figure><img src="../../../../.gitbook/assets/export_sftp_configuration-de.png" alt="SFTP-Exportkonfiguration"><figcaption><p>SFTP-Exportkonfiguration</p></figcaption></figure>

| Feld | Beschreibung |
| --- | --- |
| **Benutzername** | Benutzername für den SFTP-Server. |
| **Passwort** | Passwort des SFTP-Kontos. Das Konto braucht Schreibzugriff auf den Ordner. |
| **Server-URL** | Hostname oder IP-Adresse des SFTP-Servers. |
| **Port** | Port des SFTP-Servers. |
| **Exportordnerpfad** | Pfad auf dem Server, in den Dokumente hochgeladen werden (zum Beispiel `/incoming/invoices/`). Der Ordner muss existieren und beschreibbar sein. |
| **XSLT-Transformationsdatei (optional)** | Transformiert das Standard-Exportformat von DocBits. Verwenden Sie sie nur, wenn das empfangende System eine andere Struktur braucht. Lassen Sie sie leer, wenn das Standardformat ausreicht. |

**Erweiterte Einstellungen**

| Einstellung | Beschreibung |
| --- | --- |
| **Dateiname Exportmodus** | Gibt an, ob die exportierte Datei ihren ursprünglichen Dateinamen behält oder mit der DocBits-Dokument-ID umbenannt wird. |
| **Dokumentenverlauf einbeziehen** | Wenn aktiviert, enthält die exportierte Datei den Dokumentenverlauf, basierend auf den im Dashboard verfügbaren Protokollen. |

<figure><img src="../../../../.gitbook/assets/s50-export_sftp_3-de.png" alt="Erweiterte SFTP-Exportoptionen für Dateinamen und Dokumentenverlauf."><figcaption><p>Erweiterte SFTP-Exportoptionen für Dateinamen und Dokumentenverlauf.</p></figcaption></figure>

### Infor Export to SFTP

<figure><img src="../../../../.gitbook/assets/s50-export_infor_sftp_configuration-de.png" alt="Konfiguration Infor Export to SFTP"><figcaption><p>Konfiguration Infor Export to SFTP</p></figcaption></figure>

| Feld | Beschreibung |
| --- | --- |
| **IDM-Mapping-Datei** | Wählen Sie eine Mapping-Datei aus dem Dateimanager. Siehe den [IDM-Mapping-Leitfaden](../../../../infor-integration-and-configuration/exporting-to-infor/creating-an-idm-mapping-file.md). |
| **BOD-Zuordnungsdatei** | Wählen Sie eine Mapping-Datei aus dem Dateimanager. Siehe den [BOD-Mapping-Leitfaden](../../../../infor-integration-and-configuration/exporting-to-infor/creating-a-bod-mapping-file.md). |
| **Exportordnerpfad** | Pfad auf dem Server, in den Dokumente hochgeladen werden (zum Beispiel `/incoming/invoices/`). Der Ordner muss existieren und beschreibbar sein. |

### SMB

<figure><img src="../../../../.gitbook/assets/s50-export_smb_configuration-de.png" alt="SMB-Exportkonfiguration"><figcaption><p>SMB-Exportkonfiguration</p></figcaption></figure>

| Feld | Beschreibung |
| --- | --- |
| **Benutzername** | Benutzername für die SMB-Freigabe. |
| **Passwort** | Passwort für die SMB-Authentifizierung. |
| **Server-URL** | Adresse des SMB-Servers. |
| **Port** | Port der SMB-Freigabe. |
| **Exportordnerpfad** | Ordnerpfad innerhalb der Freigabe, in dem Dokumente gespeichert werden (zum Beispiel `/incoming/invoices/`). Der Ordner muss existieren und beschreibbar sein. |
| **JPL Mapping File (optional)** | Transformiert die exportierten Daten, bevor sie in die Freigabe geschrieben werden. Verwenden Sie sie nur, wenn die Daten externen Formatvorgaben oder Systemerwartungen entsprechen müssen. Lassen Sie sie leer, wenn keine Transformation nötig ist. |

### Infor IDM

<figure><img src="../../../../.gitbook/assets/s50-export_infor_idm_configuration-de.png" alt="Infor-IDM-Exportkonfiguration"><figcaption><p>Infor-IDM-Exportkonfiguration</p></figcaption></figure>

| Feld | Beschreibung |
| --- | --- |
| **ION API-Datei** | Wählen Sie eine Mapping-Datei aus dem Dateimanager. |
| **IDM-Mapping-Datei** | Wählen Sie eine Mapping-Datei aus dem Dateimanager. Siehe den [IDM-Mapping-Leitfaden](../../../../infor-integration-and-configuration/exporting-to-infor/creating-an-idm-mapping-file.md). |
| **Cloud / On-Prem Toggle** | Cloud: Wählen Sie dies für Infor CloudSuite. On-Prem: Wählen Sie dies, wenn Infor selbst gehostet wird. |

### Infor ION

<figure><img src="../../../../.gitbook/assets/s50-export_infor_ion_configuration-de.png" alt="Infor-ION-Exportkonfiguration"><figcaption><p>Infor-ION-Exportkonfiguration</p></figcaption></figure>

| Feld | Beschreibung |
| --- | --- |
| **ION API-Datei** | Wählen Sie eine Mapping-Datei aus dem Dateimanager. |
| **BOD-Zuordnungsdatei** | Wählen Sie eine Mapping-Datei aus dem Dateimanager. Siehe den [BOD-Mapping-Leitfaden](../../../../infor-integration-and-configuration/exporting-to-infor/creating-a-bod-mapping-file.md). |
| **Cloud / On-Prem Toggle** | Cloud: Wählen Sie dies für Infor CloudSuite. On-Prem: Wählen Sie dies, wenn Infor selbst gehostet wird. |

### Infor IDM + ION BOD

<figure><img src="../../../../.gitbook/assets/s50-export_infor_idm_ion_bod_configuration-de.png" alt="Exportkonfiguration Infor IDM + ION BOD"><figcaption><p>Exportkonfiguration Infor IDM + ION BOD</p></figcaption></figure>

| Feld | Beschreibung |
| --- | --- |
| **ION API-Datei** | Wählen Sie eine Mapping-Datei aus dem Dateimanager. |
| **IDM-Mapping-Datei** | Wählen Sie eine Mapping-Datei aus dem Dateimanager. Siehe den [IDM-Mapping-Leitfaden](../../../../infor-integration-and-configuration/exporting-to-infor/creating-an-idm-mapping-file.md). |
| **BOD-Zuordnungsdatei** | Wählen Sie eine Mapping-Datei aus dem Dateimanager. Siehe den [BOD-Mapping-Leitfaden](../../../../infor-integration-and-configuration/exporting-to-infor/creating-a-bod-mapping-file.md). |
| **Cloud / On-Prem Toggle** | Cloud: Wählen Sie dies für Infor CloudSuite. On-Prem: Wählen Sie dies, wenn Infor selbst gehostet wird. |

### Infor IDM + LN (CloudSuite)

<figure><img src="../../../../.gitbook/assets/s50-export_infor_idm_ln_configuration-de.png" alt="Exportkonfiguration Infor IDM + LN"><figcaption><p>Exportkonfiguration Infor IDM + LN</p></figcaption></figure>

| Feld | Beschreibung |
| --- | --- |
| **ION API-Datei** | Wählen Sie eine Mapping-Datei aus dem Dateimanager. |
| **IDM-Mapping-Datei** | Wählen Sie eine Mapping-Datei aus dem Dateimanager. Siehe den [IDM-Mapping-Leitfaden](../../../../infor-integration-and-configuration/exporting-to-infor/creating-an-idm-mapping-file.md). |
| **LN-Mapping-Datei** | Wählen Sie eine Mapping-Datei aus dem Dateimanager. Siehe das [LN-Mapping-Beispiel](../../../../infor-integration-and-configuration/exporting-to-infor/ln/example-export-ln/). |

### Infor IDM + M3 (CloudSuite)

<figure><img src="../../../../.gitbook/assets/s50-export_infor_idm_m3_configuration-de.png" alt="Exportkonfiguration Infor IDM + M3"><figcaption><p>Exportkonfiguration Infor IDM + M3</p></figcaption></figure>

| Feld | Beschreibung |
| --- | --- |
| **ION API-Datei** | Wählen Sie eine Mapping-Datei aus dem Dateimanager. |
| **IDM-Mapping-Datei** | Wählen Sie eine Mapping-Datei aus dem Dateimanager. Siehe den [IDM-Mapping-Leitfaden](../../../../infor-integration-and-configuration/exporting-to-infor/creating-an-idm-mapping-file.md). |
| **M3 Mapping-Datei** | Wählen Sie eine Mapping-Datei aus dem Dateimanager. Siehe das [M3-Mapping-Beispiel](../../../../infor-integration-and-configuration/exporting-to-infor/m3/example-export-m3.md). |

### Infor IDM + M3 (toml) (CloudSuite)

[M3-Export mit einer TOML-Zuordnung](../../../../infor-integration-and-configuration/exporting-to-infor/m3/toml-mapping.md)

<figure><img src="../../../../.gitbook/assets/s50-export_infor_idm_m3_toml_configuration-de.png" alt="Exportkonfiguration Infor IDM + M3 mit TOML"><figcaption><p>Exportkonfiguration Infor IDM + M3 mit TOML</p></figcaption></figure>

| Feld | Beschreibung |
| --- | --- |
| **ION API-Datei** | Wählen Sie eine Mapping-Datei aus dem Dateimanager. |
| **IDM-Mapping-Datei** | Wählen Sie eine Mapping-Datei aus dem Dateimanager. Siehe den [IDM-Mapping-Leitfaden](../../../../infor-integration-and-configuration/exporting-to-infor/creating-an-idm-mapping-file.md). |
| **M3-TOML-Zuordnungsdatei** | Wählen Sie eine Mapping-Datei aus dem Dateimanager oder verwenden Sie die Option **Select TOML**, um eine mit dem Regelmanager erstellte TOML-Datei zu verwenden. Siehe den [Regelmanager-Leitfaden](../rule-manager/). |

## Videoanleitung: ERP-Export einrichten und testen

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/erp-export-admin/v1/de.mp4" %}
ERP-Export einrichten und testen
{% endembed %}

[Mit Untertiteln und Kapiteln ansehen](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/erp-export-admin/v1/de.html)

Das Video verwendet eine eigene Testkonfiguration mit synthetischen Rechnungen und einen Testempfänger, der in einem produktiven ERP nichts bucht. Einzelne native Produktbeschriftungen können in einer anderen Sprache bleiben; technische Feld-IDs bleiben erhalten.

### Im Video gezeigte Schritte

1. Prüfen Sie in der Exportkonfiguration den Dokumenttyp, die Organisation und den Exporttyp. Das Beispiel verwendet einen generischen API-Export in der Cloud. Zugangsdaten (JSON) und die TOML-Feldzuordnung sind getrennte Dateien.
2. Laden Sie die korrigierte TOML-Mapping-Datei hoch und speichern Sie die Konfiguration. Öffnen Sie sie erneut, um zu prüfen, dass die Änderung gespeichert wurde.
3. Kehren Sie zur Rechnung mit dem fehlgeschlagenen Export zurück und starten Sie den Export einmal neu. Warten Sie, bis die Verarbeitung abgeschlossen ist; die Annahme des Auftrags allein belegt keine erfolgreiche Übertragung.
4. Prüfen Sie, ob DocBits die Rechnung als fertig anzeigt und ob der Empfangsbeleg des Empfängers zur Rechnung passt (Rechnungsnummer, Lieferant, Betrag, Währung).

<figure><img src="../../../../.gitbook/assets/admin-configuration-de-recovery-export-v1.png" alt="Exportkonfiguration für den Schulungsdokumenttyp."><figcaption><p>Exportkonfiguration für den Schulungsdokumenttyp.</p></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/admin-receipt-de-recovery-export-v1.png" alt="Empfangsbeleg beim Testempfänger; keine ERP-Buchung. Ein Beleg bestätigt die Übertragung, nicht eine ERP-Buchung."><figcaption><p>Empfangsbeleg beim Testempfänger; keine ERP-Buchung. Ein Beleg bestätigt die Übertragung, nicht eine ERP-Buchung.</p></figcaption></figure>

{% hint style="info" %}
Im Video stammt die an den Empfänger gesendete Rechnungsnummer aus dem DocBits-Feld `invoice_id`. Der Test deckt nur Kopfdaten ab. Positionsdaten und ERP-Buchungen brauchen in jedem Projekt eigene fachliche Prüfungen. In echten Projekten müssen Zielsystem, Berechtigungen und Unterorganisation zum vorgesehenen Prozess passen.
{% endhint %}
