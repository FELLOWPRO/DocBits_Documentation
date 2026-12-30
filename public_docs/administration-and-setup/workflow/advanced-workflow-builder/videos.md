---
description: "Fünf kommentierte Kapitel zu Advanced Workflows und Workflow Logs auf Deutsch, mit Untertiteldateien und Transkripten."
---

# Videoanleitung

Erfahren Sie, wie Sie einen Advanced Workflow aufbauen, testen und diagnostizieren. Jedes Kapitel hat eine deutsche Tonspur; die Dauern stehen unten.

Das erste Kapitel stellt Thomas vor und zeigt dann seine Aktionen im echten DocBits-Designer. Die nächsten beiden Kapitel verwenden ebenfalls echte DocBits-Demonstrationsentwürfe. Die Vorschau zur Ausführungssuche zeigt echte Dokumentverarbeitung und Protokollfunktionen mit leeren Ergebnissen. Das Diagnosekapitel verwendet weiterhin gekennzeichnete Lehrdiagramme. Für vollständige Beschreibungen der Steuerelemente verwenden Sie die [Anleitung zu Advanced Workflows](README.md), [Werkzeugleiste & Canvas](toolbar-and-canvas.md), [Knoten](nodes.md), [Variablen](variables.md) und [Validierung & Tests](validation-and-testing.md).

Untertiteldateien stehen im WebVTT-Format unter jedem Video zur Verfügung. Öffnen Sie das ausklappbare Transkript, um die Erklärung zu lesen, ohne das Video abzuspielen.

