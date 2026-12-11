# E-Dokumente

Unter **Einstellungen → Dokumentenverarbeitung → E-Dokumente** legen Sie fest, wie DocBits eingehende XRechnungen, ZUGFeRD- und Factur-X-Rechnungen prüft.

* [**E-Rechnungs-Prüfung**](validation-rules/) – legen Sie fest, welche E-Rechnungs-Versionen und -Profile Sie akzeptieren, und bestimmen Sie den Schweregrad jeder Validierungsregel für Ihre Organisation.
* [**Prüfbericht**](validation-rules/validation-report.md) – was ein Benutzer sieht, wenn eine Rechnung die Prüfung nicht besteht: die Befunde in verständlicher Sprache, der nächste Schritt und die Möglichkeit, das Dokument abzulehnen.
* [**Prüfung je Dokumenttyp**](validation-rules/validation-per-document-type.md) – für Administratoren: Prüfung je Dokumenttyp aktivieren und festlegen, ob sie blockiert, mit Änderungsprotokoll.
* [**Benachrichtigungsrouting**](notification-routing.md) – in der Seitenleiste als **Aktionen** angezeigt; legen Sie fest, welche Befunde an welche Stelle (einen automatisierten Agenten) zur Nachbearbeitung weitergegeben werden.
* [**Steuercode-Mapping**](tax-code-mapping.md) – ordnen Sie E-Rechnungs-Umsatzsteuerkategorien vor dem Export den Steuercodes Ihres ERP zu.

## E-Rechnungs-Validierung aktivieren oder deaktivieren

Gehen Sie zu **Einstellungen → Dokumentenverarbeitung → Dokumenttypen**, wählen Sie auf der Karte **Rechnung** das Zahnradsymbol (**More Settings**) und öffnen Sie die Karte **E-Rechnung Validierung**.

<figure><img src="../../../../.gitbook/assets/einvoice-enable-toggle-de.png" alt="Die Schalter für die E-Rechnungs-Validierung am Dokumenttyp Rechnung"><figcaption><p>E-Rechnungs-Validierung je Dokumenttyp ein- oder ausschalten, mit optionaler Lieferantenbenachrichtigung</p></figcaption></figure>

* **Eingehende E-Rechnungen validieren** schaltet die Prüfung für diesen Dokumenttyp ein. Ob ein Fehler die Verarbeitung stoppt, stellen Sie separat unter [Prüfung je Dokumenttyp](validation-rules/validation-per-document-type.md) ein.
* **Lieferant bei Ablehnung benachrichtigen** erscheint, sobald Sie die Prüfung einschalten. Über das [Benachrichtigungsrouting](notification-routing.md) wählen Sie den Agenten für den jeweiligen Befund.

Ein PDF ohne eingebettete Rechnungs-XML durchläuft die normale PDF-Verarbeitung. Die [E-Rechnungs-Prüfung mit KoSIT-Regeln](validation-rules/) beschreibt, was DocBits bei strukturierten Rechnungen prüft.

Sie können auch direkt hierher springen – mit der **globalen Schnellsuche**: Drücken Sie <kbd>Cmd</kbd> + <kbd>K</kbd> (<kbd>Strg</kbd> + <kbd>K</kbd> unter Windows und Linux) an beliebiger Stelle in DocBits und tippen Sie _e-invoice_.

<figure><img src="../../../../.gitbook/assets/einvoice-quicksearch-de.png" alt="Globale Schnellsuche springt zur E-Rechnungs-Validierung"><figcaption><p>Tippen Sie „e-invoice“ in die Schnellsuche, um direkt zum Schalter zu springen.</p></figcaption></figure>

Zur Steuercode-Umsetzung für das ERP siehe [E-Rechnungs-Steuerkategorien ERP-Steuercodes zuordnen](tax-code-mapping.md).
