# Dashboard

## Übersicht

Mit den Dashboard-Einstellungen steuern Administratoren, wie sich das DocBits-Dashboard für die Organisation verhält: wann Filter zurückgesetzt werden, wer Dokumente zuweisen oder neu starten darf, welche Statusfilter angeboten werden und wie lange gelieferte Bestellungen sichtbar bleiben. Änderungen wirken sich auf alle Benutzer der Organisation aus. Stimmen Sie sie daher mit den Personen ab, die täglich mit dem Dashboard arbeiten.

<figure><img src="../../../../.gitbook/assets/settings-dashboard-general-20261208-de.png" alt="Dashboard-Einstellungen mit dem Abschnitt Allgemein, den Schaltern zum Zurücksetzen der Filter, der automatischen Aktualisierung, dem Datenexport und dem Exportverlauf"><figcaption><p>Der Schalter Dashboard-Daten exportieren befindet sich unter Allgemein. Darunter finden Sie den Exportverlauf.</p></figcaption></figure>

## Zugriff auf die Dashboard-Einstellungen

Um auf die Dashboard-Einstellungen zuzugreifen, navigieren Sie zu:\
**Einstellungen → System & Administration → Dashboard**

Klappen Sie einen Abschnitt auf, um seine Steuerelemente zu prüfen. Einstellungen werden gespeichert, sobald Sie einen Schalter, eine Auswahl oder einen Zahlenwert ändern; **Übernehmen** speichert die benutzerdefinierte Statusauswahl.

## **Allgemein**

* **Filter zurücksetzen**: Drei Schalter (**Nach dem Hochladen von Dokumenten**, **Nach dem Neustart von Dokumenten**, **Nach dem Export von Dokumenten**) bestimmen, wann die Filter gelöscht werden, die ein Benutzer im Dashboard gesetzt hat. Alle drei sind standardmäßig aus, sodass Filter so bleiben, wie der Benutzer sie verlassen hat. Schalten Sie einen ein, wenn Benutzer nach diesem Schritt wieder die vollständige Liste sehen sollen.
* **Dashboard-Daten**:
  * **Dashboard bei Dokumentaktualisierungen automatisch aktualisieren**: Ein Schalter, der steuert, ob das Dashboard seine Daten automatisch neu lädt, wenn Dokumente aktualisiert werden. Ist er eingeschaltet, werden Änderungen an Dokumenten, zum Beispiel eine Statusänderung durch einen anderen Benutzer, automatisch übernommen, sodass die Liste immer den aktuellen Stand zeigt, ohne dass manuell aktualisiert werden muss.
  * **Dashboard-Daten exportieren**: Diese Funktion fügt der Dashboard-Toolbar einen neuen **Export**-Button hinzu, mit dem Sie die aktuelle Dashboard-Ansicht als **.csv**- oder **.xlsx**-Datei exportieren können. Eine Schritt-für-Schritt-Anleitung finden Sie unter [Dashboard-Daten exportieren](../../document-processing/module/export-dashboard-data.md).

## **Exportverlauf**

Im **Exportverlauf** sehen Sie eine Tabelle, die alle vergangenen Exporte zusammen mit wichtigen Informationen zu jeder Anfrage auflistet.

<figure><img src="../../../../.gitbook/assets/core-6845-export-history-compact-de.png" alt="Der Exportverlauf mit kompakten Zeilen und einzeiligen Filter-Chips; E-Mail-Adressen und Organisations-IDs sind maskiert"><figcaption><p>Kompakte Zeilen im Exportverlauf mit Filter-Chips und +N-Zählern für weitere Filter. E-Mail-Adressen sind ausgeblendet.</p></figcaption></figure>

Die folgenden Details sind enthalten:

* **E-Mail**: Die für den Export erfasste Empfänger-E-Mail-Adresse.
* **Status**: Der aktuelle Status des Exports (Ausstehend, Abgeschlossen oder Fehlgeschlagen).
* **Angefordert am**: Das Datum und die Uhrzeit, zu der der Export initiiert wurde.
* **Abgeschlossen am**: Das Datum und die Uhrzeit, zu der der Export abgeschlossen wurde.
* **Format**: Das für den Export verwendete Dateiformat (CSV, XLSX).
* **Verwendete Filter**: Bis zu drei aktive Filter erscheinen als Chips in einer Zeile. Wurden mehr Filter angewendet, zeigt ein **+N**-Chip, wie viele weitere es sind. Zeigen Sie auf die Filterzelle, um die vollständige Liste in einem Tooltip zu sehen. Filter mit dem Wert **None** werden nicht angezeigt.

