# M3

[M3-Export mit einer TOML-Zuordnung](toml-mapping.md)

## Schritt 1: Einen Connection Point erstellen

1. Navigieren Sie zu **OS > ION > Connect > Connection Points**
2. Klicken Sie auf **Add** und wählen Sie **IMS via API Gateway** als Connection Type.
3. Konfigurieren Sie die folgenden Einstellungen:
   * **Name**: Setzen Sie auf `DocBits_Export`.
   * **Description**: Setzen Sie auf `DocBits_Export`.
   * **Uncheck**: _Application has IMS End Point_.
   * **ION API Client ID**:
     * Öffnen Sie die ION API Datei.
     * Suchen Sie nach `"ci"` innerhalb der Datei.
     * Kopieren Sie den Wert innerhalb der Anführungszeichen (ohne die Anführungszeichen).

![](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/refs/heads/main/public_docs/.gitbook/assets/export_to_m3_from_docbits_1.png)

4. Fügen Sie unter **Documents** `Sync.CaptureDocument` hinzu.

![](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/refs/heads/main/public_docs/.gitbook/assets/export_to_m3_from_docbits_2.png)

5. Klicken Sie auf **Save**, um die Konfiguration abzuschließen.

## Schritt 2: Mappings hochladen

{% file src="../../../.gitbook/assets/CaptureDocument_to_ProcessSupplierInvoice.xml" %}

1. Laden Sie die M3 Mapping Datei herunter.
2. Navigieren Sie zu **Infor** > **OS** > **ION** > **Connect** > **Mappings**.
3. Klicken Sie auf **Import** und wählen Sie die entsprechende Mapping Datei für **M3**.

![](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/refs/heads/main/public_docs/.gitbook/assets/export_to_m3_from_docbits_3.png)

4. Sobald die Dateien importiert sind, bestätigen Sie die Mappings, um sie zu aktivieren.

![](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/refs/heads/main/public_docs/.gitbook/assets/export_to_m3_from_docbits_4.png)

## Schritt 3: Den Data Flow erstellen

1. Navigieren Sie zu **OS** -> **ION** -> **Connect** -> **Data Flows**.
2. Klicken Sie auf **Add** und wählen Sie **Document Flow**.
3. Geben Sie die Details ein:
   * **Name**: `DocBits_Export_to_M3`
4. Fügen Sie Nodes zum Flow hinzu:

#### Application Node

1. Fügen Sie einen **Application Node** zum Flow hinzu.
   * **Name**: `DocBits` oder `DocBits-Export`.
2. Klicken Sie auf **Add** und wählen Sie den **Connection Point**, der in Schritt 1 erstellt wurde.

![](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/refs/heads/main/public_docs/.gitbook/assets/export_to_m3_from_docbits_5.png)

3. Klicken Sie auf das **Document Icon** neben dem Application Node.
   * Klicken Sie auf **Add** und wählen Sie `Sync.CaptureDocument`.

![](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/refs/heads/main/public_docs/.gitbook/assets/export_to_m3_from_docbits_6.png)

#### Mapping Node

1. Fügen Sie einen **Mapping Node** rechts vom Application Node hinzu.
   * **Name**: `Capt2process`.
   * **Mapping**: `CaptureDocument_to_ProcessSupplierInvoice`.

![](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/refs/heads/main/public_docs/.gitbook/assets/export_to_m3_from_docbits_7.png)

#### Application Node

1. Fügen Sie einen **Application Node** rechts vom vorherigen Mapping Node hinzu.
   * **Name**: `M3`.
2. Klicken Sie auf **Add** und wählen Sie die **M3 Application** vom Kunden.

![](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/refs/heads/main/public_docs/.gitbook/assets/export_to_m3_from_docbits_8.png)

3. Klicken Sie auf das **Document Icon** neben dem Application Node.
   * Klicken Sie auf **Add** und wählen Sie `Acknowledge.SupplierInvoice`.

![](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/refs/heads/main/public_docs/.gitbook/assets/export_to_m3_from_docbits_9.png)

#### API Node

1. Fügen Sie einen **API Node** rechts vom Application Node hinzu.
   * **Name**: `DocBits-Error`.
   * **ION API Connector**: `DocBits_Import`.
   * Wenn `DocBits_Import` nicht existiert, siehe **Schritt 1** und **Schritt 2** der Import from M3 Dokumentation, um den Connection Point zu erstellen.

![](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/refs/heads/main/public_docs/.gitbook/assets/export_to_m3_from_docbits_10.png)

#### Flow speichern und aktivieren

* Sobald alle Nodes hinzugefügt und konfiguriert sind, klicken Sie auf **Save**.
* Aktivieren Sie den Flow, um die Einrichtung abzuschließen.

