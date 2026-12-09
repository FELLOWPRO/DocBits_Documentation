# Regelverwaltung

Die **Regelverwaltung** legt fest, was DocBits tut, wenn eine Rechnung nicht zu ihrer Bestellung (Purchase Order, PO) passt: zum Beispiel wenn Menge, Stückpreis, Zusatzkosten oder Steuer abweichen. Ein Regelsatz beschreibt je Abweichungsart, ob die Rechnungswerte akzeptiert werden, ob stattdessen die Bestellwerte gelten und wie eine verbleibende Differenz im Export weitergegeben wird (zum Beispiel als Positionszuschlag oder als Belastungsanzeige bzw. Gutschrift).

Nutzen Sie sie, wenn Sie in ein ERP-System exportieren und Ihr Prozess eine definierte Behandlung von Bestellabweichungen braucht. Regelsätze werden von Administratoren bearbeitet, meist gemeinsam mit der Person, die für die Exportzuordnung ins ERP verantwortlich ist. Ein Regelsatz ist eine TOML-Datei: Sie kann als Zuordnungsdatei eines M3-Exports ausgewählt werden (siehe [Export](../export/README.md), Option **Select TOML**) und steuert damit auch, was an das ERP gesendet wird.

## Wo Sie sie finden

**Einstellungen** → **Dokumentenverarbeitung** → **Stammdaten** → **Regelverwaltung** (neben **Liste von Werten**). Ist der Eintrag nicht sichtbar, kann ein Administrator unter **Einstellungen** → **Modul** prüfen, ob das Modul Rule Management aktiviert ist.

<figure><img src="../../../../.gitbook/assets/s150-rule_management-de.png" alt="Liste der Regelverwaltung mit der Schaltfläche Neu; die Namen der Regelsätze sind ausgeblendet"><figcaption><p>Liste der Regelverwaltung. Konfigurierte Namen sind in diesem Beispiel ausgeblendet.</p></figcaption></figure>

## Die Regelsatzliste

| Spalte | Bedeutung |
| --- | --- |
| **Name** | Name des Regelsatzes. Einträge mit der orangefarbenen Markierung **Standard** sind Vorlagen, die mit DocBits geliefert werden. |
| **Beschreibung** | Kurze Zusammenfassung, was der Regelsatz behandelt. |
| **Zuletzt Geändert Von** | Benutzer, der den Regelsatz zuletzt geändert hat. |
| **Zuletzt Geändert Am** | Zeitpunkt der letzten Änderung. |
| **Aktionen** | Das Zeilenmenü (drei Punkte) bietet **Bearbeiten**, **Duplizieren** und **Löschen**. **Löschen** wird für **Standard**-Zeilen nicht angeboten. |

**Name** und **Beschreibung** lassen sich sortieren und filtern; die Liste zeigt 25 Zeilen pro Seite.

Wählen Sie **Neu**, um einen Regelsatz zu erstellen. Ein neuer Regelsatz beginnt mit der Standardvorlage, sofern eine verfügbar ist; der **Name** ist erforderlich, bevor Sie speichern können. Wählen Sie eine Zeile (oder **Bearbeiten**), um den Editor zu öffnen.

<figure><img src="../../../../.gitbook/assets/rule-management-row-menu-20261207-de.png" alt="Liste der Regelverwaltung mit geöffnetem Zeilenmenü: Bearbeiten, Duplizieren und Löschen"><figcaption><p>Das Zeilenmenü eines Regelsatzes: Bearbeiten, Duplizieren und Löschen.</p></figcaption></figure>

{% hint style="info" %}
**Standard**-Vorlagen sind schreibgeschützt: Sie öffnen sich als „Vorlage Ansehen“, ihre Regel-Kontrollkästchen sowie **Speichern** sind deaktiviert, und sie können nicht gelöscht werden. Um eine Vorlage anzupassen, duplizieren Sie sie. Die Kopie erhält den Zusatz „(Copy)“ im Namen und kann frei bearbeitet werden.
{% endhint %}

## Der Editor

<figure><img src="../../../../.gitbook/assets/rule-editor-default-20261207-de.png" alt="Regeleditor mit den Feldern Name und Beschreibung, einer Zeile Regel hinzufügen mit Dropdown für den Abschnitt, der Regeltabelle mit den Spalten Aktiv, Name, Abschnitt und Aktionen und der TOML-Datei auf der rechten Seite"><figcaption><p>Regeleditor (Standardvorlage, schreibgeschützt): links die Regeln, rechts die zugrunde liegende TOML-Datei.</p></figcaption></figure>

