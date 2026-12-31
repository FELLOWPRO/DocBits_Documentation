# Exportieren von Steuercodes nach LN

## **Übersicht:**

\
Dieser Leitfaden führt Sie durch den Einrichtungsprozess, um sicherzustellen, dass Steuercodes korrekt von DocBits nach LN exportiert werden.

## **Einzelne Steuercodes**

### **Schritt 1: Liste von Werten einrichten**

1.  Gehen Sie zu **Einstellungen → Dokumentenverarbeitung → Wertelisten**.

    <figure><img src="../../../.gitbook/assets/site-extra-list-of-values-de.png" alt="Wertelisten in DocBits; organisationsbezogene Listennamen sind ausgeblendet."><figcaption><p>Wertelisten in DocBits; organisationsbezogene Listennamen sind ausgeblendet.</p></figcaption></figure>
2.  Klicken Sie auf **Neu**.

    <figure><img src="../../../.gitbook/assets/taxcodes-2-20261207-de.png" alt="Wertelisten mit Suchfeld und Schaltfläche Neu"><figcaption><p>Wählen Sie „Neu“, um eine weitere Werteliste anzulegen.</p></figcaption></figure>
3.  Erstellen Sie eine Liste mit dem Namen `Tax_Country` und klicken Sie auf **Speichern**.

    <figure><img src="../../../.gitbook/assets/taxcodes-3-20261207-de.png" alt="Dialog Neue Liste erstellen mit dem Namen Tax_Country" width="375"><figcaption><p>Legen Sie die Länderliste unter dem Namen Tax_Country an und wählen Sie „Speichern“.</p></figcaption></figure>
4.  Erstellen Sie die folgenden drei zusätzlichen Listen:

    * `Tax_Code_Full`
    * `Tax_Code_Reduced`
    * `Tax_Code_Free`

    <div align="left"><figure><img src="../../../.gitbook/assets/taxcodes-28-20261207-de.png" alt="Neue Werteliste mit dem Namen Tax_Code_Full"><figcaption><p>Speichern Sie die Liste für den regulären Steuersatz als Tax_Code_Full.</p></figcaption></figure> <figure><img src="../../../.gitbook/assets/taxcodes-29-20261207-de.png" alt="Neue Werteliste mit dem Namen Tax_Code_Reduced"><figcaption><p>Speichern Sie die Liste für den ermäßigten Steuersatz als Tax_Code_Reduced.</p></figcaption></figure> <figure><img src="../../../.gitbook/assets/taxcodes-30-20261207-de.png" alt="Neue Werteliste mit dem Namen Tax_Code_Free"><figcaption><p>Speichern Sie die Liste für steuerfreie Beträge als Tax_Code_Free.</p></figcaption></figure></div>
5.  Klicken Sie auf eine der neu erstellten Listen, um sie zu öffnen. Drücken Sie dann auf **Add Row**, um eine neue Zeile hinzuzufügen.

    <figure><img src="../../../.gitbook/assets/taxcode-4-20261207.png" alt="List of Values page with the Tax Country list selected and the Add Row button at the top right"><figcaption></figcaption></figure>
6.  Übernehmen Sie die Werte aus **LN** und wählen Sie **Speichern**.

    * Wenn Sie mehrere Werte haben, klicken Sie für jeden weiteren Wert erneut auf **Add Row**.

    <div align="left"><figure><img src="../../../.gitbook/assets/taxcodes-5-20261207-de.png" alt="Formular Werte erstellen mit dem Ländercode DE im Feld Wert"><figcaption><p>Tragen Sie den Ländercode aus LN ein, hier DE. Speichern Sie jeden weiteren Wert einzeln.</p></figcaption></figure> <figure><img src="../../../.gitbook/assets/site-extra-list-value-new-de.png" alt="Formular für einen neuen Wert: Unterorganisation, Synonyme und Übersetzungen. Es wurde kein Wert eingegeben oder gespeichert; die Sprachauswahl betrifft die Übersetzung des Werts."><figcaption><p>Formular für einen neuen Wert: Unterorganisation, Synonyme und Übersetzungen. Es wurde kein Wert eingegeben oder gespeichert; die Sprachauswahl betrifft die Übersetzung des Werts.</p></figcaption></figure></div>

    * **NOTE:** Sie finden die Steuercodes in LN unter: **Common** → **Taxation** → **Master Data** → **Tax Codes** → **Tax Codes by Country**

    <figure><img src="../../../.gitbook/assets/TaxCodes_LN.png" alt="LN Tax Codes by Country screen for country AT listing tax codes such as 000, 001 and 002"><figcaption></figcaption></figure>

