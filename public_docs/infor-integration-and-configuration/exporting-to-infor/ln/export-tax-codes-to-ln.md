# Exportieren von Steuercodes nach LN

## **Übersicht:**

\
Dieser Leitfaden führt Sie durch den Einrichtungsprozess, um sicherzustellen, dass Steuercodes korrekt von DocBits nach LN exportiert werden.

## **Einzelne Steuercodes**

### **Schritt 1: Liste von Werten einrichten**

1.  Gehen Sie zu **Einstellungen** -> **Dokumentenverarbeitung** -> **Stammdaten** -> **Liste von Werten**.

    <figure><img src="../../../.gitbook/assets/site-extra-list-of-values-de.png" alt="Wertelisten in DocBits; organisationsbezogene Listennamen sind ausgeblendet."><figcaption><p>Wertelisten in DocBits; organisationsbezogene Listennamen sind ausgeblendet.</p></figcaption></figure>
2.  Klicken Sie auf **Neu**.

    <figure><img src="../../../.gitbook/assets/taxcodes-2-20261207-de.png" alt="Werteliste-Seite mit vorhandenen Listen und der Schaltfläche Neu"><figcaption></figcaption></figure>
3.  Erstellen Sie eine Liste mit dem Namen `Tax_Country` und klicken Sie auf **Speichern**.

    <figure><img src="../../../.gitbook/assets/taxcodes-3-20261207-de.png" alt="Dialog Neue Liste erstellen mit dem Namen Tax_Country" width="563"><figcaption></figcaption></figure>
4.  Erstellen Sie die folgenden drei zusätzlichen Listen:

    * `Tax_Code_Full`
    * `Tax_Code_Reduced`
    * `Tax_Code_Free`

    <div><figure><img src="../../../.gitbook/assets/taxcodes-28-20261207-de.png" alt="Dialog Neue Liste erstellen mit dem Namen Tax_Code_Full"><figcaption></figcaption></figure> <figure><img src="../../../.gitbook/assets/taxcodes-29-20261207-de.png" alt="Dialog Neue Liste erstellen mit dem Namen Tax_Code_Reduced"><figcaption></figcaption></figure> <figure><img src="../../../.gitbook/assets/taxcodes-30-20261207-de.png" alt="Dialog Neue Liste erstellen mit dem Namen Tax_Code_Free"><figcaption></figcaption></figure></div>
5.  Klicken Sie auf eine der neu erstellten Listen, um sie zu öffnen. Drücken Sie dann die Schaltfläche **Zeile hinzufügen**, um eine neue Zeile hinzuzufügen.

    <figure><img src="../../../.gitbook/assets/taxcode-4-20261207-de.png" alt="Werteliste-Seite mit der ausgewählten Liste Tax Country und der Schaltfläche Zeile hinzufügen oben rechts"><figcaption></figcaption></figure>
6.  Geben Sie die gewünschten jeweiligen Werte aus **LN** ein und drücken Sie **Speichern**, um die Änderungen zu speichern.

    * Wenn Sie mehrere Werte haben, können Sie erneut auf **Zeile hinzufügen** klicken, um für jeden weiteren Wert eine Zeile hinzuzufügen.

    <div><figure><img src="../../../.gitbook/assets/taxcodes-5-20261207-de.png" alt="Bereich Werte erstellen mit dem Wert DE im Feld Wert"><figcaption></figcaption></figure> <figure><img src="../../../.gitbook/assets/site-extra-list-value-new-de.png" alt="Leerer deutscher Dialog zum Anlegen eines Listenwerts. Der tatsächliche Titel „Werte schaffen“ ist missverständlich; „Englisch“ bezeichnet die ausgewählte Übersetzungssprache. Es wurde nichts gespeichert."><figcaption><p>Leerer deutscher Dialog zum Anlegen eines Listenwerts. Der tatsächliche Titel „Werte schaffen“ ist missverständlich; „Englisch“ bezeichnet die ausgewählte Übersetzungssprache. Es wurde nichts gespeichert.</p></figcaption></figure></div>

    * **HINWEIS:** Sie finden die Steuercodes in LN unter: **Common** → **Taxation** → **Master Data** → **Tax Codes** → **Tax Codes by Country**

    <figure><img src="../../../.gitbook/assets/TaxCodes_LN.png" alt=""><figcaption></figcaption></figure>