* **Name** und **Beschreibung** identifizieren den Regelsatz in der Liste.
* **Regel hinzufügen**: Geben Sie einen Regelnamen ein, wählen Sie den **Abschnitt**, für den die Regel gilt (unter anderem **Kostenzeilen**, **Steuerzeilen**, **Positionszeilen** und **Kopfzeilengebühren**; die Zuschläge je Zeile erscheinen in der Regeltabelle als **Kosten der Leitung**), und klicken Sie auf **Regel hinzufügen**. Der Abschnitt **Positionszeilen** wird in der Regeltabelle als **Quittungszeilen** angezeigt.
* Die Regeltabelle listet jede Regel mit ihrem Kontrollkästchen **Aktiv**, dem **Name** und dem **Abschnitt** sowie ein Menü **Aktionen** (drei Punkte) mit **Delete** für die Regel. Regeln, die nicht aktiv sind, werden nicht angewendet.
* Klicken Sie auf eine Regel, um sie auszuwählen. Die Schaltfläche **Regel hinzufügen** wechselt dann zu **Update-Regel** (mit **Abbrechen**), und die Bereiche **Kriterien** und **Aktionen** für diese Regel öffnen sich (siehe unten).
* Das Feld **TOML-Datei** zeigt die vollständige Konfiguration des Regelsatzes als Text. Hinzugefügte Regeln werden darin festgehalten; fortgeschrittene Benutzer können die Datei direkt bearbeiten.
* **Speichern** speichert den Regelsatz.
* **Test Json exportieren** öffnet einen Testbereich: Geben Sie eine **Document id** ein und klicken Sie auf **Test**. Er zeigt das Export-JSON, das das Dokument aktuell mit der für seinen Dokumenttyp gespeicherten Exportkonfiguration erzeugt. Regeländerungen erscheinen dort erst, nachdem die TOML-Datei gespeichert und in den Exporteinstellungen zugewiesen wurde (**Select TOML**); ungespeicherte Änderungen im Editor werden nicht verwendet. Die Schaltfläche funktioniert auch für **Standard**-Vorlagen, sodass Sie deren Export-JSON prüfen können, bevor Sie eine duplizieren.

<figure><img src="../../../../.gitbook/assets/rule-editor-test-20261207-de.png" alt="Der Testbereich neben der TOML-Datei mit dem Feld Document id und der Schaltfläche Test"><figcaption><p>Der Testbereich öffnet sich neben der TOML-Datei: Geben Sie eine Dokument-ID ein und klicken Sie auf „Test“.</p></figcaption></figure>

Testen Sie mit einem Dokument, das die Abweichung abbildet, die Sie konfigurieren, bevor Sie sich in der Produktion auf einen geänderten Regelsatz verlassen.

## Wie Regeln aufgebaut sind

Jede Regel besteht aus Bedingungen und Aktionen, die Sie in den Bereichen **Kriterien** und **Aktionen** bearbeiten, nachdem Sie eine Regel ausgewählt haben.

* **Kriterien** (Bedingungen) legen fest, wann die Regel gilt. Wählen Sie den zu vergleichenden Wert (zum Beispiel Menge, Stückpreis oder Zuschlag je Einheit), den **Vergleichs-Typ** (**Unterschied** oder **Wert**) und den **Vergleichs-Operator** (**Gleichberechtigt**, **Greater than**, **Greater than or equal**, **Less than**, **Less than or equal**, **Innerhalb der Toleranzgrenze**, **Außerhalb der Toleranz**) und geben Sie dann den **Wert** ein. Die Auswahl **Genehmigt** / **Rejected** wird nur für **Außerhalb der Toleranz** angeboten. Einzelne Bedingungen lassen sich in der Bedingungstabelle löschen.

<figure><img src="../../../../.gitbook/assets/rule-editor-criteria-20261207-de.png" alt="Die Bereiche Kriterien und Aktionen einer ausgewählten Regel unterhalb der Regeltabelle"><figcaption><p>Die Bereiche „Kriterien“ und „Aktionen“ der ausgewählten Regel.</p></figcaption></figure>
* **Aktionen** legen fest, was bei zutreffenden Bedingungen geschieht: Wählen Sie den **Aktions-Typ** (die Wareneingangszeile, Kostenzeile, den Kopfzuschlag, Positionszuschlag oder die Steuerzeile verwenden oder den entsprechenden Eintrag einer Belastungsanzeige bzw. Gutschrift erzeugen; bei der Gutschrift zusätzlich die Steuerzeile). Je nach Aktion können Sie Werte wie Menge, Stückpreis, Betrag, Kostenelement, Reihenfolge, Sachkonto, Belegtext und **Dimension 1** bis **Dimension 7** festlegen und optional **Bedingungsausdruck hinzufügen** einschalten, um die Aktion weiter einzuschränken.

Die TOML-Datei enthält außerdem einen Metadatenblock (Version, Revision, Autor, Beschreibung, Erstellungs- und Änderungszeit) und eine Exportkonfiguration, die DocBits-Felder den Feldern des Exports zuordnet (Kopf, Steuerzeilen, Bestellkopfzuschläge, Wareneingangszeilen, Bestellpositionszuschläge, Kostenzeilen, Belastungsanzeige und Gutschrift). Ändern Sie die Exportkonfiguration nur gemeinsam mit den Personen, die für den ERP-Export zuständig sind.

## Beispiele

Die [TransactionConfig-Pro-Vorlage](transactionconfig-pro-template/README.md) führt 18 anschauliche Fälle (Menge, Stückpreis, Zuschläge und Steuer, jeweils innerhalb oder außerhalb der Toleranz, genehmigt oder abgelehnt) mit durchgerechneten Zahlen vor.

## Risiken

* Regelsätze beeinflussen die Ergebnisse des Bestellabgleichs und das, was ins ERP exportiert wird. Eine falsche Regel kann zu falschen Beträgen oder Belegen im Zielsystem führen.
* Ob aus einer Abweichung eine Belastungsanzeige, eine Gutschrift, ein Positionszuschlag oder nichts wird, hängt vom Regelsatz und von der Exportzuordnung ab. Klären Sie die vorgesehene buchhalterische Behandlung mit Ihrer Finanzabteilung.
* Das Löschen eines Regelsatzes (oder einer einzelnen Regel) wirkt sofort; es gibt keine Bestätigungsabfrage. Duplizieren Sie den Regelsatz zuvor, wenn Sie ihn eventuell erneut brauchen.
