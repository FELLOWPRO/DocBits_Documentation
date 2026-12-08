# E-Rechnungs-Prüfung

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/einvoice-validation/v1/de.mp4" %}

Die Seite **E-Rechnungs-Prüfung** steuert, wie DocBits eingehende E-Rechnungen validiert, damit Rechnungen, die gegen den Standard verstoßen, Ihren Buchungsprozess nicht unbemerkt erreichen. Sie beruht auf dem offiziellen Regelsatz **KoSIT XRechnung + ZUGFeRD** sowie auf zusätzlichen DocBits-Prüfungen und erlaubt es, den Schweregrad jeder Regel für Ihre Organisation anzupassen. Öffnen Sie sie unter **Einstellungen → Dokumentenverarbeitung → E-Dokumente → E-Rechnungs-Prüfung** (früher _Validation Rules_). Die Seitenleistengruppe **E-Dokumente** enthält außerdem **Aktionen** und **Steuercode-Mapping**.

Die Seite hat zwei Tabs: **Regeln und Richtlinie** (alle Einstellungen) und **Änderungsprotokoll** (wer was geändert hat). Nur Organisationsadministratoren ändern diese Einstellungen.

> Diese Seite gilt für **E-Rechnungen** (XRechnung, ZUGFeRD, Factur-X). Sie ist nicht dasselbe wie **Data Validation Rules**, die extrahierte Dokumentfelder prüfen.

## Was auf dieser Seite steht

<figure><img src="../../../../../.gitbook/assets/einvoice-settings-table-20261207-de.png" alt="Seite E-Rechnungs-Prüfung, Tab Regeln und Richtlinie, mit der Tabelle Prüfung je Dokumenttyp und den Schaltern Aktiviert und Blockierend"><figcaption><p>Prüfung und Blockierung je Dokumenttyp.</p></figcaption></figure>

Der Tab **Regeln und Richtlinie** enthält von oben nach unten: die Tabelle **Prüfung je Dokumenttyp**, die Karte **Validierungs-Setup**, die Karten **Akzeptierte XRechnung-Versionen** und **Akzeptierte ZUGFeRD / Factur-X Profile**, die Erklärung **Was bedeuten diese Schweregrade?** und die Regeltabelle mit allen Regeln.

| Thema | Was es bewirkt | Für wen |
| --- | --- | --- |
| [Validierungs-Setup und akzeptierte Versionen](validation-setup.md) | Der Einrichtungsassistent, die akzeptierten XRechnung-Versionen, die akzeptierten Profile und was die einzelnen Schweregrade bedeuten. | Organisationsadministratoren |
| [Regel-Schweregrade](validation-rule-severities.md) | Die Regeltabelle: den Schweregrad jeder Regel für Ihre Organisation ändern. | Organisationsadministratoren |
| [Prüfung je Dokumenttyp](validation-per-document-type.md) | Prüfung einschalten (**Aktiviert**) und entscheiden, ob eine fehlgeschlagene Prüfung das Dokument stoppt (**Blockierend**). Jede Änderung braucht eine Bestätigung. | Organisationsadministratoren |
| [Änderungsprotokoll](validation-change-log.md) | Jede Änderung der Einstellungen: wann, wer, welche Regel, von → nach. | Organisationsadministratoren |
| [Die Fehleransicht einer abgelehnten E-Rechnung](validation-error-screen.md) | Was Sie sehen, wenn Sie ein fehlerhaftes XML hochladen: die Erklärung, die fehlerhafte Zeile und der nächste Schritt. | Alle, die Rechnungen bearbeiten |
| [Prüfbericht](validation-report.md) | Was ein Benutzer sieht, wenn eine Rechnung fehlschlägt: die Befunde in verständlicher Sprache. Er öffnet sich aus dem Dokument, nicht von dieser Seite aus. | Alle, die Rechnungen bearbeiten |
| [Nächster Schritt und Dokument ablehnen](validation-next-step-and-reject.md) | Was nach dem Lesen des Berichts zu tun ist, Downloads des Berichts und **Dokument ablehnen**. | Alle, die Rechnungen bearbeiten |