### **Schritt 2: Felder in DocBits hinzufügen**

1.  Navigieren Sie zu **Einstellungen → Dokumentenverarbeitung → Dokumenttypen**.

    <figure><img src="../../../.gitbook/assets/site-extra-document-types-de.png" alt="Dokumenttypen: Wählen Sie beim passenden Typ die Felder aus. Es wurden keine Schalter verändert."><figcaption><p>Dokumenttypen: Wählen Sie beim passenden Typ die Felder aus. Es wurden keine Schalter verändert.</p></figcaption></figure>
2.  Öffnen Sie beim gewünschten Dokumenttyp die Registerkarte **Felder**.

    <figure><img src="../../../.gitbook/assets/taxcodes-7-20261207-de.png" alt="Dokumenttyp Rechnung mit markierter Registerkarte Felder"><figcaption><p>Öffnen Sie „Felder“ für den Dokumenttyp, den Sie konfigurieren möchten.</p></figcaption></figure>
3.  Unter **Tax Rates & Amounts** erstellen Sie sechs neue Felder wie folgt:

    <figure><img src="../../../.gitbook/assets/taxcodes-8-20261207-de.png" alt="Feldliste des Dokumenttyps mit Steuerbeträgen und Steuersätzen"><figcaption><p>Ergänzen Sie die Felder für Steuerland und Steuercode im Bereich für Steuerbeträge und Steuersätze.</p></figcaption></figure>

<table data-header-hidden><thead><tr><th width="306"></th><th width="139"></th><th width="119"></th><th></th></tr></thead><tbody><tr><td><strong>Name</strong></td><td><strong>Title</strong></td><td><strong>Field Type</strong></td><td><strong>List of Values</strong></td></tr><tr><td><code>tax_country</code></td><td>Tax Country</td><td>Dropdown</td><td>Tax_Country</td></tr><tr><td><code>tax_country_2</code></td><td>Tax Country Reduced</td><td>Dropdown</td><td>Tax_Country</td></tr><tr><td><code>tax_country_3</code></td><td>Tax Country Free</td><td>Dropdown</td><td>Tax_Country</td></tr><tr><td><code>tax_code_without_country</code></td><td>Tax Code</td><td>Dropdown</td><td>Tax_Code_Full</td></tr><tr><td><code>tax_code_without_country_2</code></td><td>Tax Code Reduced</td><td>Dropdown</td><td>Tax_Code_Reduced</td></tr><tr><td><code>tax_code_without_country_3</code></td><td>Tax Code Free</td><td>Dropdown</td><td>Tax_Code_Free</td></tr></tbody></table>

<div><figure><img src="../../../.gitbook/assets/taxcodes-10-20261207-de.png" alt="Feld tax_country mit der Werteliste Tax_Country"><figcaption><p>Verknüpfen Sie tax_country mit der Länderliste Tax_Country.</p></figcaption></figure> <figure><img src="../../../.gitbook/assets/taxcodes-11-20261207-de.png" alt="Feld tax_country_2 mit der Werteliste Tax_Country"><figcaption><p>Verwenden Sie für den ermäßigten Steuersatz dieselbe Länderliste Tax_Country.</p></figcaption></figure> <figure><img src="../../../.gitbook/assets/taxcodes-12-20261207-de.png" alt="Feld tax_country_3 mit der Werteliste Tax_Country"><figcaption><p>Auch für steuerfreie Beträge greift das Länderfeld auf Tax_Country zu.</p></figcaption></figure></div>