{% hint style="info" %}
Um Dashboard-Daten zu exportieren, muss die Option **Dashboard-Daten exportieren** im Abschnitt [Allgemein](./#allgemein) aktiviert sein.
{% endhint %}

## **Aktion**

* **Zuweisen an**: Legt fest, wer Dokumente zuweisen darf. Standard ist **Nur für Admin**.
  * **Nur für Admin**: Nur Admin-Benutzer können Dokumente zuweisen, unabhängig von den Berechtigungen, die nicht-Admin-Benutzern gewährt wurden.
  * **Alle Benutzer**: Alle Benutzer, die die erforderlichen [Berechtigungen](../groups-users-and-permissions/groups-and-permissions/activating-permissions.md) erhalten haben, können Dokumente zuweisen.
* **Neustart**: Legt fest, wer Dokumente neu starten darf. Standard ist **Nur Admin und Zuweisung**.
  * **Nur für Admin**: Nur Benutzer mit Administratorrechten können Dokumente neu starten, unabhängig von den Berechtigungen, die nicht-Admin-Benutzern gewährt wurden.
  * **Nur Admin und Zuweisung**: Nur Benutzer mit Administratorrechten und der zugewiesene Benutzer können das Dokument neu starten.
  * **Alle Benutzer**: Alle Benutzer, die die erforderlichen [Berechtigungen](../groups-users-and-permissions/groups-and-permissions/activating-permissions.md) erhalten haben, können Dokumente neu starten.
  * Was ein Neustart verwirft und wann der Eintrag angeboten wird, steht unter [Zeilenaktionen](../../../../end-user-and-partner-section/end-user-section/dashboard/row-actions.md#neustart).

* **Ausstehender Eingabezugriff (Tage)**: Legt fest, wie viele Tage eine Person, die im Aktivitätsprotokoll um eine Eingabe gebeten wurde, das Dokument schreibgeschützt öffnen kann; danach funktioniert der Link nicht mehr. Standard sind 14 Tage, und der Zugriff endet auch, sobald das Dokument weitergeht. Siehe [Pending Input](../../../../end-user-and-partner-section/end-user-section/pending-input.md).
* **Zurück zur Validierung (exportierte Dokumente)**: Ein Schalter, der erlaubt, exportierte Dokumente zur Validierung zurückzusenden, zum Beispiel um nach dem Export einen Wert zu korrigieren. Er ist standardmäßig aus.
* **Abgeschlossene Dokumente sperren**: Der Hilfetext erklärt, dass fertige Dokumente nach dem Sperren nur noch archiviert oder auf einen Fehlerstatus gesetzt werden können. Workflows, die nach dem Export weiterlaufen müssen, verwenden den Status **Exportiert**.
* **Fehlgeschlagene Exporte bis zur Wiederholung als Fehler behalten**: Behält bei einer inaktiven Exportkonfiguration, die von einem Workflow gestartet wurde, den **Exportfehler** bei, bis diese Konfiguration wieder erfolgreich exportiert. Ein bloßer Neustart des Exports hebt den Fehler nicht auf, wie im Hilfetext des Steuerelements erläutert.

<figure><img src="../../../../.gitbook/assets/settings-dashboard-actions-20261208-de.png" alt="Abschnitt Aktion mit Zuweisen an, Neustart, Zurück zur Validierung, Abgeschlossene Dokumente sperren und der Einstellung für fehlgeschlagene Exporte"><figcaption><p>Im Abschnitt Aktion legen Sie fest, wer zuweisen und neu starten kann und was mit exportierten oder abgeschlossenen Dokumenten passieren darf.</p></figcaption></figure>

## **Filter**

Der **Statusfilter-Stil** steuert, welche Statusfilter das Dashboard anbietet: **Alle**, **Statisch** (eine kürzere, vordefinierte Liste) oder **Benutzerdefiniert** (die Status, die Sie auswählen und mit **Übernehmen** speichern). Die Schritte sind auf der Seite [Dashboard-Statusfilter](status-filter.md) beschrieben.

<figure><img src="../../../../.gitbook/assets/settings-dashboard-filters-20261208-de.png" alt="Abschnitt Filter der Dashboard-Einstellungen mit dem Auswahlfeld Statusfilter-Stil"><figcaption><p>Über Statusfilter-Stil legen Sie fest, welche Status im Dashboard als Filter angeboten werden.</p></figcaption></figure>

## Versand-Dashboard

* **Delivered Orders Visibility** (Sichtbarkeit gelieferter Bestellungen): Die Anzahl der Tage, die gelieferte Bestellungen im Versand-Dashboard sichtbar bleiben. Geben Sie eine ganze Zahl von Tagen ein. Diese Einstellung ist nur relevant, wenn Ihre Organisation das Versand-Dashboard verwendet.

<figure><img src="../../../../.gitbook/assets/settings-dashboard-shipping-20261208-de.png" alt="Versand-Dashboard mit der Einstellung Delivered Orders Visibility in Tagen"><figcaption><p>In Delivered Orders Visibility legen Sie fest, wie viele Tage gelieferte Bestellungen sichtbar bleiben.</p></figcaption></figure>
