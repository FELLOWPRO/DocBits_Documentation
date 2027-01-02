---
description: "Referenz aller Zeilenaktionen im Dashboard: das Duplikatsymbol und jeder Eintrag des Aktionsmenüs mit Zweck, Wirkung, Sichtbarkeit und Risiken."
---

# Zeilenaktionen

Die Spalte **Aktionen** des Dashboards enthält pro Dokument zwei Dinge: ein Symbol, das auf mögliche Duplikate hinweist, und das Drei-Punkte-Menü **Aktionen**. Diese Seite erklärt jeden Eintrag: wofür er gedacht ist, was er genau mit dem Dokument macht, wer ihn sieht und worauf Sie achten sollten.

Welche Einträge Sie sehen, hängt von Ihren Berechtigungen, dem Dokumentstatus, den Einstellungen Ihrer Organisation und den aktiven Modulen ab. Ein Eintrag, der für ein Dokument nicht zutrifft, wird nicht angezeigt. Fehlt ein erwarteter Eintrag, prüfen Sie zuerst die Bedingungen in der folgenden Tabelle und fragen Sie dann Ihren Administrator.

<!-- screenshots pending: duplicate panel, restart workflows confirmation, workflow log panel, e-invoice download options -->

<figure><img src="../../../.gitbook/assets/row-actions-menu-0101-de.png" alt="Aktionen einer PDF-Rechnung vor der Validierung" width="248"><figcaption><p>Öffnen Sie die drei Punkte in der Dokumentzeile. Bei dieser Rechnung sind zehn Aktionen verfügbar. Einträge für Workflows erscheinen nur unter den unten beschriebenen Bedingungen.</p></figcaption></figure>

## Alle Einträge im Überblick

| Eintrag | Was er bewirkt | Angezeigt, wenn |
| --- | --- | --- |
| Duplikatsymbol (orange) | Öffnet das Duplikat-Panel, um zugehörige Dokumente zu vergleichen. Ändert nichts. | Das Dokument hat mögliche Duplikate. |
| **Validiere** | Öffnet das Dokument im Validierungsbildschirm. | Sie dürfen das Dokument bearbeiten und es läuft nicht, ist nicht in einem Workflow, wird nicht neu gestartet, ist nicht abgeschlossen, nicht in einem Fehlerstatus und wartet nicht auf die Qualitätsbestätigung. |
| **Zuweisen an** | Weist das Dokument einem Benutzer oder einer Gruppe zu. | Sie dürfen das Dokument aktualisieren, es ist nicht abgeschlossen, nicht in einem Workflow, läuft nicht und wird nicht neu gestartet, und die Einstellung **Zuweisen an** erlaubt es Ihnen. |
| **Dokumentenfluss** | Zeigt die Verarbeitungsschritte als nummerierte Karten. | Immer. |
| **Herunterladen** | Speichert die Originaldatei. | Sie dürfen das Dokument ansehen und es läuft nicht und wird nicht neu gestartet. |
| **Vorschau-Dateien herunterladen** | Speichert das lesbare Vorschau-PDF eines elektronischen Dokuments. | Das Dokument hat eine Vorschaudatei. |
| **Neustart** | Verarbeitet das Dokument erneut aus der Originaldatei. Verwirft extrahierte Daten. | Administratoren oder Benutzer, die die Einstellung **Neustart** je nach Status zulässt. |
| **Mit Seitenauswahl neu starten** | Wie **Neustart**, aber begrenzt auf die ersten Seiten. | Wie **Neustart**, jedoch nicht, solange das Dokument auf die Qualitätsbestätigung wartet. |
| **Workflows neu starten** | Führt die Workflows des aktuellen Status erneut aus. Behält alle Daten. | Administratoren, Workflows aktiviert, und nur in bestimmten Status. |
| **Dokumenten-Logs** | Zeigt den aufgezeichneten Verlauf des Dokuments. | Immer. |
| **Workflow-Logs** | Zeigt die Workflow-Läufe des Dokuments. | Administratoren, Workflows aktiviert. |
| **Regelausführungsprotokolle** | Zeigt, was Regeln mit dem Dokument gemacht haben. | Administratoren, und der Dokumenttyp nutzt eine Regelfunktion. |
| **Analysieren** | Öffnet die Analyse des Dokuments durch den Assistenten. | Der **Validation assistant** ist eingeschaltet. |
| **Löschen** | Löscht das Dokument nach Bestätigung. | Sie dürfen es löschen und es ist nicht abgeschlossen, nicht exportiert, nicht in einem Workflow, läuft nicht und wird nicht neu gestartet. |