<div><figure><img src="../../../.gitbook/assets/taxcodes-13-20261207-de.png" alt="Feld tax_code_without_country mit der Werteliste Tax_Code_Full"><figcaption><p>Ordnen Sie dem Steuercode für den regulären Satz die Liste Tax_Code_Full zu.</p></figcaption></figure> <figure><img src="../../../.gitbook/assets/taxcodes-14-20261207-de.png" alt="Feld tax_code_without_country_2 mit der Werteliste Tax_Code_Reduced"><figcaption><p>Ordnen Sie dem Steuercode für den ermäßigten Satz die Liste Tax_Code_Reduced zu.</p></figcaption></figure> <figure><img src="../../../.gitbook/assets/TaxCodes_15 (1).png" alt="Document field details dialog for tax_code_without_country_3, a Dropdown using the Tax_Code_Free list"><figcaption></figcaption></figure></div>

4.  Klicken Sie nach dem Speichern jedes Feldes auf **Save Settings**, um die Änderungen anzuwenden.

    <figure><img src="../../../.gitbook/assets/TaxCodes_20 (2).png" alt="Fields page listing the six new tax country and tax code fields with Save Settings highlighted"><figcaption></figcaption></figure>

### **Schritt 3: Layout bearbeiten**

1.  Navigieren Sie zu **Einstellungen → Dokumentenverarbeitung → Dokumenttypen**.

    <figure><img src="../../../.gitbook/assets/site-extra-document-types-de.png" alt="Dokumenttypen: Wählen Sie beim passenden Typ die Felder aus. Es wurden keine Schalter verändert."><figcaption><p>Dokumenttypen: Wählen Sie beim passenden Typ die Felder aus. Es wurden keine Schalter verändert.</p></figcaption></figure>
2.  Öffnen Sie beim gewünschten Dokumenttyp die Registerkarte **Layouts**.

    <figure><img src="../../../.gitbook/assets/taxcodes-19-20261207-de.png" alt="Dokumenttyp Rechnung mit markierter Registerkarte Layouts"><figcaption><p>Öffnen Sie „Layouts“, um die Steuerfelder im Formular anzuordnen.</p></figcaption></figure>
3.  Wählen Sie die passende **Document Origin** aus, für die Sie die Steuercodes anwenden möchten

    <figure><img src="../../../.gitbook/assets/TaxCodes_26.png" alt="Layout Builder with the document origin dropdown open, listing Default, Deutsch, United States and other origins"><figcaption></figcaption></figure>
4.  Scrollen Sie nach unten zum Abschnitt **Tax Details**.

    <figure><img src="../../../.gitbook/assets/taxcodes-21-20261207-de.png" alt="Gruppe Tax Details mit Feldern für Nettobetrag, Steuerbetrag und Steuersatz"><figcaption><p>Die Gruppe „Tax Details“ enthält getrennte Zeilen für den regulären Satz, den ermäßigten Satz und steuerfreie Beträge.</p></figcaption></figure>
5. Klappen Sie das Dropdown-Menü **Form Elements** aus.
6.  Verwenden Sie im Abschnitt **Tax Details** das **Horizontal Separator Tool**. Ziehen Sie es per Drag & Drop zwischen die Unterabschnitte im Steuerbereich, um diese klar zu trennen und Verwirrung zu reduzieren.

    <figure><img src="../../../.gitbook/assets/TaxCodes_22 (1).png" alt="Layout Builder with the Horizontal Separator form element being dragged between the Tax Details sub-sections"><figcaption></figcaption></figure>
7. Klappen Sie das Dropdown-Menü **Form Fields** aus.
8.  Suchen Sie nach **Tax Country** und ziehen Sie das Feld per Drag & Drop in den entsprechenden Bereich.

    <figure><img src="../../../.gitbook/assets/TaxCodes_23 (2).png" alt="Layout Builder with the Tax Country, Tax Country Reduced and Tax Country Free fields dragged into the Tax Details group"><figcaption></figcaption></figure>
9.  Suchen Sie nach **Tax Code** und ziehen Sie das Feld per Drag & Drop in den zugehörigen Bereich.

    <figure><img src="../../../.gitbook/assets/TaxCodes_24 (1).png" alt="Layout Builder with the Tax Code, Tax Code Reduced and Tax Code Free fields dragged into the Tax Details group"><figcaption></figcaption></figure>
10. Speichern Sie die Vorlage.

    <figure><img src="../../../.gitbook/assets/TaxCodes_25.png" alt="Layout Builder with Tax Country and Tax Code fields placed in each section and the Save button highlighted"><figcaption></figcaption></figure>