### **Schritt 2: Felder in DocBits hinzufügen**

1.  Navigieren Sie zu **Einstellungen** -> **Dokumentenverarbeitung** -> **Dokumenttypen**.

    <figure><img src="../../../.gitbook/assets/site-extra-document-types-de.png" alt="Dokumenttypen: Wählen Sie beim entsprechenden Typ die Felder. Es wurden keine Schalter verändert."><figcaption><p>Dokumenttypen: Wählen Sie beim entsprechenden Typ die Felder. Es wurden keine Schalter verändert.</p></figcaption></figure>
2.  Wählen Sie das Menü **Felder** für den Dokumenttyp, in dem Sie die Felder hinzufügen möchten.

    <figure><img src="../../../.gitbook/assets/taxcodes-7-20261207-de.png" alt="Dokumenttypen-Seite mit dem Link Felder des Typs Rechnung hervorgehoben"><figcaption></figcaption></figure>
3.  Unter **Steuersätze & Beträge** erstellen Sie sechs neue Felder wie folgt:

    <figure><img src="../../../.gitbook/assets/taxcodes-8-20261207-de.png" alt="Felder-Seite des Dokumenttyps Rechnung mit der Schaltfläche Feld erstellen in der Gruppe Steuersätze & Beträge"><figcaption></figcaption></figure>

<table data-header-hidden><thead><tr><th width="306"></th><th width="139"></th><th width="119"></th><th></th></tr></thead><tbody><tr><td><strong>Name</strong></td><td><strong>Titel</strong></td><td><strong>Feldtyp</strong></td><td><strong>Liste von Werten</strong></td></tr><tr><td><code>tax_country</code></td><td>Tax Country</td><td>Dropdown</td><td>Tax_Country</td></tr><tr><td><code>tax_country_2</code></td><td>Tax Country Reduced</td><td>Dropdown</td><td>Tax_Country</td></tr><tr><td><code>tax_country_3</code></td><td>Tax Country Free</td><td>Dropdown</td><td>Tax_Country</td></tr><tr><td><code>tax_code_without_country</code></td><td>Tax Code</td><td>Dropdown</td><td>Tax_Code_Full</td></tr><tr><td><code>tax_code_without_country_2</code></td><td>Tax Code Reduced</td><td>Dropdown</td><td>Tax_Code_Reduced</td></tr><tr><td><code>tax_code_without_country_3</code></td><td>Tax Code Free</td><td>Dropdown</td><td>Tax_Code_Free</td></tr></tbody></table>

<div><figure><img src="../../../.gitbook/assets/taxcodes-10-20261207-de.png" alt="Dialog Details zum Dokumentenfeld für tax_country, ein Dropdown-Feld mit der Liste Tax_Country"><figcaption></figcaption></figure> <figure><img src="../../../.gitbook/assets/taxcodes-11-20261207-de.png" alt="Dialog Details zum Dokumentenfeld für tax_country_2, ein Dropdown-Feld mit der Liste Tax_Country"><figcaption></figcaption></figure> <figure><img src="../../../.gitbook/assets/taxcodes-12-20261207-de.png" alt="Dialog Details zum Dokumentenfeld für tax_country_3, ein Dropdown-Feld mit der Liste Tax_Country"><figcaption></figcaption></figure></div>

<div><figure><img src="../../../.gitbook/assets/taxcodes-13-20261207-de.png" alt="Dialog Details zum Dokumentenfeld für tax_code_without_country, ein Dropdown mit der Liste Tax_Code_Full"><figcaption></figcaption></figure> <figure><img src="../../../.gitbook/assets/taxcodes-14-20261207-de.png" alt="Dialog Details zum Dokumentenfeld für tax_code_without_country_2, ein Dropdown mit der Liste Tax_Code_Reduced"><figcaption></figcaption></figure> <figure><img src="../../../.gitbook/assets/TaxCodes_15.png" alt=""><figcaption></figcaption></figure></div>

4.  Nach dem Speichern jedes Feldes klicken Sie auf **Einstellungen speichern**, um die Änderungen anzuwenden.

    <figure><img src="../../../.gitbook/assets/TaxCodes_20.png" alt=""><figcaption></figcaption></figure>

### **Schritt 3: Layout bearbeiten**

