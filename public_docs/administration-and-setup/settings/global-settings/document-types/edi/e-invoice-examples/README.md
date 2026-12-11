# E-Rechnungs-Beispiele

Wie DocBits die Rechnung prüft und wann ein Fehler die Verarbeitung stoppt, lesen Sie unter [E-Rechnungs-Prüfung mit KoSIT-Regeln](../../../../document-processing/e-documents/validation-rules/README.md).

Diese Seite zeigt, wie eine E-Rechnung aussieht, nachdem DocBits sie verarbeitet und in die Zielsysteme exportiert hat: das Dokumentenmanagementsystem (IDM), Infor ERP / SAP und Infor M3. Zu jedem Format unten gibt es eine Beispieleingabedatei zum Herunterladen und Screenshots des Ergebnisses. Die Screenshots sind historische Beispiele aus den externen Systemen; Oberflächensprache und Layout können von Ihrer Installation abweichen, und Ihre eigenen Felder hängen von Ihrer Exportkonfiguration ab. Die Feldzuordnung der XRechnung-CII-Formate finden Sie in der [XRechnung-Übersicht](../xrechnung/README.md).

{% embed url="https://youtu.be/li8KjWO18eU" %}
DocBits-Anleitung für E-Rechnungen: XRechnung und ZUGFeRD/Factur-X verarbeiten, Daten validieren und Workflows automatisieren
{% endembed %}

| Format | Syntax | Beispieldatei | Export-Screenshots |
| :--- | :--- | :--- | :--- |
| XRechnung 1.2 | UBL | `Xrechung_1-2_example.xml` | [XRechnung 1.2](xrechnung-1.2.md) |
| XRechnung 2.0 | UBL | `INVOICE_ubl2-0.xml` | [XRechnung 2.0](xrechnung-2.0.md) |
| XRechnung 2.1 | UBL | nicht verfügbar | weiter unten auf dieser Seite |
| XRechnung 2.2 | UBL | `INVOICE_ubl2-2.xml` | weiter unten auf dieser Seite |
| XRechnung 2.3 | UBL | `INVOICE_ubl2-3.xml` | weiter unten auf dieser Seite |
| XRechnung 3.0 | UBL | `INVOICE_ubl3-0.xml` | weiter unten auf dieser Seite |
| XRechnung Cross Industry Invoice | CII | `INVOICE_uncefact.xml` | weiter unten auf dieser Seite |
| FacturX | CII (PDF mit eingebettetem XML) | `extended.xml`, `Basic.xml` | weiter unten auf dieser Seite |


## XRechnung 1.2 und 2.0

Beispieldatei **XRechnung UBL 1.2**:

{% file src="../../../../../../.gitbook/assets/Xrechung_1-2_example.xml" %}

[Wie die Datei exportiert wird (1.2)](xrechnung-1.2.md)

Beispieldatei **XRechnung UBL 2.0**:

{% file src="../../../../../../.gitbook/assets/INVOICE_ubl2-0.xml" %}

[Wie die Datei exportiert wird (2.0)](xrechnung-2.0.md)

## XRechnung 2.1

Für diese Version ist keine Beispieldatei verfügbar.

**Exporte in das Dokumentenmanagementsystem (IDM):**

<figure><img src="../../../../../../.gitbook/assets/image (174).png" alt="Infor-IDM-Dokumentansicht mit dem Tab „Attribute“, der Rechnungsfelder und Lieferantendaten zeigt, sowie der PDF-Vorschau einer Musterrechnung"><figcaption><p>Infor-IDM-Dokumentansicht mit dem Tab „Attribute“, der Rechnungsfelder und Lieferantendaten zeigt, sowie der PDF-Vorschau einer Musterrechnung</p></figcaption></figure>

**Export nach Infor ERP / SAP:**

<figure><img src="../../../../../../.gitbook/assets/image2-1.png" alt="Infor-Formular „Empfangene Einkaufsrechnung“ für eine Musterrechnung mit Allgemeinen Daten, Datumsangaben, Beträgen und einem Tab mit Steuerzeilen"><figcaption><p>Infor-Formular „Empfangene Einkaufsrechnung“ für eine Musterrechnung mit Allgemeinen Daten, Datumsangaben, Beträgen und einem Tab mit Steuerzeilen</p></figcaption></figure>

**Export nach Infor M3:**