### Schritt 4: Überprüfen, ob alles funktioniert hat

Nachdem Sie ein neues Dokument mit den korrekt ausgewählten Dokumenteinstellungen in DocBits hochgeladen haben, sollten Sie nun die Steuercodes auswählen können, die Sie in Schritt 1 zu den Listen hinzugefügt haben.

<figure><img src="../../../.gitbook/assets/TaxCodes_31.png" alt="Field Validation screen with the Tax Code dropdown open, showing the values 510 and 800"><figcaption></figcaption></figure>

## Mehrere Steuercodes

### **Schritt 1: Liste von Werten einrichten**

1.  Gehen Sie zu **Einstellungen → Dokumentenverarbeitung → Wertelisten**.

    <figure><img src="../../../.gitbook/assets/site-extra-list-of-values-de.png" alt="Wertelisten in DocBits; organisationsbezogene Listennamen sind ausgeblendet."><figcaption><p>Wertelisten in DocBits; organisationsbezogene Listennamen sind ausgeblendet.</p></figcaption></figure>
2.  Klicken Sie auf **Neu**.

    <figure><img src="../../../.gitbook/assets/taxcodes-2-20261207-de.png" alt="Wertelisten mit Suchfeld und Schaltfläche Neu"><figcaption><p>Wählen Sie „Neu“, um eine weitere Werteliste anzulegen.</p></figcaption></figure>
3.  Erstellen Sie eine Liste mit dem Namen `Tax_Country` und klicken Sie auf **Speichern**.

    <figure><img src="../../../.gitbook/assets/taxcodes-3-20261207-de.png" alt="Dialog Neue Liste erstellen mit dem Namen Tax_Country" width="375"><figcaption><p>Legen Sie die Länderliste unter dem Namen Tax_Country an und wählen Sie „Speichern“.</p></figcaption></figure>
4.  Erstellen Sie die folgenden drei zusätzlichen Listen:

    * `Tax_Code_Full`
    * `Tax_Code_Reduced`
    * `Tax_Code_Free`

    <div align="left"><figure><img src="../../../.gitbook/assets/taxcodes-28-20261207-de.png" alt="Neue Werteliste mit dem Namen Tax_Code_Full"><figcaption><p>Speichern Sie die Liste für den regulären Steuersatz als Tax_Code_Full.</p></figcaption></figure> <figure><img src="../../../.gitbook/assets/taxcodes-29-20261207-de.png" alt="Neue Werteliste mit dem Namen Tax_Code_Reduced"><figcaption><p>Speichern Sie die Liste für den ermäßigten Steuersatz als Tax_Code_Reduced.</p></figcaption></figure> <figure><img src="../../../.gitbook/assets/taxcodes-30-20261207-de.png" alt="Neue Werteliste mit dem Namen Tax_Code_Free"><figcaption><p>Speichern Sie die Liste für steuerfreie Beträge als Tax_Code_Free.</p></figcaption></figure></div>
5.  Klicken Sie auf eine der neu erstellten Listen, um sie zu öffnen. Drücken Sie dann auf **Add Row**, um eine neue Zeile hinzuzufügen.

    <figure><img src="../../../.gitbook/assets/taxcode-4-20261207.png" alt="List of Values page with the Tax Country list selected and the Add Row button at the top right"><figcaption></figcaption></figure>
6.  Übernehmen Sie die Werte aus **LN** und wählen Sie **Speichern**.

    * Wenn Sie mehrere Werte haben, klicken Sie für jeden weiteren Wert erneut auf **Add Row**.

    <div align="left"><figure><img src="../../../.gitbook/assets/taxcodes-5-20261207-de.png" alt="Formular Werte erstellen mit dem Ländercode DE im Feld Wert"><figcaption><p>Tragen Sie den Ländercode aus LN ein, hier DE. Speichern Sie jeden weiteren Wert einzeln.</p></figcaption></figure> <figure><img src="../../../.gitbook/assets/site-extra-list-value-new-de.png" alt="Formular für einen neuen Wert: Unterorganisation, Synonyme und Übersetzungen. Es wurde kein Wert eingegeben oder gespeichert; die Sprachauswahl betrifft die Übersetzung des Werts."><figcaption><p>Formular für einen neuen Wert: Unterorganisation, Synonyme und Übersetzungen. Es wurde kein Wert eingegeben oder gespeichert; die Sprachauswahl betrifft die Übersetzung des Werts.</p></figcaption></figure></div>

    * **NOTE:** Sie finden die Steuercodes in LN unter: **Common** → **Taxation** → **Master Data** → **Tax Codes** → **Tax Codes by Country**

    <figure><img src="../../../.gitbook/assets/TaxCodes_LN.png" alt="LN Tax Codes by Country screen for country AT listing tax codes such as 000, 001 and 002"><figcaption></figcaption></figure>

