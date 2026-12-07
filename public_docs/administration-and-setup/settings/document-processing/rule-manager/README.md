# Regelverwaltung

Die Regelverwaltung (**Rule Management**) legt fest, was DocBits tut, wenn eine Rechnung nicht zu ihrer Bestellung (Purchase Order, PO) passt: zum Beispiel wenn Menge, Stückpreis, Zusatzkosten oder Steuer abweichen. Ein Regelsatz beschreibt je Abweichungsart, ob die Rechnungswerte akzeptiert werden, ob stattdessen die Bestellwerte gelten und wie eine verbleibende Differenz im Export weitergegeben wird (zum Beispiel als Positionszuschlag oder als Belastungsanzeige bzw. Gutschrift).

Nutzen Sie sie, wenn Sie in ein ERP-System exportieren und Ihr Prozess eine definierte Behandlung von Bestellabweichungen braucht. Regelsätze werden von Administratoren bearbeitet, meist gemeinsam mit der Person, die für die Exportzuordnung ins ERP verantwortlich ist.

## Wo Sie sie finden

**Einstellungen** → **Dokumentenverarbeitung** → **Lookup Master Data** → **Rule Management**. Ist der Eintrag nicht sichtbar, kann ein Administrator unter **Einstellungen** → **Module** prüfen, ob das Modul Rule Management aktiviert ist.

<figure><img src="../../../../.gitbook/assets/s150-rule_management-de.png" alt="Liste der Regelverwaltung mit der Schaltfläche Neu; die Namen der Regelsätze sind ausgeblendet"><figcaption><p>Liste der Regelverwaltung. Konfigurierte Namen sind in diesem Beispiel ausgeblendet.</p></figcaption></figure>

## Die Regelsatzliste

| Spalte | Bedeutung |
| --- | --- |
| **Name** | Name des Regelsatzes. Einträge mit der Markierung **default** sind Vorlagen, die mit DocBits geliefert werden. |
| **Description** | Kurze Zusammenfassung, was der Regelsatz behandelt. |
| **Last Modified By** | Benutzer, der den Regelsatz zuletzt geändert hat. |
| **Last Modified At** | Zeitpunkt der letzten Änderung. |
| **Actions** | Einen Regelsatz bearbeiten, duplizieren oder löschen. |

Wählen Sie **Neu**, um einen Regelsatz zu erstellen. Ein neuer Regelsatz beginnt mit der Standardvorlage, sofern eine verfügbar ist. Wählen Sie einen Namen (oder die Bearbeiten-Aktion), um den Editor zu öffnen.

{% hint style="info" %}
**default**-Vorlagen sind schreibgeschützt: Änderungen daran können nicht gespeichert und sie können nicht gelöscht werden. Um eine Vorlage anzupassen, duplizieren Sie sie. Die Kopie erhält den Zusatz „(Copy)“ im Namen und kann frei bearbeitet werden.
{% endhint %}

## Der Editor

<figure><img src="../../../../.gitbook/assets/s150-rule_detailed_editing-de.png" alt="Regeleditor mit den Feldern Name und Beschreibung, einer Zeile Regel hinzufügen mit Dropdown für den Abschnitt, der Regeltabelle mit den Spalten Aktiv, Name und Abschnitt und der TOML-Datei auf der rechten Seite"><figcaption><p>Regeleditor: links die Regeln, rechts die zugrunde liegende TOML-Datei.</p></figcaption></figure>

* **Name** und **Description** identifizieren den Regelsatz in der Liste.
* **Add Rule**: Geben Sie einen Regelnamen ein, wählen Sie den **Section**, für den die Regel gilt (**Cost Lines**, **Tax Lines**, **Position Lines**, **Line Charges** oder **Header Charges**), und wählen Sie **Add Rule**.
* Die Regeltabelle listet jede Regel mit ihrem Schalter **Active**, dem **Name** und dem **Section**. Regeln, die nicht aktiv sind, werden nicht angewendet.
* Das Feld **TOML-File** zeigt die vollständige Konfiguration des Regelsatzes als Text. Hinzugefügte Regeln werden darin festgehalten; fortgeschrittene Benutzer können die Datei direkt bearbeiten.
* **Save** speichert den Regelsatz.
* **Test Export Json** öffnet einen Testbereich: Geben Sie eine **Document id** ein und wählen Sie **Test**, um das Exportergebnis für dieses Dokument mit dem aktuellen Regelsatz zu sehen.

Testen Sie mit einem Dokument, das die Abweichung abbildet, die Sie konfigurieren, bevor Sie sich in der Produktion auf einen geänderten Regelsatz verlassen.

## Wie Regeln aufgebaut sind

Jede Regel besteht aus Bedingungen und Aktionen.

* **Bedingungen** vergleichen den Rechnungswert mit dem erwarteten Bestellwert über einen Operator (gleich, größer als, größer oder gleich, kleiner als, kleiner oder gleich, innerhalb der Toleranz, außerhalb der Toleranz) und einen Genehmigungsstatus (**approved**, **rejected** oder **any**).
* **Aktionen** legen fest, was bei zutreffenden Bedingungen geschieht: die Wareneingangszeile, Kostenzeile, den Kopfzuschlag, Positionszuschlag oder die Steuerzeile verwenden oder den entsprechenden Eintrag einer Belastungsanzeige bzw. Gutschrift erzeugen (Wareneingangszeile, Kostenzeile, Kopfzuschlag, Positionszuschlag; bei der Gutschrift zusätzlich die Steuerzeile).

Die TOML-Datei enthält außerdem einen Metadatenblock (Version, Revision, Autor, Beschreibung, Erstellungs- und Änderungszeit) und eine Exportkonfiguration, die DocBits-Felder den Feldern des Exports zuordnet (Kopf, Steuerzeilen, Bestellkopfzuschläge, Wareneingangszeilen, Bestellpositionszuschläge, Kostenzeilen, Belastungsanzeige und Gutschrift). Ändern Sie die Exportkonfiguration nur gemeinsam mit den Personen, die für den ERP-Export zuständig sind.

## Beispiele

Die [TransactionConfig-Pro-Vorlage](transactionconfig-pro-template/README.md) führt 18 anschauliche Fälle (Menge, Stückpreis, Zuschläge und Steuer, jeweils innerhalb oder außerhalb der Toleranz, genehmigt oder abgelehnt) mit durchgerechneten Zahlen vor.

## Risiken

* Regelsätze beeinflussen die Ergebnisse des Bestellabgleichs und das, was ins ERP exportiert wird. Eine falsche Regel kann zu falschen Beträgen oder Belegen im Zielsystem führen.
* Ob aus einer Abweichung eine Belastungsanzeige, eine Gutschrift, ein Positionszuschlag oder nichts wird, hängt vom Regelsatz und von der Exportzuordnung ab. Klären Sie die vorgesehene buchhalterische Behandlung mit Ihrer Finanzabteilung.
* Das Löschen eines Regelsatzes entfernt seine Konfiguration. Duplizieren Sie ihn zuvor, wenn Sie ihn eventuell erneut brauchen.