1.  Gehen Sie zu **Einstellungen** -> **Dokumentenverarbeitung** -> **Dokumenttypen**.

    <figure><img src="../../../.gitbook/assets/site-extra-document-types-de.png" alt="Dokumenttypen: Wählen Sie beim entsprechenden Typ die Felder. Es wurden keine Schalter verändert."><figcaption><p>Dokumenttypen: Wählen Sie beim entsprechenden Typ die Felder. Es wurden keine Schalter verändert.</p></figcaption></figure>
2.  Öffnen Sie das Menü **Layouts** für den Dokumenttyp, den Sie bearbeiten möchten.

    <figure><img src="../../../.gitbook/assets/taxcodes-19-20261207-de.png" alt="Dokumenttypen-Seite mit dem Link Layouts des Typs Rechnung hervorgehoben"><figcaption></figcaption></figure>
3.  Wählen Sie die entsprechende **Dokumentenherkunft** aus, für die Sie die Steuercodes anwenden möchten.

    <figure><img src="../../../.gitbook/assets/TaxCodes_26.png" alt=""><figcaption></figcaption></figure>
4.  Scrollen Sie nach unten zum Abschnitt **Tax Details**.

    <figure><img src="../../../.gitbook/assets/taxcodes-21-20261207-de.png" alt="Layout Builder mit der Gruppe Tax Details und den Feldern für Nettobetrag, Steuerbetrag und Steuersatz"><figcaption></figcaption></figure>
5. Erweitern Sie das Dropdown-Menü **Form-Elemente**.
6.  Verwenden Sie im Abschnitt Tax Details den **Horizontal Separator**. Ziehen Sie ihn zwischen die Unterabschnitte in Tax Details, um diese klar zu trennen und es übersichtlich zu halten.

    <figure><img src="../../../.gitbook/assets/TaxCodes_22.png" alt=""><figcaption></figcaption></figure>
7. Erweitern Sie das Dropdown-Menü **Fields**.
8.  Suchen Sie nach **Tax Country** und ziehen Sie das Feld in den entsprechenden Bereich.

    <figure><img src="../../../.gitbook/assets/TaxCodes_23.png" alt=""><figcaption></figcaption></figure>
9.  Suchen Sie nach **Tax Code** und ziehen Sie das Feld in den entsprechenden Bereich.

    <figure><img src="../../../.gitbook/assets/TaxCodes_24.png" alt=""><figcaption></figcaption></figure>
10. Speichern Sie die Vorlage.

    <figure><img src="../../../.gitbook/assets/TaxCodes_25.png" alt=""><figcaption></figcaption></figure>

### Schritt 4: Überprüfen, ob alles funktioniert hat

Nachdem Sie ein neues Dokument in DocBits mit den ausgewählten korrekten Dokumenteneinstellungen hochgeladen haben, sollten Sie jetzt in der Lage sein, die Steuercodes auszuwählen, die Sie in Schritt 1 zu den Listen von Werten hinzugefügt haben.

<figure><img src="../../../.gitbook/assets/TaxCodes_31.png" alt=""><figcaption></figcaption></figure>

## Mehrere Steuercodes

### **Schritt 1: Liste von Werten einrichten**

1.  Gehen Sie zu **Einstellungen** -> **Dokumentenverarbeitung** -> **Stammdaten** -> **Liste von Werten**.

    <figure><img src="../../../.gitbook/assets/site-extra-list-of-values-de.png" alt="Wertelisten in DocBits; organisationsbezogene Listennamen sind ausgeblendet."><figcaption><p>Wertelisten in DocBits; organisationsbezogene Listennamen sind ausgeblendet.</p></figcaption></figure>
2.  Klicken Sie auf **Neu**.

    <figure><img src="../../../.gitbook/assets/taxcodes-2-20261207-de.png" alt="Werteliste-Seite mit vorhandenen Listen und der Schaltfläche Neu"><figcaption></figcaption></figure>
3.  Erstellen Sie eine Liste mit dem Namen `Tax_Country` und klicken Sie auf **Speichern**.

    <figure><img src="../../../.gitbook/assets/taxcodes-3-20261207-de.png" alt="Dialog Neue Liste erstellen mit dem Namen Tax_Country" width="563"><figcaption></figcaption></figure>