### **Schritt 2: Felder in DocBits hinzufügen**

1.  Navigieren Sie zu **Einstellungen → Dokumentenverarbeitung → Dokumenttypen**.

    <figure><img src="../../../.gitbook/assets/site-extra-document-types-de.png" alt="Dokumenttypen: Wählen Sie beim passenden Typ die Felder aus. Es wurden keine Schalter verändert."><figcaption><p>Dokumenttypen: Wählen Sie beim passenden Typ die Felder aus. Es wurden keine Schalter verändert.</p></figcaption></figure>
2.  Öffnen Sie beim gewünschten Dokumenttyp die Registerkarte **Felder**.

    <figure><img src="../../../.gitbook/assets/taxcodes-7-20261207-de.png" alt="Dokumenttyp Rechnung mit markierter Registerkarte Felder"><figcaption><p>Öffnen Sie „Felder“ für den Dokumenttyp, den Sie konfigurieren möchten.</p></figcaption></figure>
3.  Unter **Tax Rates & Amounts** erstellen Sie sechs neue Felder wie folgt:

    <figure><img src="../../../.gitbook/assets/taxcodes-8-20261207-de.png" alt="Feldliste des Dokumenttyps mit Steuerbeträgen und Steuersätzen"><figcaption><p>Ergänzen Sie die Felder für Steuerland und Steuercode im Bereich für Steuerbeträge und Steuersätze.</p></figcaption></figure>

<table data-header-hidden><thead><tr><th width="306"></th><th width="139"></th><th width="119"></th><th></th></tr></thead><tbody><tr><td><strong>Name</strong></td><td><strong>Title</strong></td><td><strong>Field Type</strong></td><td><strong>Value</strong></td></tr><tr><td><code>tax_country</code></td><td>Tax Country</td><td>Dropdown</td><td>Tax_Country</td></tr><tr><td><code>tax_country_2</code></td><td>Tax Country Reduced</td><td>Dropdown</td><td>Tax_Country</td></tr><tr><td><code>tax_country_3</code></td><td>Tax Country Free</td><td>Dropdown</td><td>Tax_Country</td></tr><tr><td><code>tax_code_without_country</code></td><td>Tax Code</td><td>Dropdown</td><td>Tax_Code_Full</td></tr><tr><td><code>tax_code_without_country_2</code></td><td>Tax Code Reduced</td><td>Dropdown</td><td>Tax_Code_Reduced</td></tr><tr><td><code>tax_code_without_country_3</code></td><td>Tax Code Free</td><td>Dropdown</td><td>Tax_Code_Free</td></tr></tbody></table>

<div><figure><img src="../../../.gitbook/assets/taxcodes-10-20261207-de.png" alt="Feld tax_country mit der Werteliste Tax_Country"><figcaption><p>Verknüpfen Sie tax_country mit der Länderliste Tax_Country.</p></figcaption></figure> <figure><img src="../../../.gitbook/assets/taxcodes-11-20261207-de.png" alt="Feld tax_country_2 mit der Werteliste Tax_Country"><figcaption><p>Verwenden Sie für den ermäßigten Steuersatz dieselbe Länderliste Tax_Country.</p></figcaption></figure> <figure><img src="../../../.gitbook/assets/taxcodes-12-20261207-de.png" alt="Feld tax_country_3 mit der Werteliste Tax_Country"><figcaption><p>Auch für steuerfreie Beträge greift das Länderfeld auf Tax_Country zu.</p></figcaption></figure></div>