<figure><img src="../../../../../../.gitbook/assets/image (172).png" alt="APS450-Lieferantenrechnungsliste mit der exportierten Musterrechnung über 1514,87 EUR"><figcaption><p>APS450-Lieferantenrechnungsliste mit der exportierten Musterrechnung über 1514,87 EUR</p></figcaption></figure>

## XRechnung 2.2

Beispieldatei:

{% file src="../../../../../../.gitbook/assets/INVOICE_ubl2-2.xml" %}

**Exporte in das Dokumentenmanagementsystem (IDM):**

<figure><img src="../../../../../../.gitbook/assets/image (161).png" alt="Infor-IDM-Dokumentansicht der exportierten Rechnung mit PDF-Vorschau und dem Tab „Attribute“ mit Rechnungsnummer, Datumsangaben und Summen"><figcaption><p>Infor-IDM-Dokumentansicht der exportierten Rechnung mit PDF-Vorschau und dem Tab „Attribute“ mit Rechnungsnummer, Datumsangaben und Summen</p></figcaption></figure>

**Export nach Infor ERP / SAP:**

<figure><img src="../../../../../../.gitbook/assets/image2-2.png" alt="Infor ERP / SAP: empfangene Einkaufsrechnung mit Rechnungsdaten, Beträgen und dem Tab „Steuerzeilen nach externer Rechnung“"><figcaption><p>Infor ERP / SAP: empfangene Einkaufsrechnung mit Rechnungsdaten, Beträgen und dem Tab „Steuerzeilen nach externer Rechnung“</p></figcaption></figure>

**Export nach Infor M3:**

<figure><img src="../../../../../../.gitbook/assets/image (178).png" alt="Infor-M3-Lieferantenrechnungsliste: Zeile eines Musterlieferanten über 357,00 EUR"><figcaption><p>Infor-M3-Lieferantenrechnungsliste: Zeile eines Musterlieferanten über 357,00 EUR</p></figcaption></figure>

## XRechnung 2.3

Beispieldatei:

{% file src="../../../../../../.gitbook/assets/INVOICE_ubl2-3.xml" %}

**Exporte in das Dokumentenmanagementsystem (IDM):**

<figure><img src="../../../../../../.gitbook/assets/image (176).png" alt="IDM-Dokument mit dem Tab „Attribute“, der Rechnungsnummer, Datumsangaben, Bestellung, Netto-, Steuer- und Gesamtbeträge sowie den Musterlieferanten neben der Rechnungsvorschau zeigt"><figcaption><p>IDM-Dokument mit dem Tab „Attribute“, der Rechnungsnummer, Datumsangaben, Bestellung, Netto-, Steuer- und Gesamtbeträge sowie den Musterlieferanten neben der Rechnungsvorschau zeigt</p></figcaption></figure>

**Export nach Infor ERP / SAP:**

<figure><img src="../../../../../../.gitbook/assets/image2-3.png" alt="Infor ERP / SAP: empfangene Einkaufsrechnung mit Rechnungsdaten, Datumsangaben, Beträgen von 8.980,00 EUR und einer Steuerzeile für den Steuercode 004"><figcaption><p>Infor ERP / SAP: empfangene Einkaufsrechnung mit Rechnungsdaten, Datumsangaben, Beträgen von 8.980,00 EUR und einer Steuerzeile für den Steuercode 004</p></figcaption></figure>

**Export nach Infor M3:**

<figure><img src="../../../../../../.gitbook/assets/image (179).png" alt="Infor-M3-Lieferantenrechnungsliste: Zeile einer Musterrechnung eines Musterlieferanten über 10686,20 EUR, Typ 20-Lieferantenrechnung"><figcaption><p>Infor-M3-Lieferantenrechnungsliste: Zeile einer Musterrechnung eines Musterlieferanten über 10686,20 EUR, Typ 20-Lieferantenrechnung</p></figcaption></figure>

## XRechnung 3.0

Beispieldatei:

{% file src="../../../../../../.gitbook/assets/INVOICE_ubl3-0.xml" %}

**Exporte in das Dokumentenmanagementsystem (IDM):**

<figure><img src="../../../../../../.gitbook/assets/image (175).png" alt="IDM-Dokumentansicht mit der gerenderten Rechnungs-PDF und dem Tab „Attribute“ mit Rechnungsnummer, Datumsangaben, Beträgen und Währung"><figcaption><p>IDM-Dokumentansicht mit der gerenderten Rechnungs-PDF und dem Tab „Attribute“ mit Rechnungsnummer, Datumsangaben, Beträgen und Währung</p></figcaption></figure>