4.  Erstellen Sie die folgenden drei zusätzlichen Listen:

    * `Tax_Code_Full`
    * `Tax_Code_Reduced`
    * `Tax_Code_Free`

    <div><figure><img src="../../../.gitbook/assets/taxcodes-28-20261207-de.png" alt="Dialog Neue Liste erstellen mit dem Namen Tax_Code_Full"><figcaption></figcaption></figure> <figure><img src="../../../.gitbook/assets/taxcodes-29-20261207-de.png" alt="Dialog Neue Liste erstellen mit dem Namen Tax_Code_Reduced"><figcaption></figcaption></figure> <figure><img src="../../../.gitbook/assets/taxcodes-30-20261207-de.png" alt="Dialog Neue Liste erstellen mit dem Namen Tax_Code_Free"><figcaption></figcaption></figure></div>
5.  Klicken Sie auf eine der neu erstellten Listen, um sie zu öffnen. Drücken Sie dann die Schaltfläche **Zeile hinzufügen**, um eine neue Zeile hinzuzufügen.

    <figure><img src="../../../.gitbook/assets/taxcode-4-20261207-de.png" alt="Werteliste-Seite mit der ausgewählten Liste Tax Country und der Schaltfläche Zeile hinzufügen oben rechts"><figcaption></figcaption></figure>
6.  Geben Sie die gewünschten jeweiligen Werte aus **LN** ein und drücken Sie **Speichern**, um die Änderungen zu speichern.

    * Wenn Sie mehrere Werte haben, können Sie erneut auf **Zeile hinzufügen** klicken, um für jeden weiteren Wert eine Zeile hinzuzufügen.

    <div><figure><img src="../../../.gitbook/assets/taxcodes-5-20261207-de.png" alt="Bereich Werte erstellen mit dem Wert DE im Feld Wert"><figcaption></figcaption></figure> <figure><img src="../../../.gitbook/assets/site-extra-list-value-new-de.png" alt="Leerer deutscher Dialog zum Anlegen eines Listenwerts. Der tatsächliche Titel „Werte schaffen“ ist missverständlich; „Englisch“ bezeichnet die ausgewählte Übersetzungssprache. Es wurde nichts gespeichert."><figcaption><p>Leerer deutscher Dialog zum Anlegen eines Listenwerts. Der tatsächliche Titel „Werte schaffen“ ist missverständlich; „Englisch“ bezeichnet die ausgewählte Übersetzungssprache. Es wurde nichts gespeichert.</p></figcaption></figure></div>

    * **HINWEIS:** Sie finden die Steuercodes in LN unter: **Common** → **Taxation** → **Master Data** → **Tax Codes** → **Tax Codes by Country**

    <figure><img src="../../../.gitbook/assets/TaxCodes_LN.png" alt=""><figcaption></figcaption></figure>

### **Schritt 2: Felder in DocBits hinzufügen**

1.  Navigieren Sie zu **Einstellungen** -> **Dokumentenverarbeitung** -> **Dokumenttypen**.

    <figure><img src="../../../.gitbook/assets/site-extra-document-types-de.png" alt="Dokumenttypen: Wählen Sie beim entsprechenden Typ die Felder. Es wurden keine Schalter verändert."><figcaption><p>Dokumenttypen: Wählen Sie beim entsprechenden Typ die Felder. Es wurden keine Schalter verändert.</p></figcaption></figure>
2.  Wählen Sie das Menü **Felder** für den Dokumenttyp, in dem Sie die Felder hinzufügen möchten.

    <figure><img src="../../../.gitbook/assets/taxcodes-7-20261207-de.png" alt="Dokumenttypen-Seite mit dem Link Felder des Typs Rechnung hervorgehoben"><figcaption></figcaption></figure>
3.  Unter **Steuersätze & Beträge** erstellen Sie sechs neue Felder wie folgt:

    <figure><img src="../../../.gitbook/assets/taxcodes-8-20261207-de.png" alt="Felder-Seite des Dokumenttyps Rechnung mit der Schaltfläche Feld erstellen in der Gruppe Steuersätze & Beträge"><figcaption></figcaption></figure>