<div><figure><img src="../../../.gitbook/assets/taxcodes-13-20261207-de.png" alt="Feld tax_code_without_country mit der Werteliste Tax_Code_Full"><figcaption><p>Ordnen Sie dem Steuercode für den regulären Satz die Liste Tax_Code_Full zu.</p></figcaption></figure> <figure><img src="../../../.gitbook/assets/taxcodes-14-20261207-de.png" alt="Feld tax_code_without_country_2 mit der Werteliste Tax_Code_Reduced"><figcaption><p>Ordnen Sie dem Steuercode für den ermäßigten Satz die Liste Tax_Code_Reduced zu.</p></figcaption></figure> <figure><img src="../../../.gitbook/assets/TaxCodes_15 (1).png" alt="Document field details dialog for tax_code_without_country_3, a Dropdown using the Tax_Code_Free list"><figcaption></figcaption></figure></div>

4.  Klicken Sie nach dem Speichern jedes Feldes auf **Save Settings**, um die Änderungen anzuwenden.

    <figure><img src="../../../.gitbook/assets/TaxCodes_20 (2).png" alt="Fields page listing the six new tax country and tax code fields with Save Settings highlighted"><figcaption></figcaption></figure>

### **Schritt 3: Layout bearbeiten**

1.  Navigieren Sie zu **Einstellungen → Dokumentenverarbeitung → Dokumenttypen**.

    <figure><img src="../../../.gitbook/assets/site-extra-document-types-de.png" alt="Dokumenttypen: Wählen Sie beim passenden Typ die Felder aus. Es wurden keine Schalter verändert."><figcaption><p>Dokumenttypen: Wählen Sie beim passenden Typ die Felder aus. Es wurden keine Schalter verändert.</p></figcaption></figure>
2.  Öffnen Sie beim gewünschten Dokumenttyp die Registerkarte **Layouts**.

    <figure><img src="../../../.gitbook/assets/taxcodes-19-20261207-de.png" alt="Dokumenttyp Rechnung mit markierter Registerkarte Layouts"><figcaption><p>Öffnen Sie „Layouts“, um die Steuerfelder im Formular anzuordnen.</p></figcaption></figure>
3.  Wählen Sie die passende **Document Origin** aus, für die Sie die Steuercodes anwenden möchten

    <figure><img src="../../../.gitbook/assets/TaxCodes_26.png" alt="Layout Builder with the document origin dropdown open, listing Default, Deutsch, United States and other origins"><figcaption></figcaption></figure>
4.  Scrollen Sie nach unten zum Abschnitt **Tax Details**.

    <figure><img src="../../../.gitbook/assets/taxcodes-21-20261207-de.png" alt="Gruppe Tax Details mit Feldern für Nettobetrag, Steuerbetrag und Steuersatz"><figcaption><p>Die Gruppe „Tax Details“ enthält getrennte Zeilen für den regulären Satz, den ermäßigten Satz und steuerfreie Beträge.</p></figcaption></figure>
5. Klappen Sie das Dropdown-Menü **Form Elements** aus.
6.  Verwenden Sie im Abschnitt Tax Details das **Sub Group** Tool. Ziehen Sie es per Drag & Drop neben ein vorhandenes Feld

    <figure><img src="../../../.gitbook/assets/TaxCodesMulti_1.png" alt="Layout Builder with the Sub Group form element being dragged into the Tax Details group"><figcaption></figcaption></figure>
7.  Um Ihrer Sub Group einen Namen zu geben, klicken Sie auf die Sub Group und geben Sie den gewünschten Namen im Feld **Label** ein.

    <div><figure><img src="../../../.gitbook/assets/TaxCodesMulti_2.png" alt="Layout Builder showing an empty Sub Group inside the Tax Details group"><figcaption></figcaption></figure> <figure><img src="../../../.gitbook/assets/TaxCodesMulti_3.png" alt="Layout Builder properties panel with the Label field of the sub group highlighted"><figcaption></figcaption></figure></div>
8.  Ziehen Sie die Felder, die zu dieser Gruppe gehören, per Drag & Drop in das Feld **Sub Group**.

    <figure><img src="../../../.gitbook/assets/TaxCodeMulti_4.png" alt="Layout Builder with the tax fields being dragged into the sub group named RATE 1"><figcaption></figcaption></figure>