<figure><img src="../../../.gitbook/assets/m3-historical-ion-activation-example.png" alt="Historisches englischsprachiges Infor-ION-Beispiel: Der Pfeil zeigt auf das Aktivierungssymbol eines Demo-Datenflusses. Die Abbildung belegt keinen ausgeführten Export."><figcaption><p>Historisches englischsprachiges Infor-ION-Beispiel: Der Pfeil zeigt auf das Aktivierungssymbol eines Demo-Datenflusses. Die Abbildung belegt keinen ausgeführten Export.</p></figcaption></figure>

## Schritt 4: Export in DocBits konfigurieren

### On-Premises

1. Öffnen Sie **DocBits**.
2.  Navigieren Sie zu **Einstellungen > Dokumentenverarbeitung > Export**.

    Prüfen Sie für den BOD-Export die Verbindung zu ION · [Export](../../../administration-and-setup/settings/document-processing/export/README.md)
3. Erstellen Sie einen neuen Export:
   * **Auswählen**: **Infor IDM + ION BOD**.
   * **Titel**: Wählen Sie einen aussagekräftigen Titel.
   * **Dokumenttyp**: Setzen Sie auf **Rechnung**.
   * **Unterorganisation**: Kann leer gelassen werden oder auf eine bestimmte Unterorganisation gesetzt werden, falls erforderlich.
4. **Laden Sie die erforderlichen Dateien hoch**:
   * **ION Mapping File**: Diese finden Sie unter **Infor OS → API Gateway → Authorized Apps**. Suchen Sie nach der **DocBits** App, öffnen Sie sie und laden Sie die Credentials herunter.
   * **IDM Mapping File**: Verwenden Sie die für diesen Dokumenttyp und die Zielumgebung erstellte Zuordnungsdatei.
   * **BOD Mapping File**: Verwenden Sie die für diesen Dokumenttyp und die Zielumgebung erstellte Zuordnungsdatei.

### Cloud

1. Öffnen Sie **DocBits**.
2.  Navigieren Sie zu **Einstellungen > Dokumentenverarbeitung > Export**.

    Prüfen Sie für die Cloud-Variante den M3-API-Export · [Export](../../../administration-and-setup/settings/document-processing/export/README.md)
3. Erstellen Sie einen neuen Export:
   * **Auswählen**: **Infor IDM + M3 (API)**.
   * **Titel**: Wählen Sie einen aussagekräftigen Titel.
   * **Dokumenttyp**: Setzen Sie auf **Rechnung**.
   * **Unterorganisation**: Kann leer gelassen werden oder auf eine bestimmte Unterorganisation gesetzt werden, falls erforderlich.
4. **Laden Sie die erforderlichen Dateien hoch**:
   * **ION Mapping File**: Diese finden Sie unter **Infor OS → API Gateway → Authorized Apps**. Suchen Sie nach der **DocBits** App, öffnen Sie sie und laden Sie die Credentials herunter.
   * **IDM Mapping File**: Verwenden Sie die für diesen Dokumenttyp und die Zielumgebung erstellte Zuordnungsdatei.
   * **M3 Mapping File**: Verwenden Sie die für diesen Dokumenttyp und die Zielumgebung erstellte Zuordnungsdatei.

### Cloud mit TOML

1. Öffnen Sie **DocBits**.
2.  Navigieren Sie zu **Einstellungen > Dokumentenverarbeitung > Export**.

    Prüfen Sie vor dem Hochladen die Zuordnung der TOML-Datei zum Dokumenttyp · [Export](../../../administration-and-setup/settings/document-processing/export/README.md)
3. Erstellen Sie einen neuen Export:
   * **Auswählen**: **Infor IDM + M3 (API)**.
   * **Titel**: Wählen Sie einen aussagekräftigen Titel.
   * **Dokumenttyp**: Setzen Sie auf **Rechnung**.
   * **Unterorganisation**: Kann leer gelassen werden oder auf eine bestimmte Unterorganisation gesetzt werden, falls erforderlich.
4. **Laden Sie die erforderlichen Dateien hoch**:
   * **ION Mapping File**: Diese finden Sie unter **Infor OS → API Gateway → Authorized Apps**. Suchen Sie nach der **DocBits** App, öffnen Sie sie und laden Sie die Credentials herunter.
   * **IDM Mapping File**: Verwenden Sie die für diesen Dokumenttyp und die Zielumgebung erstellte Zuordnungsdatei.
   * **M3 toml Mapping File**: Verwenden Sie die für diesen Dokumenttyp und die Zielumgebung erstellte Zuordnungsdatei.