<table data-header-hidden><thead><tr><th width="306"></th><th width="139"></th><th width="119"></th><th></th></tr></thead><tbody><tr><td><strong>Name</strong></td><td><strong>Titel</strong></td><td><strong>Feldtyp</strong></td><td><strong>Liste von Werten</strong></td></tr><tr><td><code>tax_country</code></td><td>Tax Country</td><td>Dropdown</td><td>Tax_Country</td></tr><tr><td><code>tax_country_2</code></td><td>Tax Country Reduced</td><td>Dropdown</td><td>Tax_Country</td></tr><tr><td><code>tax_country_3</code></td><td>Tax Country Free</td><td>Dropdown</td><td>Tax_Country</td></tr><tr><td><code>tax_code_without_country</code></td><td>Tax Code</td><td>Dropdown</td><td>Tax_Code_Full</td></tr><tr><td><code>tax_code_without_country_2</code></td><td>Tax Code Reduced</td><td>Dropdown</td><td>Tax_Code_Reduced</td></tr><tr><td><code>tax_code_without_country_3</code></td><td>Tax Code Free</td><td>Dropdown</td><td>Tax_Code_Free</td></tr></tbody></table>

<div><figure><img src="../../../.gitbook/assets/taxcodes-10-20261207-de.png" alt="Dialog Details zum Dokumentenfeld für tax_country, ein Dropdown-Feld mit der Liste Tax_Country"><figcaption></figcaption></figure> <figure><img src="../../../.gitbook/assets/taxcodes-11-20261207-de.png" alt="Dialog Details zum Dokumentenfeld für tax_country_2, ein Dropdown-Feld mit der Liste Tax_Country"><figcaption></figcaption></figure> <figure><img src="../../../.gitbook/assets/taxcodes-12-20261207-de.png" alt="Dialog Details zum Dokumentenfeld für tax_country_3, ein Dropdown-Feld mit der Liste Tax_Country"><figcaption></figcaption></figure></div>

<div><figure><img src="../../../.gitbook/assets/taxcodes-13-20261207-de.png" alt="Dialog Details zum Dokumentenfeld für tax_code_without_country, ein Dropdown mit der Liste Tax_Code_Full"><figcaption></figcaption></figure> <figure><img src="../../../.gitbook/assets/taxcodes-14-20261207-de.png" alt="Dialog Details zum Dokumentenfeld für tax_code_without_country_2, ein Dropdown mit der Liste Tax_Code_Reduced"><figcaption></figcaption></figure> <figure><img src="../../../.gitbook/assets/TaxCodes_15.png" alt=""><figcaption></figcaption></figure></div>

4.  Nach dem Speichern jedes Feldes klicken Sie auf **Einstellungen speichern**, um die Änderungen anzuwenden.

    <figure><img src="../../../.gitbook/assets/TaxCodes_20.png" alt=""><figcaption></figcaption></figure>

### **Schritt 3: Layout bearbeiten**

1.  Gehen Sie zu **Einstellungen** -> **Dokumentenverarbeitung** -> **Dokumenttypen**.

    <figure><img src="../../../.gitbook/assets/site-extra-document-types-de.png" alt="Dokumenttypen: Wählen Sie beim entsprechenden Typ die Felder. Es wurden keine Schalter verändert."><figcaption><p>Dokumenttypen: Wählen Sie beim entsprechenden Typ die Felder. Es wurden keine Schalter verändert.</p></figcaption></figure>
2.  Öffnen Sie das Menü **Layouts** für den Dokumenttyp, den Sie bearbeiten möchten.

    <figure><img src="../../../.gitbook/assets/taxcodes-19-20261207-de.png" alt="Dokumenttypen-Seite mit dem Link Layouts des Typs Rechnung hervorgehoben"><figcaption></figcaption></figure>
3.  Wählen Sie die entsprechende **Dokumentenherkunft** aus, für die Sie die Steuercodes anwenden möchten.

    <figure><img src="../../../.gitbook/assets/TaxCodes_26.png" alt=""><figcaption></figcaption></figure>
4.  Scrollen Sie nach unten zum Abschnitt **Tax Details**.

    <figure><img src="../../../.gitbook/assets/taxcodes-21-20261207-de.png" alt="Layout Builder mit der Gruppe Tax Details und den Feldern für Nettobetrag, Steuerbetrag und Steuersatz"><figcaption></figcaption></figure>
