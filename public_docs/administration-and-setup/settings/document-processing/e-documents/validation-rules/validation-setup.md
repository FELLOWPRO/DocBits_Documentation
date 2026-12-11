# Validierungs-Setup und akzeptierte Versionen

Diese Seite erklärt den Setup-Assistenten, die akzeptierten XRechnung-Versionen und die akzeptierten ZUGFeRD-/Factur-X-Profile der Seite [E-Rechnungs-Prüfung](./) (**Einstellungen → Dokumentenverarbeitung → E-Dokumente → E-Rechnungs-Prüfung**, Tab **Regeln und Richtlinie**). Nur Organisationsadministratoren können diese Einstellungen ändern.

Wenn die Schnellprofile nicht zu Ihrem Ablauf passen, gehen Sie die [zwölf Fragen zur eigenen Konfiguration](validation-questions.md) durch.

## Validierungs-Setup

Die Karte **Validierungs-Setup** zeigt Ihr aktuelles Validierungsprofil und seinen Status (zum Beispiel **Gespeichert** und _B2G — Öffentlicher Sektor_). Klicken Sie auf **Antworten bearbeiten**, um den Setup-Assistenten zu starten. Der Assistent hat zwei Schritte: **Einrichten** und **Prüfen**.

<figure><img src="../../../../../.gitbook/assets/einvoice-wizard-step1-20261207-de.png" alt="Schritt Einrichten des Validierungs-Assistenten mit den fünf Schnellprofilen"><figcaption><p>Schritt 1 des Assistenten: die fünf Schnellprofile.</p></figcaption></figure>

Im Schritt **Einrichten** wählen Sie eines von fünf Schnellprofilen:

| Schnellprofil | Geschäftliche Situation | Was es festlegt |
| --- | --- | --- |
| **B2G — Öffentlicher Sektor** | Sie empfangen XRechnungen als Behörde. | XRechnung 2.2, 2.3 und 3.0, Profil XRECHNUNG. Blockierung und Lieferantenbenachrichtigung sind eingeschaltet. |
| **B2B Inland** (Standard) | Sie erhalten Rechnungen von Unternehmen in Deutschland. | XRechnung 2.0 bis 2.3 und 3.0, Profile BASIC, EN 16931, EXTENDED und XRECHNUNG. Die Blockierung ist aus. |
| **B2B EU grenzüberschreitend** | Rechnungen von Lieferanten aus anderen EU-Ländern. | Strengere Identifikations- und Steuerprüfungen, gelockerte Bankprüfungen (nicht-deutsche IBANs), blockiert nicht. |
| **Migration / Testbetrieb** | Sie möchten die ersten Rechnungen Ihrer Lieferanten prüfen. | Die Rechnungen laufen weiter. Prüfen Sie die Befunde auch dann, wenn kein Dokument angehalten wurde. |
| **Eigene Konfiguration — Detailfragen beantworten** | Keines der obigen passt. | Beginnt bei der Basis B2B Inland und führt Sie durch Detailfragen (Dokumentformat, Bankverbindung, Steuern, Identifikation, Verhalten). |

Im Schritt **Prüfen** sehen Sie, was der Validator nach dem Speichern durchsetzt: die Regelkategorien, die akzeptierten Versionen und Profile sowie das Blockier- und Benachrichtigungsverhalten. Wählen Sie **Speichern & anwenden**, um es zu aktivieren.

{% hint style="warning" %}
Mit **Speichern & anwenden** ändern Sie auch die akzeptierten Versionen und Profile, die Blockierung und die Lieferantenbenachrichtigung. Manuell geänderte [Regel-Schweregrade](validation-rule-severities.md) bleiben erhalten. Bereits gespeicherte [Prüfberichte](validation-report.md) ändern sich nicht.
{% endhint %}

Wenn Sie unsicher sind, beginnen Sie mit **B2B Inland** (es blockiert nichts) und schalten **Blockierend** später je Dokumenttyp ein, siehe [Prüfung je Dokumenttyp](validation-per-document-type.md).

## Akzeptierte XRechnung-Versionen

Die Karte **Akzeptierte XRechnung-Versionen** listet die XRechnung-Versionen auf. Jede Version trägt ein Badge **aktuell**, **veraltet** oder **EOL** (Ende der Lebensdauer), ihr Veröffentlichungsdatum und eine Anmerkung. Markieren Sie die Versionen, die Sie akzeptieren, und wählen Sie **Speichern**.

* **Zweck:** Versionen fernhalten, die Ihr Prozess oder Ihr ERP nicht verarbeiten kann oder die veraltet sind.
* Bei einer ausgeschlossenen Version meldet DocBits `VAL-VERSION-NOT-ALLOWED`. Die Prüfung endet vor dem Schemaabgleich.
* DocBits vergleicht Haupt- und Nebenversion. Die Auswahl von `3.0.2` deckt auch die Versionsfamilie `3.0` ab.
* **Alle akzeptieren:** akzeptiert jede Version, auch später hinzukommende. Es wird sofort gespeichert, ohne **Speichern**. Das ist der Standard, wenn Sie nie eine Richtlinie konfiguriert haben.
* **Mindestens ein Eintrag:** Eine leere Auswahl lässt sich nicht speichern. Wenn Sie alles akzeptieren möchten, nutzen Sie **Alle akzeptieren**.
* Verwenden Sie **4.0 Preview** nur für Tests. Steht `VAL-VERSION-NO-BUNDLE` im Bericht, fehlen die Schema- und Geschäftsregelprüfungen für diese Version. [Fehlercodes im Prüfbericht](validation-findings.md)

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

Markieren Sie die benötigten Profile und wählen Sie **Speichern** oder nutzen Sie **Alle akzeptieren**. Für ein ausgeschlossenes Profil meldet DocBits `VAL-PROFILE-NOT-ALLOWED`. Diese Auswahl betrifft keine reinen XRechnung-UBL-Dateien.

<figure><img src="../../../../../.gitbook/assets/einvoice-setup-versions-20261207-de.png" alt="Die Karte Validierungs-Setup und die Karte Akzeptierte XRechnung-Versionen mit den Versions-Kontrollkästchen"><figcaption><p>Akzeptierte XRechnung-Versionen.</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/einvoice-profiles-20261207-de.png" alt="Die Karte Akzeptierte ZUGFeRD / Factur-X Profile mit den Profil-Kontrollkästchen"><figcaption><p>Akzeptierte ZUGFeRD- und Factur-X-Profile.</p></figcaption></figure>

## Schweregrade

Jede Validierungsregel hat einen **Schweregrad**, der bestimmt, was beim Auslösen geschieht. Dieselben Namen zeigt die Karte **Was bedeuten diese Schweregrade?** auf der Seite:

| Schweregrad | Auswirkung |
| --- | --- |
| **Kritischer Fehler** | Beendet die Validierung sofort. Keine weitere Prüfung läuft. Ob das Dokument blockiert wird, hängt zusätzlich von der Einstellung **Blockierend** des Dokumenttyps ab. |
| **Fehler** | Weitere Befunde können folgen. Entscheidend für den Stopp ist [Blockierend](validation-per-document-type.md). Die [Lieferantenbenachrichtigung](../notification-routing.md) hat einen eigenen Schalter. |
| **Warnung** | Erscheint im Prüfbericht, das Dokument durchläuft die Pipeline jedoch normal. |
| **Hinweis** | Nur zur Information erfasst. Es lehnt das Dokument weder ab noch blockiert es. |

Weiter: [Regel-Schweregrade](validation-rule-severities.md) und [Prüfung je Dokumenttyp](validation-per-document-type.md).
