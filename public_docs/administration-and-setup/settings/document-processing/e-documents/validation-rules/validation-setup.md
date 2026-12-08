# Validierungs-Setup und akzeptierte Versionen

Diese Seite erklärt den Setup-Assistenten, die akzeptierten XRechnung-Versionen und die akzeptierten ZUGFeRD-/Factur-X-Profile der Seite [E-Rechnungs-Prüfung](./) (**Einstellungen → Dokumentenverarbeitung → E-Dokumente → E-Rechnungs-Prüfung**, Tab **Regeln und Richtlinie**). Nur Organisationsadministratoren können diese Einstellungen ändern.

Mit diesen Karten legen Sie fest, **welche E-Rechnungen Sie überhaupt akzeptieren** und **wie streng DocBits sie beurteilt**. Wenn Sie das einmal zu Beginn tun, vermeiden Sie beide Extreme: Rechnungen von Lieferanten abzulehnen, die Sie behalten möchten, oder Rechnungen durchzulassen, die Ihr Prozess nicht verarbeiten kann.

## Validierungs-Setup

Die Karte **Validierungs-Setup** zeigt Ihr aktuelles Validierungsprofil und seinen Status (zum Beispiel **Gespeichert** und _B2G — Öffentlicher Sektor_). Klicken Sie auf **Antworten bearbeiten**, um den Setup-Assistenten zu starten. Der Assistent hat zwei Schritte: **Einrichten** und **Prüfen**.

<figure><img src="../../../../../.gitbook/assets/einvoice-wizard-step1-20261207-de.png" alt="Schritt Einrichten des Validierungs-Assistenten mit den fünf Schnellprofilen"><figcaption><p>Schritt 1 des Assistenten: die fünf Schnellprofile.</p></figcaption></figure>

Im Schritt **Einrichten** wählen Sie eines von fünf Schnellprofilen:

| Schnellprofil | Geschäftliche Situation | Was es festlegt |
| --- | --- | --- |
| **B2G — Öffentlicher Sektor** | Sie empfangen XRechnungen als deutsche Behörde. | Strengste Prüfungen, akzeptiert XRechnung-Versionen ab 2.2 und nur das Profil XRECHNUNG, blockiert ungültige Rechnungen und benachrichtigt den Lieferanten. |
| **B2B Inland — Standard B2B Deutschland** (Standard) | Normale Business-to-Business-Rechnungen in Deutschland. | Standard-Schweregrade (KoSIT-Standard), akzeptiert XRechnung 2.x und neuer sowie die EN-16931-konformen Profile, blockiert nicht. |
| **B2B EU grenzüberschreitend** | Rechnungen von Lieferanten aus anderen EU-Ländern. | Strengere Identifikations- und Steuerprüfungen, gelockerte Bankprüfungen (nicht-deutsche IBANs), blockiert nicht. |
| **Migration / Testbetrieb** | Sie starten mit E-Rechnungen und möchten, dass Lieferanten sich anpassen können, ohne dass Rechnungen verloren gehen. | Jeder Verstoß ist nur eine Warnung, nichts wird blockiert. |
| **Eigene Konfiguration — Detailfragen beantworten** | Keines der obigen passt. | Beginnt bei der Basis B2B Inland und führt Sie durch Detailfragen (Dokumentformat, Bankverbindung, Steuern, Identifikation, Verhalten). |

Im Schritt **Prüfen** sehen Sie, was der Validator nach dem Speichern durchsetzt: die Regelkategorien, die akzeptierten Versionen und Profile sowie das Blockier- und Benachrichtigungsverhalten. Wählen Sie **Speichern & anwenden**, um es zu aktivieren.

{% hint style="warning" %}
Der Assistent legt mehr fest als Schweregrade. Er **ersetzt auch die akzeptierten Versionen und Profile, die Blockier-Einstellung und die Einstellung zur Lieferantenbenachrichtigung**, und er **ersetzt jede manuelle Schweregrad-Änderung**, die Sie in der [Regeltabelle](validation-rule-severities.md) vorgenommen haben. DocBits zeigt vor dem Speichern eine Warnung. Notieren Sie sich vorher Ihre manuellen Änderungen, wenn Sie sie wiederherstellen möchten. Bereits gespeicherte [Prüfberichte](validation-report.md) ändern sich nicht.
{% endhint %}

Wenn Sie unsicher sind, beginnen Sie mit **B2B Inland** (es blockiert nichts) und schalten **Blockierend** später je Dokumenttyp ein, siehe [Prüfung je Dokumenttyp](validation-per-document-type.md).

## Akzeptierte XRechnung-Versionen

Die Karte **Akzeptierte XRechnung-Versionen** listet die XRechnung-Versionen auf. Jede Version trägt ein Badge **aktuell**, **veraltet** oder **EOL** (Ende der Lebensdauer), ihr Veröffentlichungsdatum und eine Anmerkung. Markieren Sie die Versionen, die Sie akzeptieren, und wählen Sie **Speichern**.

