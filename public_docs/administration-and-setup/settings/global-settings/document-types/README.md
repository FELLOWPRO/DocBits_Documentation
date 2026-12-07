# Dokumenttypen

Ein Dokumenttyp sagt DocBits, welche Art von Dokument verarbeitet wird (zum Beispiel eine Rechnung oder eine Auftragsbestätigung) und wie: welche Felder und Tabellenspalten extrahiert werden, wie Werte korrigiert und geprüft werden, welches Layout der Prüfer sieht und welche Skripte laufen. Jeder Dokumenttyp wird separat konfiguriert.

**Wo:** Einstellungen → Dokumentenverarbeitung → Dokumenttypen (Seitenleistengruppe **Dokumentenverarbeitung**). Sie benötigen Administratorzugriff.

{% embed url="https://youtu.be/pFz_6tvNlU4" %}
Dokumenttypen in DocBits erklärt: Verarbeitungseinstellungen anlegen, konfigurieren und zuweisen
{% endembed %}

<figure><img src="../../../../.gitbook/assets/doctypes-activation-20261207-de.png" alt="Die Seite Dokumenttypen mit dem Bereich Standard-Dokumenttypen: die Karten Rechnung, Gutschrift, Lieferschein, Auftragsbestätigung, Vertrag und QUELLENSTEUER INSGESAMT, jede mit dem Badge Standard, den Schaltern Aktivieren und Extraktion, einem Einstellungs-Zahnrad und Konfigurationslinks wie Layouts, Felder, Tabellen und Untertypen von Dokumenten"><figcaption><p>Die Seite Dokumenttypen. Jede Karte enthält die Schalter Aktivieren und Extraktion, das Einstellungs-Zahnrad und die unten beschriebenen Konfigurationslinks.</p></figcaption></figure>

## Übersicht

Die Seite Dokumenttypen listet alle Dokumenttypen auf, die DocBits erkennt und verarbeitet. Sie ist in zwei Abschnitte gegliedert:

* **Standard-Dokumenttypen**: Vorkonfigurierte Typen von DocBits (zum Beispiel Rechnung, Gutschrift, Lieferschein, Auftragsbestätigung, Bestellung und Vertrag; die genaue Liste hängt von Ihrer Organisation ab). Jede Karte trägt ein Badge **Standard**. Diese Typen können nicht gelöscht werden. Typen, die für Ihre Benutzergruppe nicht verfügbar sind, werden nicht angezeigt.
* **Benutzerdefinierte Dokumenttypen**: Typen, die Sie für Ihre spezifischen geschäftlichen Anforderungen anlegen. Eine benutzerdefinierte Karte zeigt zusätzlich ein Papierkorb-Symbol zum Löschen des Typs. Ein benutzerdefinierter Typ kann nach dem Anlegen nicht umbenannt werden.

<figure><img src="../../../../.gitbook/assets/doctypes-custom-overview-20261207-de.png" alt="Der Bereich Benutzerdefinierte Dokumenttypen der Seite Dokumenttypen mit der Schaltfläche Neu; jede benutzerdefinierte Karte zeigt die Schalter Aktivieren und Extraktion, das Einstellungs-Zahnrad und ein Papierkorb-Symbol"><figcaption><p>Der Bereich Benutzerdefinierte Dokumenttypen. Im Gegensatz zu den Standardtypen hat jede benutzerdefinierte Karte ein Papierkorb-Symbol.</p></figcaption></figure>

## Steuerelemente je Dokumenttyp

Jede Dokumenttyp-Karte zeigt:

| Steuerelement | Beschreibung |
|---------|-------------|
| **Aktivieren** | Schalter, der diesen Dokumenttyp für die Verarbeitung ein- oder ausschaltet. Siehe [Dokumenttyp aktivieren oder deaktivieren](activation.md). |
| **Extraktion** | Schalter, der den Extraktionsmodus wählt, **Flex** oder **Fix**. Er schaltet die Extraktion nicht ein oder aus. Der Modus kann nur bei benutzerdefinierten Dokumenttypen geändert werden; bei Standardtypen wird die Änderung mit einer Fehlermeldung abgelehnt. |
| **Einstellungen** (Zahnrad-Symbol) | Öffnet [Weitere Einstellungen](more-settings/README.md) für diesen Dokumenttyp, zum Beispiel Benutzerdefinierte Validierungsregeln, Transformationsregeln und Duplikaterkennung. |
| **Löschen** (Papierkorb-Symbol, nur benutzerdefinierte Typen) | Löscht den benutzerdefinierten Dokumenttyp nach einer Bestätigung. Siehe [Benutzerdefinierten Dokumenttyp löschen](#benutzerdefinierten-dokumenttyp-löschen). |

## Konfigurationslinks

Unter den Schaltern Aktivieren und Extraktion enthält jede Karte Links zu den Konfigurationsbereichen dieses Dokumenttyps. **Layouts**, **Felder**, **Tabellen**, **Modelltraining** und **Dokument-Untertypen** werden immer angezeigt. **Validierungsregeln**, **Transformationsregeln**, **Skripte**, **E-Doc** und **Protokolle** erscheinen nur, wenn die jeweilige Funktion für den Typ oder die Organisation eingeschaltet ist; eine Karte kann daher weniger Links zeigen als die folgende Liste.

| Link | Was Sie konfigurieren | Anleitung |
|------|--------------------|-------|
| **Layouts** | Wo die Felder in der Validierungsansicht auf dem Dokumentbild liegen. | [Layout-Manager](layout-manager/README.md) |
| **Felder** | Die Datenfelder, die DocBits aus diesem Dokumenttyp extrahiert. | [Felder](fields/README.md) |
| **Tabellen** | Die Spalten der Positionstabelle. | [Tabellenspalten](table-columns/README.md) |
| **Validierungsregeln** | Ihre eigenen Regeln für Werte, die korrekt sein müssen, bevor ein Dokument exportiert werden kann. | [Benutzerdefinierte Validierungsregeln](custom-validation-rules.md) |
| **Transformationsregeln** | Schritte, die Werte nach der Extraktion und vor der Validierung korrigieren. | [Transformationsregeln](transformation-rules/README.md) |
| **Skripte** | Skripte, die während der Verarbeitung eines Dokuments laufen. | [Skripte](script/README.md) |
| **Modelltraining** | Die Trainingsdaten und das Modell für diesen Dokumenttyp. | [Modelltraining](model-training/README.md) |
| **E-Doc** | Standards für elektronische Dokumente wie XRechnung, ZUGFeRD, EDI und FatturaPA. | [E-Docs](edi/README.md) |
| **Dokument-Untertypen** | Unterkategorien dieses Dokumenttyps, zum Beispiel eine je Lieferantenvorlage. | [Dokument-Untertypen](document-sub-types.md) |
| **Protokolle** | Ein Eintrag je Auswertung einer Validierungs-, Transformations- oder Layoutauswahlregel, einschließlich der Bedingungsverfolgung. | [Protokolle](custom-validation-rules.md#logs) |

## Benutzerdefinierte Validierungsregeln

Benutzerdefinierte Validierungsregeln sind Regeln, die **Sie** für einen einzelnen Dokumenttyp schreiben. Sie prüfen Werte, die die Standardfeldprüfungen nicht abdecken können, zum Beispiel eine Steuer-ID des Lieferanten, die nur für deutsche Rechnungen über 250 EUR erforderlich ist, oder ein Fälligkeitsdatum, das nicht vor dem Rechnungsdatum liegen darf. Jede Regel hat eine Bedingung, die entscheidet, ob sie überhaupt greift, eine Prüfung, die erfüllt sein muss, und einen Schweregrad, der entscheidet, ob ein Verstoß das Dokument blockiert (Fehler) oder nur eine Meldung zeigt (Warnung).

Zwei Dinge sollten Sie vor der Nutzung wissen:

* Die Regeln werden **je Dokumenttyp** eingeschaltet, nicht für die ganze Organisation. Öffnen Sie das Zahnrad der Karte, öffnen Sie das Panel **Benutzerdefinierte Validierungsregeln** und schalten Sie den Schalter ein. Die Karte zeigt dann den Link **Validierungsregeln**.
* Solange der Schalter an ist, werden die eingebauten Betragsprüfungen (Gesamtbetrag = Netto + Steuer sowie die Positionsbetragsprüfungen) durch Ihre Regeln ersetzt. Legen Sie die Prüfungen, auf die Sie sich verlassen, als Regeln neu an, bevor Sie den Schalter einschalten.

Der Link auf der Karte öffnet die Regelliste des Dokumenttyps, in der Sie Regeln anlegen, aktivieren, bearbeiten, testen und löschen.

{% hint style="info" %}
Um eine Regel zu kopieren, statt sie neu aufzubauen, folgen Sie [Benutzerdefinierte Validierungsregel duplizieren](duplicate-a-custom-validation-rule.md).
{% endhint %}

[Benutzerdefinierte Validierungsregeln](custom-validation-rules.md) erklärt den gesamten Ablauf: Aktivieren, die Regelliste, die drei Ebenen (Kopffeld, Tabellenzeile, gesamte Tabelle), die Prüfungen (Erforderlich, Formel, Muster, Bereich, Felder vergleichen, Erlaubte Werte, Werteliste), den Bedingungsschritt [Regelbedingungen (Gilt, wenn)](rule-conditions-applies-when.md), das Testen einer Regel an einem Dokument, die Ausführungs-[Protokolle](custom-validation-rules.md#logs), fertige Rezepte und die Fehlerbehebung.

## Felder und Pflichtangaben

Der Link **Felder** einer Karte öffnet die Feldkonfiguration des Dokumenttyps: Gruppe, technischer Feldname, Anzeigebeschriftung, erforderlich, schreibgeschützt, ausgeblendet sowie die Schwellenwerte für OCR und Match-Score. Eine lesbare Anzeigebeschriftung ist eine eigene Einstellung, getrennt vom technischen Feldnamen; ihre Änderung legt kein neues Feld an. Ein Feld als erforderlich zu markieren bedeutet, dass ein Wert angegeben werden muss. Es erfindet keinen fehlenden Wert und garantiert keine korrekte Extraktion. Siehe [Felder](fields/README.md) und [Felder hinzufügen und bearbeiten](fields/adding-and-editing-fields.md).

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/document-types-fields-admin/v1/de.mp4" %}
Felder eines Dokumenttyps konfigurieren
{% endembed %}

[Mit Untertiteln ansehen](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/document-types-fields-admin/v1/de.html)

Testen Sie eine geänderte Konfiguration mit repräsentativen Dokumenten, bevor Sie sie produktiv einsetzen.

## Benutzerdefinierten Dokumenttyp anlegen

1. Scrollen Sie zum Abschnitt **Benutzerdefinierte Dokumenttypen**.
2. Klicken Sie auf **+ Neu**.
3. Geben Sie einen eindeutigen Namen für den neuen Dokumenttyp ein. Der Name darf Buchstaben, Ziffern, Leerzeichen, Bindestriche und Unterstriche enthalten. DocBits wandelt Leerzeichen in Unterstriche und den Namen in Großbuchstaben um; er darf keinem vorhandenen Standard- oder benutzerdefinierten Typ entsprechen. Der Name kann später nicht geändert werden.
4. Durchlaufen Sie die angebotenen Einrichtungsschritte für den vorgesehenen Extraktionsmodus, Felder, Gruppen und gegebenenfalls Tabellen.
5. Schalten Sie danach auf der neuen Karte **Aktivieren** ein. **Ein neuer Dokumenttyp ist standardmäßig inaktiv** und verarbeitet keine Dokumente, bis Sie ihn aktivieren.

Modelltraining und Extraktionskonfiguration sind unabhängig vom bloßen Speichern eines Pflichtfeldmerkmals.

## Benutzerdefinierten Dokumenttyp löschen

Nur benutzerdefinierte Dokumenttypen können gelöscht werden. Standardtypen haben kein Papierkorb-Symbol.

1. Klicken Sie auf der Karte des benutzerdefinierten Typs auf das Papierkorb-Symbol.
2. Bestätigen Sie den Dialog **Sind Sie sicher?** mit **Löschen**. In der Oberfläche gibt es kein Rückgängigmachen.

<figure><img src="../../../../.gitbook/assets/doctypes-delete-dialog-20261207-de.png" alt="Der Bestätigungsdialog Sind Sie sicher? Bestätigen Sie Ihre Auswahl! mit den Schaltflächen Abbrechen und Löschen über der Seite Dokumenttypen"><figcaption><p>Das Löschen eines benutzerdefinierten Typs verlangt eine Bestätigung. Abbrechen lässt den Typ unverändert.</p></figcaption></figure>

Das Löschen entfernt den Typ zusammen mit seinen Feldgruppen, Feldern, Feldvalidierungsregeln, Tabellen und Tabellenspalten. Es wird nicht geprüft, ob Dokumente dieses Typs existieren, und vorhandene Dokumente werden weder geändert noch entfernt. Deaktivieren Sie den Typ, statt ihn zu löschen, wenn Sie nur die Verarbeitung beenden möchten, denn beim Deaktivieren bleibt die gesamte Konfiguration erhalten (siehe [Dokumenttyp aktivieren oder deaktivieren](activation.md)).

{% hint style="info" %}
Detaillierte Einrichtungsanweisungen finden Sie unter [Dokumenttyp einrichten](../../../setup/document-types/).
{% endhint %}