Weitere Einträge erscheinen nur in besonderen Situationen, siehe [Bedingte Einträge](#bedingte-eintrage).

## Duplikate anzeigen (oranges Symbol)

**Zweck:** herausfinden, ob ein Dokument bereits früher importiert oder erfasst wurde.

Das orange Duplikatsymbol erscheint neben dem Aktionsmenü eines Dokuments mit möglichen Duplikaten. Sein Tooltip lautet **Duplikate anzeigen**. Wählen Sie es, um das Duplikat-Panel unterhalb der Tabelle zu öffnen und die zugehörigen Dokumente zu vergleichen. Das Symbol zeigt nur Informationen an und ändert kein Dokument.

Wie DocBits Duplikate findet, wird pro Dokumenttyp festgelegt, siehe [Duplikaterkennung](../../../administration-and-setup/settings/global-settings/document-types/more-settings/duplicate-document-handling.md). Das Symbol ist ein anderes Bedienelement als das rote Ausrufezeichen hinter dem Menü, das anzeigt, dass das Dokument neu gestartet werden muss.

<figure><img src="../../../.gitbook/assets/row-actions-dup-0102-de.png" alt="Bereich „Erkennung von doppelten Dokumenten“ mit Dateiname, Seitenzahl, Importzeit und Status" width="593"><figcaption><p>Beispiel für einen möglichen Treffer. Vergleichen Sie die angezeigte Datei mit dem ausgewählten Dokument, bevor Sie entscheiden, ob sie doppelt vorliegt.</p></figcaption></figure>

## Validiere

**Zweck:** das Dokument prüfen und korrigieren.

**Validiere** öffnet das Dokument im Validierungsbildschirm, genau wie ein Klick auf die Zeile. Sie sehen den Eintrag, wenn Sie das Dokument bearbeiten dürfen und sein Status es erlaubt. Er wird nicht angeboten für Dokumente, die laufen, in einem Workflow sind, neu gestartet werden, abgeschlossen sind, einen Fehlerstatus haben oder auf die Qualitätsbestätigung warten.

## Zuweisen an

**Zweck:** ein Dokument an die Person oder das Team übergeben, die es bearbeiten soll.

**Zuweisen an** öffnet einen Dialog. Wählen Sie optional zuerst eine Unterorganisation, legen Sie fest, ob das Dokument an einen **Benutzer** oder eine **Gruppe** geht, wählen Sie dann den Benutzer bzw. die Gruppe und bestätigen Sie. Danach wird die Liste aktualisiert.

Sie sehen den Eintrag, wenn Sie das Dokument aktualisieren dürfen, das Dokument nicht abgeschlossen, nicht in einem Workflow, nicht in Verarbeitung und nicht im Neustart ist und die Einstellung **Zuweisen an** Ihrer Organisation es Ihnen erlaubt: **Nur für Admin** (nur Administratoren, Standard) oder **Alle Benutzer**. Siehe [Dashboard-Einstellungen](../../../administration-and-setup/settings/global-settings/dashboard/README.md).

<figure><img src="../../../.gitbook/assets/row-actions-assign-0101-de.png" alt="Leere Auswahl für Unterorganisation und Empfänger" width="400"><figcaption><p>Wählen Sie, ob eine Person oder eine Gruppe das Dokument bearbeiten soll. Prüfen Sie den Empfänger vor dem Speichern.</p></figcaption></figure>

## Dokumentenfluss

**Zweck:** verstehen, welche Verarbeitungsschritte ein Dokument durchlaufen hat und wo es hängt.

**Dokumentenfluss** ist für jedes Dokument verfügbar und öffnet den Verarbeitungsverlauf auf einer eigenen Seite als nummerierte Karten mit Modul, Status, Dauer und Logs je Schritt. Wie Sie die Karten lesen, steht unter [Dokumentenfluss](document-flow.md).

<figure><img src="../../../.gitbook/assets/row-actions-flow-0101-de.png" alt="Prozessstatistik mit 12 abgeschlossenen und 3 wartenden Schritten" width="320"><figcaption><p>12 von 15 Schritten sind abgeschlossen. Die drei wartenden Schritte erklären, warum der Fortschritt bei 80 % liegt.</p></figcaption></figure>

## Herunterladen

**Zweck:** die Originaldatei zurückerhalten.

**Herunterladen** speichert die Originaldatei des Dokuments. Der Eintrag wird angezeigt, wenn Sie das Dokument ansehen dürfen und es nicht läuft und nicht neu gestartet wird. Weitere Einträge wie **ZugferdPDF herunterladen**, **Peppol BIS Billing herunterladen** oder **PDF mit Anmerkungen herunterladen** erscheinen nur, wenn das Dokument dieses Format hat; siehe [Bedingte Einträge](#bedingte-eintrage).

## Vorschau-Dateien herunterladen

**Zweck:** ein elektronisches Dokument (zum Beispiel eine E-Rechnung) in lesbarer Form ansehen.

**Vorschau-Dateien herunterladen** speichert das lesbare Vorschau-PDF, das DocBits für ein elektronisches Dokument erstellt hat. Der Eintrag wird nur für Dokumente mit einer solchen Vorschaudatei angezeigt; gescannte oder normale PDF-Dokumente haben in der Regel keine.

<figure><img src="../../../.gitbook/assets/row-actions-xml-0102-de.png" alt="Aktionsmenü einer XML-Rechnung mit zwei Downloadoptionen" width="246"><figcaption><p>Mit „Herunterladen“ erhalten Sie die XML-Originaldatei. „Vorschau-Dateien herunterladen“ speichert dieselbe Rechnung als lesbares PDF.</p></figcaption></figure>

## Neustart

**Zweck:** ein Dokument von Grund auf neu verarbeiten, zum Beispiel nachdem Sie Einstellungen geändert haben, die die Extraktion beeinflussen, oder wenn die Verarbeitung mit einem Fehler endete.

**Neustart** verarbeitet das Dokument erneut aus der Originaldatei. DocBits verwirft die extrahierten Daten, den PO-Matching-Status, Warnungen, die Gruppenzuweisung und das Export-Log des Dokuments und führt die gesamte Verarbeitung neu aus. Ihre Korrekturen bleiben nicht erhalten.

**Wer ihn sieht:** Administratoren oder andere Benutzer, wenn die Einstellung **Neustart** der Organisation es erlaubt (**Nur für Admin**, **Nur Admin und Zuweisung**, **Alle Benutzer**) und sie das Dokument aktualisieren dürfen. Für Benutzer ohne Adminrechte muss der Status **Bereit zur Validierung**, ein Fehlerstatus oder **Export error** sein, oder das Dokument ist als neustartpflichtig markiert. Abgeschlossene Dokumente können nicht neu gestartet werden.

**Grenzen:** Ein Dokument, das gerade verarbeitet wird, kann nicht neu gestartet werden, es sei denn, es ist als neustartpflichtig markiert. Sperrt Ihre Organisation abgeschlossene Dokumente, wird ein gesperrtes Dokument abgelehnt. Ein Dokument, das auf die Qualitätsbestätigung wartet, wird nur bestätigt und nicht erneut extrahiert.

{% hint style="warning" %}
Ein Neustart verwirft die extrahierten Daten und Ihre Korrekturen. Prüfen Sie zuerst die Verarbeitungsmeldungen (siehe [Dokumentenfluss](document-flow.md)) und verwenden Sie stattdessen [Workflows neu starten](#workflows-neu-starten), wenn nur die Workflows erneut laufen sollen.
{% endhint %}

## Mit Seitenauswahl neu starten

**Zweck:** nur die ersten Seiten eines sehr langen Dokuments verarbeiten oder alle Seiten eines Dokuments, das abgeschnitten wurde.

**Mit Seitenauswahl neu starten** macht dasselbe wie **Neustart**, fragt aber zuerst, wie viele Seiten verarbeitet werden sollen. Wählen Sie **Alle Seiten** für die gesamte Datei. Für einen Ausschnitt wählen Sie **Bereich von** und geben rechts neben **bis** die letzte Seite ein. Die erste Seite ist immer 1, die letzte ist standardmäßig 5. Bestätigen Sie mit **Neustart**. Das Dokument wird erneut aus der Originaldatei verarbeitet, aber nur mit den Seiten bis zu dieser Zahl. Die Begrenzung wird am Dokument gespeichert, spätere einfache Neustarts behalten sie also bei, bis Sie **Alle Seiten** wählen. Ungültige Werte werden abgelehnt.

Es gelten dieselben Sichtbarkeitsregeln wie bei **Neustart**; der Eintrag ist nicht verfügbar, solange ein Dokument auf die Qualitätsbestätigung wartet. Dieselbe Warnung zu verworfenen Daten gilt auch hier.

<figure><img src="../../../.gitbook/assets/row-actions-range-0101-de.png" alt="Seitenbereich von 1 bis 1" width="420"><figcaption><p>Die Startseite ist fest vorgegeben. Tragen Sie für die erste Seite allein rechts eine 1 ein.</p></figcaption></figure>

<figure><img src="../../../.gitbook/assets/row-actions-all-0101-de.png" alt="Neustart mit allen Seiten" width="420"><figcaption><p>Wählen Sie „Alle Seiten“, um eine frühere Seitenbegrenzung aufzuheben. Die Änderung wird erst beim Neustart wirksam.</p></figcaption></figure>

## Workflows neu starten

**Zweck:** die Workflows eines Dokuments erneut ausführen, ohne es erneut zu extrahieren.

**Workflows neu starten** belässt die erfassten Daten unverändert. Die Workflows, die zum aktuellen Status des Dokuments gehören, laufen erneut. Ein Bestätigungsdialog zeigt, wie viele Dokumente betroffen sind; anschließend meldet eine Nachricht, wie viele Workflows gestartet, übersprungen wurden oder fehlgeschlagen sind. Ein Dokument gilt als fehlgeschlagen, wenn kein Workflow ausgeführt werden konnte, zum Beispiel während einer Wartezeit oder bei einem Ausführungslimit.

Der Eintrag wird Administratoren angezeigt, wenn Workflows aktiviert sind, und nur für Dokumente, die auf Prüfung oder Freigabe warten, abgelehnt wurden oder einen Fehlerstatus haben. Exportierte Dokumente sind bewusst ausgenommen, um einen doppelten Export zu vermeiden. Die Ergebnisse erscheinen in den [Workflow-Logs](../../../administration-and-setup/workflow/workflow-logs.md).

Prüfen Sie im Dialog unter **Alle passenden Workflows**, welche Abläufe ausgewählt sind. Entfernen Sie das Häkchen bei jedem Workflow, den Sie nicht erneut ausführen möchten. Prüfen Sie vor dem Bestätigen die Anzahl auf der Schaltfläche. Mit **Abbrechen** schließen Sie den Dialog, ohne einen Workflow zu starten.

<figure><img src="../../../.gitbook/assets/row-actions-bulk-0102-de.png" alt="Neustart für ein Dokument mit den ausgewählten Workflows „Rechnungen zur Freigabe“ und „Zahlungsziel prüfen“" width="560"><figcaption><p>Im Beispiel sind für ein Dokument zwei Workflows ausgewählt. Die Schaltfläche zeigt die Zahl der Workflows an.</p></figcaption></figure>

## Dokumenten-Logs

**Zweck:** sehen, was mit einem Dokument passiert ist und wer seinen Status geändert hat.

**Dokumenten-Logs** öffnet ein Popup mit den aufgezeichneten Einträgen (**Geändert Von/An**, **Beschreibung**, **Vorheriger Status**, **Aktueller Stand**). Details zum Popup stehen im Abschnitt [Dokumenten-Logs](README.md#dokumenten-logs) der Dashboard-Anleitung. Der Eintrag wird immer angezeigt.

<figure><img src="../../../.gitbook/assets/row-actions-logs-0101-de.png" alt="Spaltenüberschriften der Dokumenten-Logs" width="800"><figcaption><p>Vergleichen Sie die beiden rechten Spalten. Links davon stehen Zeitpunkt, Person und Beschreibung der Änderung.</p></figcaption></figure>

## Workflow-Logs

**Zweck:** prüfen, welche Workflows für das Dokument gelaufen sind und mit welchem Ergebnis.

**Workflow-Logs** öffnet ein Seitenpanel neben der Tabelle mit den Workflow-Läufen des Dokuments; es kann als volle Seite geöffnet werden. Der Eintrag wird Administratoren angezeigt, wenn Workflows aktiviert sind. Siehe [Workflow-Logs](../../../administration-and-setup/workflow/workflow-logs.md).

<figure><img src="../../../.gitbook/assets/row-actions-logs-0102-de.png" alt="Erfolgreicher Lauf des Workflows „Rechnungen zur Freigabe“ mit Zeitstempel und Laufzeit" width="635"><figcaption><p>Das grüne Häkchen zeigt, dass der Workflow erfolgreich lief. Der Pfeil links neben dem Namen öffnet die Details.</p></figcaption></figure>

## Regelausführungsprotokolle

**Zweck:** herausfinden, warum eine Validierungs-, Transformations- oder Layoutauswahlregel ausgelöst wurde, einen Wert geändert hat oder stumm blieb.

**Regelausführungsprotokolle** öffnet das Regelprotokoll des Dokuments in einem Vollbild-Dialog; Dokument und Dokumenttyp sind bereits eingetragen. Die Ansicht ist schreibgeschützt. Der Eintrag wird Administratoren angezeigt, wenn der Dokumenttyp Manage Layouts, Transformationsregeln oder Custom Validation Rules nutzt. Siehe [Regelausführungsprotokolle](../../../administration-and-setup/settings/global-settings/document-types/rule-execution-logs.md).

<figure><img src="../../../.gitbook/assets/row-actions-rules-0101-de.png" alt="Filter für Regeltyp, Ergebnis und Ausführung" width="508"><figcaption><p>Wählen Sie den Regeltyp. Über „Ausgeführt“ können Sie prüfen, welche Regeln tatsächlich liefen.</p></figcaption></figure>

## Analysieren

**Zweck:** eine Erklärung erhalten, wie das Dokument verarbeitet wurde, einschließlich Zeiten.

**Analysieren** öffnet die Analyse des Dokuments durch den Assistenten in einem Panel neben der Tabelle; bei schmalen Fenstern überlagert das Panel die Tabelle. Wählen Sie **Analysieren** für dasselbe Dokument erneut, startet die Analyse neu. Der Eintrag ist verfügbar, wenn ein Administrator den **Validation assistant** unter **Einstellungen → Organization & Access → Company Information → Assistants** eingeschaltet hat; siehe [Firmeninformationen](../../../administration-and-setup/settings/global-settings/company-information/README.md). Dieselbe Analyse lässt sich auch aus dem Status-Popup öffnen. Wurden für das Dokument keine Verarbeitungszeiten aufgezeichnet, weist das Panel darauf hin.

<figure><img src="../../../.gitbook/assets/row-actions-analysis-0101-de.png" alt="Verarbeitungszeiten der Beispielrechnung nach Phasen" width="380"><figcaption><p>Die Extraktion dauerte 4,46 Sekunden. Wartezeiten vor der Verarbeitung stehen in eigenen Zeilen. Einige technische Phasen tragen englische Namen.</p></figcaption></figure>

## Löschen

**Zweck:** Dokumente entfernen, die Sie nicht benötigen, etwa Testuploads oder Duplikate.

**Löschen** entfernt das Dokument aus dem Dashboard, nachdem Sie die Warnung **Document will be deleted** bestätigt haben. Sie benötigen die Berechtigung, das Dokument zu löschen. Bereits exportierte oder abgeschlossene Dokumente sowie Dokumente in Verarbeitung (laufend, in einem Workflow, im Neustart) können nicht gelöscht werden.

Beim Löschen wird das Dokument als gelöscht markiert (Soft Delete); wie lange gelöschte Dokumente aufbewahrt werden, steht unter [Dokumentenablauf](../../../administration-and-setup/settings/document-processing/documents-expiry.md). Löschen Sie mehrere Dokumente gleichzeitig und einige können nicht gelöscht werden, nennt eine Meldung die Gründe.

<figure><img src="../../../.gitbook/assets/row-actions-delete-0101-de.png" alt="Warnung vor dem Löschen des Dokuments" width="547"><figcaption><p>Mit „Abbrechen“ bleibt das Dokument erhalten.</p></figcaption></figure>

<a id="bedingte-eintraege"></a>

## Bedingte Einträge

Diese Einträge erscheinen nur in besonderen Situationen.

| Eintrag | Angezeigt, wenn | Wirkung |
| --- | --- | --- |
| **ZugferdPDF herunterladen**, **Peppol BIS Billing herunterladen**, **PDF mit Anmerkungen herunterladen** | Die Bedingungen von **Herunterladen** gelten und das Dokument hat dieses Format. | Speichert die Datei in diesem Format. |
| **Zum Export gehen** | Das Dokument hat ein Exportergebnis mit Adresse. | Öffnet die Exportadresse in einem neuen Browser-Tab. |
| **Export neu starten** | Sie dürfen das Dokument aktualisieren und sein Status ist **Export error** oder es ist als neustartpflichtig markiert. | Startet den Export erneut. |
| **Fehlgeschlagenen Export wiederholen** | Status **Export error**. | Wiederholt den Export nur für die Ziele, die fehlgeschlagen sind. |
| **Zurück zur Validierung** | Sie sind Administrator und die Organisationsoption **Zurück zur Validierung (exportierte Dokumente)** ist an. | Setzt ein exportiertes Dokument zurück in die Validierung. |
| **Wiederherstellen** | Das Dokument ist archiviert und Sie dürfen es aktualisieren. | Stellt das Dokument aus dem Archiv wieder her. |
| **Exportverlauf** | Der Status ist **Export error**, **Finished** oder **Exported**. | Zeigt die Exportversuche des Dokuments. |

Bevor Sie einen Export mehrfach wiederholen, lesen Sie zuerst den Exportfehler; die Ursache liegt meist im Mapping oder im empfangenden System.

## Verwandte Seiten

* [Dashboard](README.md)
* [Dokumentstatus](document-status.md)
* [Dokumentenfluss](document-flow.md)
