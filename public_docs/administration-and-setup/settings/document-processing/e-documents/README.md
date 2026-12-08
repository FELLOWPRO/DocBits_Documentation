# E-Dokumente

DocBits validiert eingehende elektronische Rechnungen (E-Rechnungen) anhand der offiziellen Standards – **XRechnung**, **ZUGFeRD** und **Factur-X** – und leitet gefundene Probleme an die richtige Stelle weiter. Diese Standards beschreiben die strukturierten Daten in einer Rechnungsdatei, damit die Rechnung ohne manuelle Neuerfassung verarbeitet werden kann. Die Einstellungsgruppe **E-Dokumente** (**Einstellungen → Dokumentenverarbeitung → E-Dokumente**) umfasst diese Seiten:

* [**E-Rechnungs-Prüfung**](validation-rules/) – legen Sie fest, welche E-Rechnungs-Versionen und -Profile Sie akzeptieren, und bestimmen Sie den Schweregrad jeder Validierungsregel für Ihre Organisation.
* [**Prüfbericht**](validation-rules/validation-report.md) – was ein Benutzer sieht, wenn eine Rechnung die Prüfung nicht besteht: die Befunde in verständlicher Sprache, der nächste Schritt und die Möglichkeit, das Dokument abzulehnen.
* [**Prüfung je Dokumenttyp**](validation-rules/validation-per-document-type.md) – für Administratoren: Prüfung je Dokumenttyp aktivieren und festlegen, ob sie blockiert, mit Änderungsprotokoll.
* [**Benachrichtigungsrouting**](notification-routing.md) – in der Seitenleiste als **Aktionen** angezeigt; legen Sie fest, welche Befunde an welche Stelle (einen automatisierten Agenten) zur Nachbearbeitung weitergegeben werden.
* [**Steuercode-Mapping**](tax-code-mapping.md) – ordnen Sie E-Rechnungs-Umsatzsteuerkategorien vor dem Export den Steuercodes Ihres ERP zu.

Gemeinsam legen Sie damit fest, **was auf einer eingehenden E-Rechnung als Problem gilt** und **wer sich darum kümmert**.

## E-Rechnungs-Validierung aktivieren oder deaktivieren

Die E-Dokumente-Seiten greifen erst, wenn die **E-Rechnungs-Validierung für den Dokumenttyp eingeschaltet** ist. Der Hauptschalter befindet sich am Dokumenttyp selbst.

Gehen Sie zu **Einstellungen → Dokumentenverarbeitung → Dokumenttypen**, wählen Sie auf der Karte **Rechnung** das Zahnradsymbol (**More Settings**) und öffnen Sie die Karte **E-Rechnung Validierung**.

<figure><img src="../../../../.gitbook/assets/einvoice-enable-toggle-de.png" alt="Die Schalter für die E-Rechnungs-Validierung am Dokumenttyp Rechnung"><figcaption><p>E-Rechnungs-Validierung je Dokumenttyp ein- oder ausschalten, mit optionaler Lieferantenbenachrichtigung</p></figcaption></figure>

* **Eingehende E-Rechnungen validieren** – der Hauptschalter. Ist er **aktiviert**, wird jede hochgeladene Rechnung anhand der offiziellen XRechnung-Regeln (des KoSIT-Regelwerks), der PDF/A-3-Formatanforderungen der eingebetteten Rechnungsdatei und von Prüfungen der IBAN und der USt-IdNr. geprüft, mit den Schweregraden, die Sie auf der Seite [E-Rechnungs-Prüfung](validation-rules/) festgelegt haben. Ungültige Rechnungen werden blockiert. Ist er **deaktiviert**, überspringen Rechnungen die E-Rechnungs-Validierung vollständig, und die Seiten E-Rechnungs-Prüfung und Benachrichtigungsrouting haben keine Wirkung.
* **Lieferant bei Ablehnung benachrichtigen** – erscheint, sobald die Validierung aktiviert ist. Ist er **aktiviert**, löst eine abgelehnte Rechnung eine E-Mail an den Lieferanten aus, die die fehlenden oder fehlerhaften Felder auflistet, damit er die Rechnung neu ausstellen kann. Wer welchen Befund erhält und bearbeitet, wird auf der Seite [Benachrichtigungsrouting](notification-routing.md) konfiguriert.

> Der hier beschriebene Schalter steht für den Dokumenttyp **Rechnung** zur Verfügung. Die Tabelle [Prüfung je Dokumenttyp](validation-rules/validation-per-document-type.md) auf der Seite E-Rechnungs-Prüfung zeigt den Prüfstatus je Dokumenttyp und lässt Administratoren außerdem festlegen, ob eine fehlgeschlagene Prüfung das Dokument blockiert.

Sie können auch direkt hierher springen – mit der **globalen Schnellsuche**: Drücken Sie <kbd>Cmd</kbd> + <kbd>K</kbd> (<kbd>Strg</kbd> + <kbd>K</kbd> unter Windows und Linux) an beliebiger Stelle in DocBits und tippen Sie _e-invoice_.

<figure><img src="../../../../.gitbook/assets/einvoice-quicksearch-de.png" alt="Globale Schnellsuche springt zur E-Rechnungs-Validierung"><figcaption><p>Tippen Sie „e-invoice“ in die Schnellsuche, um direkt zum Schalter zu springen.</p></figcaption></figure>

Zur Steuercode-Umsetzung für das ERP siehe [E-Rechnungs-Steuerkategorien ERP-Steuercodes zuordnen](tax-code-mapping.md).