| Kapitel | Dauer |
| --- | --- |
| [1. Builder und Canvas](#builder-and-canvas) | 3:21 |
| [2. Knoten und Routen](#nodes-and-routes) | 1:55 |
| [3. Variablen, Tests und Aktivierung](#variables-tests-and-activation) | 1:54 |
| [4. Die passende Ausführung finden](#find-the-relevant-execution) | 1:51 |
| [5. Knoten verfolgen und Fehler diagnostizieren](#trace-nodes-and-diagnose) | 1:55 |

## Builder und Canvas {#builder-and-canvas}

Lernen Sie Thomas kennen und folgen Sie seiner Erklärung direkt in der deutschen DocBits-Oberfläche. Verfolgen Sie Workflow Dashboard, Workflow List und License, bevor er eine ungespeicherte Designer-Vorschau öffnet. Sehen Sie zu, wie er einen Entwurf benennt, eine Rechnungsbetragsprüfung und zwei Aktionen konfiguriert, die Karten anordnet, beide Routen verbindet und die Testoptionen mit Dokument und Custom Data prüft. Das Demokonto blockiert die Validierung, weil es kein Advanced Workflow-Abonnement besitzt; der Workflow bleibt ungespeichert und inaktiv.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_canvas-admin/v7/de.mp4" %}

[Video öffnen](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_canvas-admin/v7/de.mp4) · [Untertitel (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_canvas-admin/v7/de.vtt) · [Transkript (Text)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_canvas-admin/v7/de.txt) · 3:21

| In diesem Video | Start |
| --- | --- |
| Administrator kennenlernen | [0:00](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_canvas-admin/v7/de.mp4#t=0) |
| Workflow-Zugang prüfen | [0:08](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_canvas-admin/v7/de.mp4#t=8) |
| Workflow benennen | [0:33](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_canvas-admin/v7/de.mp4#t=33) |
| Betragsprüfung einrichten | [0:46](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_canvas-admin/v7/de.mp4#t=46) |
| Aktion Approval hinzufügen | [1:08](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_canvas-admin/v7/de.mp4#t=68) |
| Aktion Standard hinzufügen | [1:28](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_canvas-admin/v7/de.mp4#t=88) |
| Karten anordnen | [1:49](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_canvas-admin/v7/de.mp4#t=109) |
| Routen verbinden | [2:02](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_canvas-admin/v7/de.mp4#t=122) |
| Testfälle vorbereiten | [2:27](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_canvas-admin/v7/de.mp4#t=147) |
| Validieren, speichern und aktivieren | [2:53](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_canvas-admin/v7/de.mp4#t=173) |

<details>
<summary>Transkript</summary>

**Administrator kennenlernen**

Ich kümmere mich hier um DocBits. Lassen Sie mich zeigen, wie ich eine Rechnungsprüfung aufbaue und ihre beiden Routen verbinde.

**Workflow-Zugang prüfen**

Ich beginne im Workflow Dashboard und öffne die Workflow List. Dann prüfe ich License. Workflow und Advanced Workflow benötigen beide einen aktiven Zugang. Sind diese freigeschaltet, bietet New Workflow auch Advanced Workflow an. Dieses Dokumentationskonto hat kein aktives Workflow-Abonnement, deshalb geht das Video mit einer ungespeicherten Designer-Vorschau weiter.

**Workflow benennen**

Ich arbeite im echten DocBits-Designer. Zuerst gebe ich diesem Entwurf einen klaren Namen. Wir prüfen einen Rechnungsbetrag und verwenden dann zwei einfache Aktionen, um die möglichen Routen zu zeigen. Diese Demonstration bleibt ungespeichert.

**Betragsprüfung einrichten**

Ich öffne Add und wähle And. Unter Document Field wähle ich die Docfield-Bedingung. Ich setze das Feld auf total amount. Dann wähle ich Greater Than. Und gebe eintausend ein. Verwenden Sie Ihren eigenen Dokumentfeldschlüssel. Genau eintausend besteht diesen Vergleich nicht.

**Aktion Approval hinzufügen**

Jetzt füge ich eine Then-Karte aus Document Field hinzu. Die Aktion setzt ein Dokumentfeld. Ich verwende den Demonstrationsschlüssel approval_route und gebe Approval ein. Das kennzeichnet die Route. Ein echter Freigabeprozess benötigt eigene Geschäftsaktionen.

**Aktion Standard hinzufügen**

Ich füge eine zweite Then-Karte mit derselben Aktion hinzu. Die Aktion setzt ein Dokumentfeld. Ich verwende den Demonstrationsschlüssel approval_route. Diesmal erhält das Demonstrationsfeld den Wert Standard. Beide Karten sind konfiguriert. Sie brauchen noch Verbindungen, die festlegen, welche Aktion ausgeführt wird.

**Karten anordnen**

Ich ziehe die Karten in eine lesbare Anordnung. Die beiden Aktionen kommen nach rechts. Die Bedingung sitzt in der Mitte, Start links. Verschieben der Karten ändert ihre Position. Es erstellt keine Verbindung.

**Routen verbinden**

Ich ziehe vom Ausgang von Start zum Eingang der Bedingung. Die Erfolgsroute führt über eine blaue Verbindung zu Approval. Die orange Route für eine nicht erfüllte Bedingung führt zu Standard. Der rote Fehlerausgang ist ein eigener Ausgang für Auswertungsfehler. Hier bleibt er unverbunden. Legen Sie für einen produktiven Workflow fest, wie Sie diese Fehler behandeln.

**Testfälle vorbereiten**

Die Schaltfläche Test in der Werkzeugleiste öffnet Select Test Document. Ich kann ein Demonstrationsdokument auswählen oder vollständige Custom Data vorbereiten. Testen Sie Beträge über, unter und genau bei eintausend. Prüfen Sie auch einen fehlenden Betrag. Dieses Konto hat kein Advanced Workflow-Abonnement. Ich zeige die Testvorbereitung, kein ausgeführtes Ergebnis.

**Validieren, speichern und aktivieren**

Ich suche Validate, um Verbindungen und Karteneinstellungen zu prüfen. Dieses Konto blockiert die Validierung, weil das Abonnement nicht verfügbar ist. In einem freigeschalteten Konto würde ich ausdrücklich auf dem Server speichern. Danach prüfe ich die Aktivierung getrennt. Der Schalter ist vor dem ersten Speichern deaktiviert. Der automatische Entwurfsindikator bezieht sich auf eine lokale Browserkopie. Er bedeutet nicht, dass dieser Workflow gespeichert oder aktiviert ist.

</details>

## Knoten und Routen {#nodes-and-routes}

Folgen Sie einem verbundenen Demonstrationsentwurf im echten DocBits-Designer. Sehen Sie Erfolgs-, Falschbedingungs- und Fehlerrouten und verbinden Sie dann zwei Quellknoten mit Wait ALL, Wait ANY und OR. Die Beispielaktionen schreiben Demonstrationswerte, um die Routen zu kennzeichnen.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_logic/v2/de.mp4" %}

[Video öffnen](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_logic/v2/de.mp4) · [Untertitel (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_logic/v2/de.vtt) · 1:55

<details>
<summary>Transkript (Deutsch)</summary>

Start ist der manuelle Einstieg. When definiert einen Ereignisauslöser. Beide akzeptieren keine eingehenden Verbindungen. And prüft eine Bedingung. Then führt eine Aktion aus. Beide Builder nutzen denselben Kartenkatalog. Notes erklären den Entwurf, ohne ihn auszuführen.

Ziehen Sie einen Ausgang zum nächsten Eingang. Im Designer bedeutet Blau Erfolg, Orange eine falsche Bedingung und Rot einen Fehler. And hat drei Ergebnisse. Then hat Erfolg und Fehler. Ausführungsansichten zeigen Erfolg in Grün.

Prüfen Sie, ob eine Rechnung einen Schwellenwert überschreitet. Verbinden Sie Blau mit der Freigabe, Orange mit der normalen Verarbeitung und Rot mit der Fehlerbehandlung. Eine falsche Bedingung kann über ihre verbundene Route weiterlaufen. Sie stoppt nicht jeden Zweig.

Wait ALL führt Zweige zusammen. Jede Quelle muss eine Route genommen haben, die mit dem Kontrollknoten verbunden ist. Verbinden Sie beide erforderlichen Prüfungen und die nächste Aktion. Eine nicht gewählte Route kann kein erforderliches Ergebnis liefern.

Wait ANY und OR führen Zweige zusammen, wenn mindestens eine Quelle eine verbundene Route genommen hat. OR benötigt zwei verschiedene Quellknoten. Diese Kontrollknoten erzeugen weder exklusive Auswahlmöglichkeiten noch brechen sie andere Aktionen ab. Testen Sie das vollständige Diagramm.

Halten Sie Verarbeitungsknoten von einem Einstieg aus erreichbar. Vermeiden Sie Zyklen und eingehende Verbindungen an Einstiegsknoten. Fügen Sie eine Then-Aktion hinzu. Validieren Sie geänderte Routen. Importierte Delay-Knoten benötigen eine positive Dauer. Das aktuelle Add-Menü bietet Delay nicht an.

</details>

## Variablen, Tests und Aktivierung {#variables-tests-and-activation}

Folgen Sie dem verbundenen Rechnungsworkflow im echten DocBits-Designer. Öffnen Sie Variables, vergleichen Sie die Typen und das Formular für die Dokumentreferenz, suchen Sie Validate, bereiten Sie Tests mit Dokument oder Custom Data vor und erkennen Sie Save und die Aktivierung. Die Testszenen zeigen eine Beispiel-Eingabekonfiguration; sie zeigen kein ausgeführtes Ergebnis.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_testing/v3/de.mp4" %}

[Video öffnen](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_testing/v3/de.mp4) · [Untertitel (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_testing/v3/de.vtt) · 1:54

<details>
<summary>Transkript (Deutsch)</summary>

Öffnen Sie Variables über das Symbol mit den geschweiften Klammern. Wählen Sie Text, Number, Yes or No oder Document. Die Suche findet Variablennamen. Eine Document-Variable speichert eine Referenz, die eine eigene Workflow-Aktion setzt. Dieses Formular nimmt keine Dokumentwerte an.

Wählen Sie einen eindeutigen Namen, Typ und Anfangswert. Anlegen, Bearbeiten und Löschen von Variablen werden sofort für die Organisation gespeichert. Andere Workflows können diese Werte teilen. Speichern oder Verwerfen des Canvas kann Variablenänderungen nicht rückgängig machen.

Wählen Sie Validate. Prüfen Sie Fehler und Warnungen über dem Canvas. Klicken Sie auf eine Meldung, um ihren Knoten zu fokussieren. Prüfen Sie Aktionen, Einstiegsverbindungen, Anschlüsse, Zyklen und Zusammenführungen. Strukturelle Validierung beweist nicht, dass Laufzeitdaten korrekt sind.

Die Wiedergabeschaltfläche in der Werkzeugleiste öffnet Select Test Document. Wählen Sie ein Dokument, Custom Data oder Test Without Document für unabhängige Karten. Start Play führt direkt aus. Tests verwenden den aktuellen Canvas einschließlich ungespeicherter Änderungen und simulieren destruktive Aktionen.

Bereiten Sie getrennte Tests über, unter und genau bei eintausend sowie mit fehlenden Daten vor. Prüfen Sie nach dem Lauf Knotenmeldungen und Laufzeiten: Grün Erfolg, Orange falsch, Rot Fehler, Grau übersprungen. Testen Sie Korrekturen erneut; verwenden Sie Test Manager für wiederholbare Szenarien.

Auto-Save bewahrt nach Änderungen etwa alle dreißig Sekunden einen lokalen Browserentwurf auf. Speichern Sie ausdrücklich auf dem Server. Der Aktivierungsschalter ist vor dem ersten Speichern nicht verfügbar. Prüfen Sie den aktivierten Zustand in der Workflow List, bevor Sie eine automatische Ausführung erwarten.

</details>

## Die passende Ausführung finden {#find-the-relevant-execution}

{% hint style="info" %}
Vorschau zu Testzwecken: echte DocBits-Dokumentaktionen, Document Flow, Schrittzeiten, leere Workflow Logs sowie Status- und Datumsfilter. Das Demonstrationsdokument hat keine gespeicherte Advanced Workflow-Ausführung. Ausführungszeilen, Paginierung und Knotendiagnose sind in dieser Vorschau nicht enthalten.
{% endhint %}

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflow_logs_search/v3/de.mp4" %}

[Video öffnen](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflow_logs_search/v3/de.mp4) · [Untertitel (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflow_logs_search/v3/de.vtt) · 1:51

<details>
<summary>Transkript (Deutsch)</summary>

**Beim Dokument beginnen**

Öffnen Sie im Dokument-Dashboard das Menü Actions und wählen Sie Document flow. Die echte Verarbeitungshistorie zeigt Import und OCR. Öffnen Sie einen Schritt, um Warte- und Verarbeitungszeit zu prüfen. Diese Verarbeitungsschritte sind von Advanced Workflow-Knoten getrennt.

**Die echten Protokollzähler lesen**

Hier sind die Workflow Logs für dasselbe Dokument. Blau ist die Gesamtzahl, Rot die Fehler, Gelb die fehlgeschlagenen Bedingungen und Grün die Erfolge. Für dieses Demonstrationsdokument sind keine Workflow-Ausführungen aufgezeichnet. Deshalb zeigen alle vier Zähler null.

**Die Ausführungsspalten prüfen**

Die Tabelle hat Spalten für Workflow-Name, Erstellungszeit, Laufzeit und Ergebnis. Unterscheiden Sie wiederholte Läufe am Zeitstempel. Diese Vorschau enthält keine Ausführungszeile zum Öffnen. Eine leere Liste allein beweist keinen Ausführungsfehler.

**Die Statusfilter öffnen**

Das Filtersymbol öffnet das tatsächliche Filtermenü. Wählen Sie die Sortierung nach Name oder Erstellungszeit und aufsteigende oder absteigende Reihenfolge. Der Status bietet Erfolg, fehlgeschlagene Bedingung und Fehler. Die hier gezeigte Oberfläche ist der echte DocBits-Bildschirm.

**Zeitraum wählen und Filter zurücksetzen**

Nutzen Sie die Felder Start und Ende oder den Kalender, um einen Zeitraum zu wählen. Datumsangaben verwenden Jahr, Monat und Tag. Apply fordert die Ergebnisse an. Clear filters setzt die Auswahl zurück. Leeren Sie die Suche getrennt. Die Monatsnamen im Kalender bleiben in dieser Version englisch.

**Vorschau: Eine gespeicherte Ausführung fehlt noch**

Diese Vorschau ermöglicht Ihnen, Dokumentnavigation, Verarbeitungsdetails und Protokollfunktionen zu prüfen. Eine gespeicherte Advanced Workflow-Ausführung fehlt weiterhin, um tatsächliche Zeilen, Paginierung, Routen und Knotenmeldungen zu zeigen. Diese Ergebnisse werden in diesem Video nicht simuliert.

</details>

## Knoten verfolgen und Fehler diagnostizieren {#trace-nodes-and-diagnose}

Klappen Sie eine Advanced-Ausführung auf, wählen Sie Knoten aus, unterscheiden Sie falsche Bedingungen, Fehler und übersprungene Knoten, prüfen Sie Ergebnisse von Zusammenführungen und korrigieren, testen und verifizieren Sie dann den Workflow.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflow_logs_diagnosis/v1/de.mp4" %}

[Video öffnen](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflow_logs_diagnosis/v1/de.mp4) · [Untertitel (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflow_logs_diagnosis/v1/de.vtt) · 1:55

<details>
<summary>Transkript (Deutsch)</summary>

Klappen Sie die Workflow-Zeile auf. Eine Advanced-Ausführung zeigt links ihr Diagramm und rechts die Meldungen. Standard Workflows zeigen eine Kartenfolge. Die vorhandenen Ausführungsdaten beschreiben diesen Lauf, der vom heutigen Designer abweichen kann.

Verschieben oder zoomen Sie das Diagramm, dann klicken Sie einen Knoten an. Card Logs zeigt seine Meldungen. Kontrollknoten, einschließlich Wait ALL und Wait ANY, können Meldungen auf Knotenebene zeigen. Lesen Sie die Meldung zusammen mit dem gewählten Knoten und dem Ausführungszeitstempel.

Grün bedeutet Erfolg, Orange eine falsche Bedingung, Rot einen Fehler und Grau übersprungen. Ein übersprungener Knoten wurde nicht ausgeführt. Prüfen Sie, ob ein anderer Zweig gewählt wurde oder ein erforderlicher Eingang der Zusammenführung fehlte, bevor Sie diesen Knoten ändern.

Verfolgen Sie die tatsächliche Route vom Einstieg aus. Prüfen Sie bei einer falschen Betragsprüfung Orange. Lesen Sie bei einem Fehler die Meldung und prüfen Sie Rot. Eine Fehlerbehandlung kann erfolgreich sein, während die Gesamtausführung weiterhin den ursprünglichen Fehler meldet.

Prüfen Sie bei Wait ALL jede Quelle und jedes verbundene Ergebnis. Suchen Sie bei ANY oder OR eine passende Quelle. Zwei Anschlüsse aus einer Quelle sind keine unabhängigen Freigaben. Ein oranges Bedingungsergebnis kann beabsichtigt sein.

Notieren Sie Workflow-Name, Dokumentreferenz, Zeitstempel, Knoten und die genaue Meldung. Korrigieren Sie Konfiguration oder Daten und testen Sie dann ein wiederholbares Szenario. Speichern Sie und prüfen Sie die Aktivierung. Vergleichen Sie eine neue Ausführung mit dem alten Lauf. Frühere Protokolle beschreiben weiterhin das frühere Verhalten.

</details>

Weiter mit der [Anleitung zu Advanced Workflows](README.md) oder den [Workflow Logs](../workflow-logs.md).
