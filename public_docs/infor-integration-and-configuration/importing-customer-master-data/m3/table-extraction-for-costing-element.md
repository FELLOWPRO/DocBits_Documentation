# Tabellenextraktion für Costing Element

Navigieren Sie zu **Einstellungen → Dokumentenverarbeitung → Dokumenttypen → Klassifizierung und Extraktion** und öffnen Sie den Bereich **Extraktion**. Dort finden Sie die Einstellung **Tabellenextraktion für Kalkulationselement**.

<figure><img src="../../../.gitbook/assets/table-extraction-costing-element-20261207-de.png" alt="Der Bereich Extraktion in Klassifizierung und Extraktion mit der Einstellung Tabellenextraktion für Kalkulationselement"><figcaption></figcaption></figure>

<mark style="color:red;">**Hinweis:**</mark> Um die Tabellenextraktion für **Costing Elements** zu aktivieren, müssen Sie zunächst die entsprechende Costing-Element-Tabelle in **DocBits** importieren. Ohne diese Konfiguration werden Benutzer beim Öffnen eines Dokuments auf den folgenden Fehler stoßen:

_**„Costing elements are not properly configured. Please ask your admin to configure it."**_

## Schritte zum Import von Costing Elements aus M3

1. **Zugriff auf PPS280 in M3:**
   * Drücken Sie auf der M3-Startseite `Command + R` und suchen Sie nach **PPS280**.
   * Wählen Sie eine beliebige/alle Zeilen aus den Ergebnissen aus.
2. **Daten exportieren:**
   *   Klicken Sie im nächsten Menü auf **TOOLS → Export to Excel**.\\

       <figure><img src="../../../.gitbook/assets/image (433) (1).png" alt=""><figcaption></figcaption></figure>
   *   Wählen Sie **Export All Rows** und drücken Sie dann **EXPORT**.

       <figure><img src="../../../.gitbook/assets/image (435) (1).png" alt=""><figcaption></figcaption></figure>
3. **Excel-Datei bearbeiten:**\
   Öffnen Sie die heruntergeladene Excel-Datei und nehmen Sie die folgenden Änderungen vor:
   * **Spalten umbenennen:**
     * Spalte A → `costing_element`
     * Spalte B → `description`
     * Spalte H → `charge_operator`
     * Spalte J → `charge_type`
     * Spalte K → `distribution_method`
     * Spalte L → `distribution_type`
     * Spalte N → `charge_sequence_number`.
       * Geben Sie die entsprechenden Sequenznummern ein.
       * Wenn das Feld leer gelassen wird, verwendet das System standardmäßig **10**.
   * **Entfernen Sie alle anderen Spalten**, die **oben nicht aufgeführt sind**, auch wenn sie **Daten enthalten oder nicht leer sind**.
4. **Visuelles Beispiel – Vorher und Nachher:**\
   Nachfolgend finden Sie Beispiele der Excel-Datei _vor_ und _nach_ der Anwendung der erforderlichen Änderungen:
   *   **Vor der Änderung:**

       <figure><img src="../../../.gitbook/assets/image (4) (1) (1) (1) (1) (1) (1) (1) (1) (2).png" alt=""><figcaption></figcaption></figure>
   *   **Nach der Änderung:**

       <figure><img src="../../../.gitbook/assets/image (2) (1) (1) (1) (1) (1) (1) (1) (1) (1) (1).png" alt=""><figcaption></figcaption></figure>
5. **In CSV konvertieren:**
   * Speichern Sie die geänderte Excel-Datei als `.csv`
6. **In DocBits hochladen:**

* Gehen Sie zu **Einstellungen → Dokumentenverarbeitung → Stammdaten**
*   Klicken Sie auf das Plus neben **Importiert**

    <figure><img src="../../../.gitbook/assets/lookup-master-data-importiert-20261207-de.png" alt="Stammdaten mit der Gruppe Importiert und dem Plus-Symbol"><figcaption></figcaption></figure>
* Füllen Sie die erforderlichen Informationen aus
  * **Datenart**: `costing_element`
  * **Datei**: Wählen Sie Ihre geänderte `.csv`-Datei
  * **Begrenzungszeichen**: `,` (Komma; der Dialog zeigt zunächst `;`)
  * **Zum Konflikt**: Wählen Sie eine Strategie zur Konfliktlösung
  *   **ID automatisch generieren**: Stellen Sie sicher, dass diese Option **aktiviert** ist\\

      <figure><img src="../../../.gitbook/assets/upload-csv-dialog-20261207-de.png" alt="Der Dialog CSV hochladen mit Datenart, Datei, Begrenzungszeichen, Zum Konflikt, Alle ersetzen und ID automatisch generieren"><figcaption></figcaption></figure>

**Passende Anleitungen** · [M3](README.md) · [Feldzuordnungen](../field-mappings.md)