5. Erweitern Sie das Dropdown-Menü **Form-Elemente**.
6.  Verwenden Sie im Abschnitt Steuerdetails das **Sub Group** Werkzeug. Ziehen Sie es neben ein vorhandenes Feld.

    <figure><img src="../../../.gitbook/assets/TaxCodesMulti_1.png" alt=""><figcaption></figcaption></figure>
7.  Um Ihrer Sub Group einen Namen zu geben, klicken Sie auf die Sub Group und geben Sie den gewünschten Namen im Feld **Label** ein.

    <div><figure><img src="../../../.gitbook/assets/TaxCodesMulti_2.png" alt=""><figcaption></figcaption></figure> <figure><img src="../../../.gitbook/assets/TaxCodesMulti_3.png" alt=""><figcaption></figcaption></figure></div>
8.  Ziehen Sie die Felder, die zu dieser Gruppe gehören, in das **Sub Group** Feld.

    <figure><img src="../../../.gitbook/assets/TaxCodeMulti_4.png" alt=""><figcaption></figcaption></figure>
9. Erweitern Sie das Dropdown-Menü **Fields**.
10. Suchen Sie nach **Tax** und ziehen Sie die entsprechenden Felder, wie **Tax Country** und **Tax Code**, in die entsprechende Sub Group.

    <figure><img src="../../../.gitbook/assets/TaxCodeMulti_5.png" alt=""><figcaption></figcaption></figure>
11. Wiederholen Sie die Schritte 5 bis 10 zwei Mal, um den folgenden Zustand zu erreichen:

    <figure><img src="../../../.gitbook/assets/TaxCodeMulti_6.png" alt=""><figcaption></figcaption></figure>
12. Speichern Sie die Vorlage.

    <figure><img src="../../../.gitbook/assets/TaxCodeMulti_7.png" alt=""><figcaption></figcaption></figure>

### Schritt 4: Überprüfen, ob alles funktioniert hat und die resultierenden Änderungen

Nachdem Sie ein neues Dokument in DocBits mit den ausgewählten korrekten Dokumenteneinstellungen hochgeladen haben, können Sie die Steuercodes auswählen, die Sie in Schritt 1 hinzugefügt haben, und mehrere Steuercodes hinzufügen, die in Schritt 3 konfiguriert wurden.

* Das Dokument beginnt mit drei verschiedenen Abschnitten: einem für Steuerbeträge voll, einem für Steuerbeträge reduziert und einem für Steuerbeträge frei.
* Durch Klicken auf die Plus-Schaltfläche innerhalb eines Abschnitts wird eine Duplikation erstellt, die mehrere Einreichungen zum ausgewählten Steuersatz ermöglicht.

<figure><img src="../../../.gitbook/assets/TaxCodeMulti_8.png" alt=""><figcaption></figcaption></figure>

* Abschnitte können durch Klicken auf die Entfernen-Schaltfläche gelöscht werden.

<figure><img src="../../../.gitbook/assets/TaxCodeMulti_9.png" alt=""><figcaption></figcaption></figure>

* Gesamtbeträge werden als Summe aller Abschnitte berechnet.
* Die Validierung des Gesamtbetrags wird basierend auf allen Steuerabschnitten geändert.
* Skripte für neue Abschnitte können nur angewendet werden, nachdem Felder zur Ansicht hinzugefügt wurden.

### Hinweis für LN:

In **LN** wird die USt-Position basierend auf der Positionsnummer aus dem Dropdown-Menü Steuercode/Steuerland ausgefüllt. Nur die Positionsnummer wird zum Export gesendet.

<figure><img src="../../../.gitbook/assets/TaxCodesLN_2.png" alt=""><figcaption></figcaption></figure>

<figure><img src="../../../.gitbook/assets/TaxCodesLN_3.png" alt=""><figcaption></figcaption></figure>

#### **Export-Mapping**

Um die Steuerzeile mit der Kostenzeile zu verknüpfen:

1. Fügen Sie `TaxLine` zur Liste **InvoiceCostFields** hinzu.
2. Fügen Sie den folgenden Eintrag hinzu, der dem Beispiel unten folgt:\
   `ICF_TaxLine = TF_position`

<figure><img src="../../../.gitbook/assets/TaxCodeMulti_10.png" alt=""><figcaption></figcaption></figure>

**Passende Anleitungen** · [Infor-LN-Integration](README.md) · [Export nach Infor](../README.md)