* **Zweck:** Versionen fernhalten, die Ihr Prozess oder Ihr ERP nicht verarbeiten kann oder die veraltet sind.
* **Wirkung:** Eine Rechnung, deren Version nicht markiert ist, wird vor jeder weiteren Prüfung mit dem Befund-Code `VAL-VERSION-NOT-ALLOWED` abgelehnt. Diese Prüfung gilt für den Dokumenttyp Rechnung.
* **Abgleich:** Versionen werden nach Haupt- und Nebenversion verglichen (zum Beispiel 3.0). Eine XRechnung-Rechnung gibt die Patch-Nummer nicht an; das Markieren von `3.0.2` akzeptiert daher auch Rechnungen der Familie 3.0.
* **Alle akzeptieren:** akzeptiert jede Version, auch später hinzukommende. Es wird sofort gespeichert, ohne **Speichern**. Das ist der Standard, wenn Sie nie eine Richtlinie konfiguriert haben.
* **Mindestens ein Eintrag:** Eine leere Auswahl lässt sich nicht speichern. Wenn Sie alles akzeptieren möchten, nutzen Sie **Alle akzeptieren**.
* **Vorschau-Versionen** wie 4.0 Preview werden aufgelistet, sind aber nicht markiert. Markieren Sie sie nur für Tests mit Lieferanten, die bereits die neue Version senden.
* **Risiko:** Entfernen Sie eine Version, die ein Lieferant noch sendet, werden dessen Rechnungen abgelehnt. Prüfen Sie Ihren Lieferantenstamm, bevor Sie die Markierung einer **aktuellen** Version aufheben.

## Akzeptierte ZUGFeRD / Factur-X Profile

Die Karte **Akzeptierte ZUGFeRD / Factur-X Profile** funktioniert wie die Versionskarte. Die Profile beschreiben, wie viele Daten eine Rechnung enthält, von minimal bis erweitert:

| Profil | Bedeutung |
| --- | --- |
| **MINIMUM** | Nur die grundlegenden Kopfdaten. Badge **nicht EN 16931**. |
| **BASIC WL** | Kopfdaten ohne Rechnungszeilen. Badge **nicht EN 16931**. |
| **BASIC** | Kopfdaten und Rechnungszeilen. |
| **EN 16931 / COMFORT** | Vollständiger europäischer Standard. |
| **EXTENDED** | Standard plus Erweiterungen. |
| **XRECHNUNG (CIUS)** | Die deutsche Variante für den öffentlichen Sektor. |

Ein Dokument, das ein Profil außerhalb Ihrer Auswahl angibt, wird mit `VAL-PROFILE-NOT-ALLOWED` abgelehnt. Reine XRechnung-UBL-Dateien sind nicht betroffen. Wählen Sie **Alle akzeptieren** oder markieren Sie die Profile und wählen Sie **Speichern**. Akzeptieren Sie die Profile, die Ihre Lieferanten tatsächlich senden und die Ihr Prozess verarbeiten kann. Die mit **nicht EN 16931** gekennzeichneten Profile enthalten nicht alle Daten des europäischen Standards; Dokumente in diesen Profilen müssen daher eventuell manuell ergänzt werden.

<figure><img src="../../../../../.gitbook/assets/einvoice-setup-versions-20261207-de.png" alt="Die Karte Validierungs-Setup und die Karte Akzeptierte XRechnung-Versionen mit den Versions-Kontrollkästchen"><figcaption><p>Akzeptierte XRechnung-Versionen.</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/einvoice-profiles-20261207-de.png" alt="Die Karte Akzeptierte ZUGFeRD / Factur-X Profile mit den Profil-Kontrollkästchen"><figcaption><p>Akzeptierte ZUGFeRD- und Factur-X-Profile.</p></figcaption></figure>

## Schweregrade

Jede Validierungsregel hat einen **Schweregrad**, der bestimmt, was beim Auslösen geschieht. Dieselben Namen zeigt die Karte **Was bedeuten diese Schweregrade?** auf der Seite:

| Schweregrad | Auswirkung |
| --- | --- |
| **Kritischer Fehler** | Beendet die Validierung sofort. Keine weitere Prüfung läuft. Ob das Dokument blockiert wird, hängt zusätzlich von der Einstellung **Blockierend** des Dokumenttyps ab. |
| **Fehler** | Das Dokument wird abgelehnt. Andere Befunde desselben Dokuments werden weiterhin angezeigt, und der Lieferant wird benachrichtigt, wenn das eingeschaltet ist. Ist **Blockierend** für den Dokumenttyp aus, wird das Dokument nicht gestoppt. |
| **Warnung** | Erscheint im Prüfbericht, das Dokument durchläuft die Pipeline jedoch normal. |
| **Hinweis** | Nur zur Information erfasst. Es lehnt das Dokument weder ab noch blockiert es. |

Weiter: [Regel-Schweregrade](validation-rule-severities.md) und [Prüfung je Dokumenttyp](validation-per-document-type.md).
