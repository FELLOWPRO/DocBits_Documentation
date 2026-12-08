# Auto Accounting testen

Auto Accounting benötigt ein aktiviertes Modul, buchhalterische Stammdaten und eine Rechnung mit verwertbaren Beträgen oder Positionen. Dieser Leitfaden trennt die Einstellungen, die Sie vor dem Öffnen einer Rechnung prüfen können, von den Prüfungen, die eine eingerichtete LN- oder M3-Anbindung erfordern.

## Einstellungen des Moduls prüfen

1. Öffnen Sie **Einstellungen → Module → Bestellung & Finanzen** (Seitenleistengruppe **Dokumentenverarbeitung**) und klappen Sie die Karte **Auto Accounting** auf. Jede Änderung auf dieser Seite wird sofort gespeichert.
2. Wählen Sie den **Typ** Ihres angebundenen Systems (**LN** oder **M3**). Schalten Sie **Auto Accounting** erst ein, wenn die erforderlichen Stammdaten und die Anbindung bereit sind.
3. Wählen Sie im eingeschalteten Zustand die Liste **Konten** und die zu Ihrem System passenden Dimensionslisten. Bei LN sind die sichtbaren Felder **Abmessungsbereich Dropdown** und **Dimension List Name**. Bei M3 sind es **Abmessungsbereich Dropdown**, **Allgemeines Dropdown** und **PO Kontoliste Name**. Nutzen Sie **Kontierungszeilen bei Änderung der Steuerdaten löschen** nur, wenn Benutzer gefragt werden sollen, ob die vorhandenen Kontierungszeilen entfernt werden, sobald sich Nettobetrag, Steuercode oder Steuerland einer Steuerzeile ändern.

<figure><img src="../../../../.gitbook/assets/testing-auto-accounting-off-de-20261010.png" alt="Deutsche Modul-Einstellungen Bestellung & Finanzen mit ausgeschaltetem Auto accounting und Typ LN"><figcaption><p>Auto accounting ist in der deutschen Sandbox-Testorganisation ausgeschaltet.</p></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/modules-auto-accounting-m3-20261207-de.png" alt="Die Karte Auto Accounting mit eingeschaltetem Schalter und Typ M3, mit den Listen Konten, Abmessungsbereich Dropdown, Allgemeines Dropdown und PO Kontoliste Name sowie dem Schalter Kontierungszeilen bei Änderung der Steuerdaten löschen."><figcaption><p>Die Felder, wenn Auto Accounting eingeschaltet und der Typ M3 ist.</p></figcaption></figure>

## Test mit einer eingerichteten Rechnung

Verwenden Sie eine Rechnung, deren Positionen und buchhalterische Stammdaten verfügbar sind. Öffnen Sie sie im Validierungsbildschirm und wählen Sie **Auto Accounting**. Fehlt die Aktion, prüfen Sie die Moduleinstellung und ob diese Rechnung dafür infrage kommt. Validieren Sie die Rechnung vor der Navigation; die Anwendung speichert und validiert, sobald die Aktion ausgewählt wird.

Prüfen Sie auf dem Buchhaltungsbildschirm Folgendes mit Ihren eigenen LN- oder M3-Daten:

1. Führen Sie, wenn verfügbar, **Validate Setup** aus und beheben Sie fehlende Konto- oder Dimensionskonfiguration, bevor Sie fortfahren. Ein grünes Ergebnis beschreibt nur die Prüfungen in Ihrer Umgebung.
2. Prüfen Sie, ob die Rechnung über den **Gesamtbetrag** oder über **einzelne Positionen** zugeordnet werden soll. Vergleichen Sie die Buchhaltungsbeträge mit der ursprünglichen Rechnung.
3. Wenn Sie einen Betrag aufteilen, wählen Sie für jede Aufteilungszeile das gewünschte Konto. Geben Sie Beträge oder Prozentsätze ein und prüfen Sie, dass die verteilten Werte den übergeordneten Betrag ergeben. Fügen Sie eine Zeile hinzu oder entfernen Sie eine nur, wenn nötig.
4. Prüfen Sie einen etwaigen **Unsettled amount** oder eine Validierungswarnung und korrigieren Sie diese vor dem Speichern oder Exportieren. Bestätigen Sie das Ergebnis separat im angebundenen System.

### Mit Positionen arbeiten

Jede Position auf dem Buchhaltungsbildschirm hat in ihrer Aktionsspalte eine Schaltfläche **Entfernen**, sodass sich eine Hauptposition aus der Buchung nehmen lässt und nicht nur die Aufteilungszeilen darunter. Das Entfernen einer Zeile berechnet die Summen sofort neu – prüfen Sie danach den **Unsettled amount** und stellen Sie sicher, dass er weiterhin zur Rechnung passt.

Zeilen, die Sie hinzufügen, werden nach der Zeile nummeriert, zu der sie gehören: Eine unter Position 1 hinzugefügte Zeile wird zu **1.1**, die nächste zu **1.2**. Die Nummerierung zeigt auf einen Blick, welche Aufteilungszeilen zu welcher Position gehören, wenn eine Position auf mehrere Konten verteilt ist.

### Eine optionale Dimension leeren

Eine Dimension, die Sie ausgefüllt haben, lässt sich wieder leeren: Öffnen Sie die Dimension und verwenden Sie ihr Löschsymbol. Das funktioniert nur für **optionale** Dimensionen. Eine Dimension, die für Ihre Konfiguration verpflichtend oder schreibgeschützt ist, behält ihren Wert und bietet kein Löschsymbol – tragen Sie stattdessen den richtigen Wert ein, statt sie leeren zu wollen.

Die Sandbox-Testorganisation, die für die obigen Screenshots verwendet wurde, hat keine konfigurierten Konto- und Dimensionslisten und keine Rechnungspositionen für diesen Ablauf. Der Buchhaltungsbildschirm, das Aufteilen, die oben beschriebenen Bedienelemente für Positionen und Dimensionen sowie der Export wurden daher **hier nicht abgebildet**. Verwenden Sie die Einstellungs-Screenshots nicht als Nachweis, dass die Verbuchung oder der Export erfolgreich war.

Für die systemspezifische Einrichtung fahren Sie mit dem [LN-Leitfaden](ln.md) oder dem [M3-Leitfaden](m3.md) fort.