**Export nach Infor ERP / SAP:**

<figure><img src="../../../../../../.gitbook/assets/image (186).png" alt="Infor ERP / SAP: empfangene Einkaufsrechnung mit Rechnungsdaten, Beträgen und einer Steuerzeile für Deutschland"><figcaption><p>Infor ERP / SAP: empfangene Einkaufsrechnung mit Rechnungsdaten, Beträgen und einer Steuerzeile für Deutschland</p></figcaption></figure>

**Export nach Infor M3:**

<figure><img src="../../../../../../.gitbook/assets/image (162).png" alt="Infor-M3-Lieferantenrechnungsliste: Zeile mit Lieferantenrechnungsnummer, Zahlungsempfänger, Lieferantenname, Betrag in EUR und Datumsangaben"><figcaption><p>Infor-M3-Lieferantenrechnungsliste: Zeile mit Lieferantenrechnungsnummer, Zahlungsempfänger, Lieferantenname, Betrag in EUR und Datumsangaben</p></figcaption></figure>

## XRechnung Cross Industry Invoice

Beispieldatei:

{% file src="../../../../../../.gitbook/assets/INVOICE_uncefact.xml" %}

**Exporte in das Dokumentenmanagementsystem (IDM):**

<figure><img src="../../../../../../.gitbook/assets/image (155).png" alt="Infor-Dokumentattribute einer Musterrechnung mit den von DocBits extrahierten Werten"><figcaption><p>Infor-Dokumentattribute einer Musterrechnung mit den von DocBits extrahierten Werten</p></figcaption></figure>

**Export nach Infor ERP / SAP:**

<figure><img src="../../../../../../.gitbook/assets/image (156).png" alt="Infor ERP / SAP: empfangene Einkaufsrechnung mit Rechnungsdaten, Beträgen und einer Steuerzeile"><figcaption><p>Infor ERP / SAP: empfangene Einkaufsrechnung mit Rechnungsdaten, Beträgen und einer Steuerzeile</p></figcaption></figure>

**Export nach Infor M3:**

<figure><img src="../../../../../../.gitbook/assets/image (157).png" alt="Infor-Rasterzeile einer Musterrechnung mit Betrag, Lieferantenname und Korrelations-ID"><figcaption><p>Infor-Rasterzeile einer Musterrechnung mit Betrag, Lieferantenname und Korrelations-ID</p></figcaption></figure>

## FacturX

Beispieldateien: Profile Extended und Basic.

{% file src="../../../../../../.gitbook/assets/extended.xml" %}

{% file src="../../../../../../.gitbook/assets/Basic.xml" %}

### Extended

**Exporte in das Dokumentenmanagementsystem (IDM):**

<figure><img src="../../../../../../.gitbook/assets/facturx_extended_idm_export.png" alt="FacturX Extended: IDM-Export"><figcaption><p>FacturX Extended: IDM-Export</p></figcaption></figure>

**Export nach Infor ERP / SAP:**

<figure><img src="../../../../../../.gitbook/assets/facturx_extended_infor_ln_export.png" alt="FacturX Extended: Infor-ERP-/SAP-Export"><figcaption><p>FacturX Extended: Infor-ERP-/SAP-Export</p></figcaption></figure>

**Export nach Infor M3:**

<figure><img src="../../../../../../.gitbook/assets/facturx_extended_infor_m3_export.png" alt="FacturX Extended: Infor-M3-Export"><figcaption><p>FacturX Extended: Infor-M3-Export</p></figcaption></figure>

### Basic

**Exporte in das Dokumentenmanagementsystem (IDM):**

<figure><img src="../../../../../../.gitbook/assets/facturx_basic_idm_export.png" alt="FacturX Basic: IDM-Export"><figcaption><p>FacturX Basic: IDM-Export</p></figcaption></figure>

**Export nach Infor ERP / SAP:**

<figure><img src="../../../../../../.gitbook/assets/facturx_basic_infor_ln_export.png" alt="FacturX Basic: Infor-ERP-/SAP-Export"><figcaption><p>FacturX Basic: Infor-ERP-/SAP-Export</p></figcaption></figure>

**Export nach Infor M3:**

<figure><img src="../../../../../../.gitbook/assets/facturx_basic_infor_m3_export.png" alt="FacturX Basic: Infor-M3-Export"><figcaption><p>FacturX Basic: Infor-M3-Export</p></figcaption></figure>