9. Klappen Sie das Dropdown-Menü **Fields** aus.
10. Suchen Sie nach **Tax** und ziehen Sie die entsprechenden Felder, etwa **Tax Country** und **Tax Code**, per Drag & Drop in die entsprechende Sub Group.

    <figure><img src="../../../.gitbook/assets/TaxCodeMulti_5.png" alt="Layout Builder with the Tax Country and Tax Code fields being dragged into the RATE 1 sub group"><figcaption></figcaption></figure>
11. Wiederholen Sie die Schritte 5 bis 10 2 Mal, um den folgenden Zustand zu erreichen:

    <figure><img src="../../../.gitbook/assets/TaxCodeMulti_6.png" alt="Layout Builder with the RATE 1, REDUCED RATE and FREE RATE sub groups, each with tax country and tax code fields"><figcaption></figcaption></figure>
12. Speichern Sie die Vorlage.

    <figure><img src="../../../.gitbook/assets/TaxCodeMulti_7.png" alt="Layout Builder with the three tax rate sub groups complete and the Save button highlighted"><figcaption></figcaption></figure>

### Schritt 4: Überprüfen, ob alles funktioniert hat und welche Änderungen sich ergeben

Nachdem Sie ein neues Dokument mit den korrekt ausgewählten Dokumenteinstellungen in DocBits hochgeladen haben, können Sie die Steuercodes auswählen, die Sie in Schritt 1 hinzugefügt haben, und mehrere in Schritt 3 konfigurierte Steuercodes hinzufügen.

* Das Dokument beginnt mit drei getrennten Abschnitten: einem für die vollen Steuerbeträge, einem für die reduzierten Steuerbeträge und einem für die steuerfreien Beträge.
* Durch Klicken auf die Plus-Schaltfläche innerhalb eines Abschnitts wird eine Kopie erstellt, die mehrere Einträge zum ausgewählten Steuersatz ermöglicht.

<figure><img src="../../../.gitbook/assets/TaxCodeMulti_8.png" alt="Field Validation screen with the VAT &amp; Amounts rate sections and the plus button to duplicate RATE 1 highlighted"><figcaption></figcaption></figure>

* Abschnitte können durch Klicken auf die Entfernen-Schaltfläche gelöscht werden.

<figure><img src="../../../.gitbook/assets/TaxCodeMulti_9.png" alt="Field Validation screen with a duplicated RATE 2 section and its minus button highlighted for removal"><figcaption></figcaption></figure>

* Die Gesamtbeträge werden als Summe aller Abschnitte berechnet
* Die Validierung des Gesamtbetrags wird auf Basis aller Steuerabschnitte angepasst
* Skripte für neue Abschnitte können erst angewendet werden, nachdem Felder zur Ansicht hinzugefügt wurden.

### Hinweis für LN:

In **LN** wird die USt Position anhand der Positionsnummer aus dem Dropdown-Menü Tax Code/Tax Country ausgefüllt. Nur die Positionsnummer wird an den Export übergeben.

<figure><img src="../../../.gitbook/assets/TaxCodesLN_2.png" alt="LN Cost Lines by External Invoice table showing one cost line with ledger account and amount"><figcaption></figcaption></figure>

<figure><img src="../../../.gitbook/assets/TaxCodesLN_3.png" alt="LN Tax Lines by External Invoice table showing tax line 1 with country DEU, tax code 500 and tax amounts"><figcaption></figcaption></figure>

#### **Exportzuordnung**

Um die Tax Line mit der Cost Line zu verknüpfen:

1. Fügen Sie `TaxLine` zur Liste **InvoiceCostFields** hinzu.
2. Fügen Sie den folgenden Eintrag ein, wie im Beispiel unten gezeigt:\
   `ICF_TaxLine = TF_position`

<figure><img src="../../../.gitbook/assets/TaxCodeMulti_10.png" alt="Export mapping configuration with TaxLine added to InvoiceCostFields and the entry ICF_TaxLine=TF_position highlighted"><figcaption></figcaption></figure>

**Verwandte Leitfäden** · [Infor LN Integration](README.md) · [Export nach INFOR](../README.md)
