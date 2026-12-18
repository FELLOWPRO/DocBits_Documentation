---
description: DocBits Workflow Engine
---

# Workflow

<figure><img src="../../.gitbook/assets/Bildschirmfoto 2024-03-12 um 19.42.57.png" alt="Empty workflow builder with a Workflow name field, Add Card slots under When, And and Then, and a Save button"><figcaption></figcaption></figure>

## DocBits Workflow Engine: Vereinfachung der Prozessautomatisierung

### Workflows verstehen und vorbereiten <a href="#workflow-orientation" id="workflow-orientation"></a>

Die Anleitung zeigt das echte DocBits-Testkonto: acht Workflow-Ausführungen im Dashboard, zwei gespeicherte Workflows mit Ausführungsreihenfolge 100/200 und 3 bestandene Testszenarien. Außerdem erklärt sie Standard- und Advanced-Workflows, Lizenzen, Vorlagen und das Card SDK.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-orientation-admin/v1/de.mp4" %}

[Mit Untertiteln ansehen](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-orientation-admin/v1/de.html) · [Video öffnen](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-orientation-admin/v1/de.mp4) · [Untertitel (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-orientation-admin/v1/de.vtt) · [Transkript](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-orientation-admin/v1/de.txt) · 3:11

<details>

<summary>Kapitel und Transkript</summary>

| Kapitel | Start |
| --- | --- |
| Den Administrator kennenlernen | [0:00](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-orientation-admin/v1/de.mp4#t=0.000) |
| Organisation und Zugriff | [0:02](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-orientation-admin/v1/de.mp4#t=2.375) |
| Dashboard und Filter | [0:14](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-orientation-admin/v1/de.mp4#t=14.750) |
| Workflow-Liste | [0:49](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-orientation-admin/v1/de.mp4#t=49.583) |
| Ausführungsreihenfolge | [1:04](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-orientation-admin/v1/de.mp4#t=64.042) |
| Standard Workflow | [1:22](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-orientation-admin/v1/de.mp4#t=82.667) |
| Advanced Workflow | [1:36](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-orientation-admin/v1/de.mp4#t=96.083) |
| Lizenzen | [1:53](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-orientation-admin/v1/de.mp4#t=113.333) |
| Vorlagen | [2:11](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-orientation-admin/v1/de.mp4#t=131.042) |
| Test Manager | [2:24](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-orientation-admin/v1/de.mp4#t=144.250) |
| Card SDK | [2:39](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-orientation-admin/v1/de.mp4#t=159.875) |
| Vorbereitung prüfen | [2:55](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-orientation-admin/v1/de.mp4#t=175.042) |

**Den Administrator kennenlernen**

Ich kümmere mich hier um DocBits.

**Organisation und Zugriff**

Gut, ich prüfe zuerst oben die Organisation. Die Workflow-Einstellungen gelten für die ausgewählte Organisation. Für diese Anleitung verwende ich unser Dokumentations-Testkonto.

**Dashboard und Filter**

Das Workflow-Dashboard gibt mir den Überblick. Für diese Übersicht habe ich zwei Trainingsworkflows achtmal manuell mit einer Beispielrechnung ausgeführt. Hier stehen acht Gesamtläufe und sechs erfolgreiche Läufe. Bei zwei Läufen war die Betragsbedingung nicht erfüllt. Die Erfolgsquote zählt auch diese korrekt beendeten Prüfungen. Ich filtere nach Workflownamen und kontrolliere den Zeitraum. So ändern sich Kennzahlen und Diagramm. Rechts wechsle ich zwischen gespeicherten Workflows und Testszenarien. Test-Manager-Läufe zählen separat.

**Workflow-Liste**

In der Workflow-Liste verwalte ich einzelne Workflows. Ich prüfe Name, Typ (Standard oder Advanced), Ausführungsreihenfolge, Auslöser und verfügbare Aktionen. Über die Suche finde ich bestehende Workflows, bevor ich einen weiteren anlege.

**Ausführungsreihenfolge**

Die Ausführungsreihenfolge ist wichtig, wenn mehrere Workflows dasselbe Dokument bearbeiten. Ich prüfe, welcher zuerst laufen soll und welche Daten der nächste benötigt. Hier steht die Rechnungsprüfung auf hundert und die weitere Prüfung auf zweihundert. Kleinere Werte laufen zuerst.

**Standard Workflow**

Für eine lineare Regel verwende ich Standard Workflow. **When** legt den Auslöser fest, **And** ergänzt Bedingungen, **Then** führt Aktionen aus. Die Kartenbibliothek enthält die verfügbaren Bausteine.

**Advanced Workflow**

Für alternative Wege verwende ich Advanced Workflow. Diese Designer-Vorschau zeigt Start und ausdrückliche Verbindungen. Erfolg, eine nicht erfüllte Bedingung und ein Fehler können unterschiedliche Wege nehmen. Die Kartenposition bestimmt keine Ausführungsreihenfolge.

**Lizenzen**

Unter License prüfe ich das grundlegende Workflow-Modul und Advanced Workflow getrennt. Hier sind beide inaktiv. Der Plandialog zeigt die verfügbaren Abonnements. Ich schließe diese Ansicht ohne Änderung. Eine Designer-Vorschau ist keine aktive Workflow-Engine.

**Vorlagen**

Vorlagen helfen mir, einen Ausgangspunkt wiederzuverwenden. Ich öffne die Vorlagenbibliothek und die Option für Standardvorlagen. Felder, Empfänger und Aktionen prüfe ich trotzdem für meinen eigenen Prozess.

**Test Manager**

Der Test Manager enthält gespeicherte Testszenarien für Standard und Advanced Workflows. Nach der Konfiguration ergänze ich passende Eingaben und erwartete Ergebnisse. Mit Run All Tests prüfe ich Änderungen gegen diese Szenarien.

**Card SDK**

Das Card SDK ist für eigene Erweiterungen gedacht. Entwickler können eine Vorlage verwenden, ein Paket hochladen oder aus GitHub importieren. Für die normale Administration beginne ich mit der vorhandenen Kartenbibliothek.

**Vorbereitung prüfen**

Vor dem Aufbau prüfe ich Organisation, Zugriff, benötigte Lizenz, Dokumentfelder und gewünschtes Ergebnis. Ich entscheide, ob eine lineare Regel genügt. Im nächsten Video zeigen wir, wie Sie einen Standard Workflow Schritt für Schritt aufbauen.

</details>

### Einführung

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-terms/v1/de.mp4" %}

**Video:** Workflow-Begriffe: was ist was · 1:36 · [Untertitel (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-terms/v1/de.vtt)

<details>

<summary>Transkript</summary>

**Die Begriffe in den Videos** · [0:00](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-terms/v1/de.mp4#t=0.25)

In den Videos kommen einige Begriffe immer wieder vor. Hier erfahren Sie, was sie bedeuten.

**Standard und Advanced** · [0:06](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-terms/v1/de.mp4#t=6.616)

Ein Workflow ist eine Reihe von Regeln für Dokumente. Es gibt zwei Arten.

**Standard: eine feste Liste** · [0:12](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-terms/v1/de.mp4#t=12.816)

Ein Standard-Workflow ist eine feste Liste: When-, And- und Then-Karten, von oben nach unten.

**Advanced: eine Arbeitsfläche** · [0:20](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-terms/v1/de.mp4#t=20.616)

Ein Advanced Workflow ist eine Arbeitsfläche, auf der Sie Karten frei platzieren und verbinden.

**When, And, Then** · [0:28](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-terms/v1/de.mp4#t=28.483)

Karten erledigen die Arbeit. Eine When-Karte entscheidet, für welche Dokumente der Workflow gilt. And-Karten prüfen Bedingungen. Then-Karten handeln, zum Beispiel zuweisen oder exportieren.

**Jede Karte ist ein Knoten, nicht jeder Knoten eine Karte** · [0:42](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-terms/v1/de.mp4#t=42.516)

Alles auf der Arbeitsfläche ist ein Knoten. Jede Karte ist ein Knoten, aber nicht jeder Knoten ist eine Karte: OR, Wait ANY und Wait ALL führen Pfade zusammen, Notizen enthalten nur Text.

**Ein Eingang, drei Ausgänge** · [0:57](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-terms/v1/de.mp4#t=57.35)

Eine Karte hat einen Eingang und bis zu drei Ausgänge: Erfolg, gescheiterte Bedingung in Orange und Fehler in Rot.

**Verbindungen bilden den Pfad** · [1:05](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-terms/v1/de.mp4#t=65.95)

Eine Verbindung führt von einem Ausgang zum Eingang des nächsten Knotens. Die Verbindungen, denen ein Dokument folgt, sind sein Pfad.

**Variablen** · [1:14](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-terms/v1/de.mp4#t=74.55)

Variablen sind die Werte in den Feldern einer Karte. Workflow-Variablen speichern Werte, die spätere Karten lesen können.

**Lauf und Test** · [1:23](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-terms/v1/de.mp4#t=83.95)

Ein Lauf ist der Workflow bei der Arbeit an einem echten Dokument; sein Protokoll zeigt den Pfad. Ein Test führt die Arbeitsfläche an einem Dokument Ihrer Wahl aus, und Aktionen werden nur simuliert.

</details>

Im Bereich der Prozessautomatisierung zeichnet sich die DocBits Workflow Engine durch ihren geradlinigen und intuitiven Ansatz aus. Die Engine rationalisiert das Erstellen und Verwalten von Workflows mit einer klaren, einfachen regelbasierten Struktur. Kernprinzip des Designs ist die Regel „Easy When-And-Then“, die den Automatisierungsprozess in drei grundlegende Komponenten zerlegt: Auslöser, Bedingung und Aktion. Dieser Leitfaden erklärt, wie jede Komponente im System funktioniert und wie sie zusammenwirken, um nahtlose Automatisierung zu ermöglichen.

### Die Regel „Easy When-And-Then“ erklärt

Die DocBits Workflow Engine arbeitet nach einem einfachen, aber leistungsstarken Prinzip, das Workflow-Automatisierung für Anwender aller Stufen zugänglich macht. Dieses Prinzip steckt in der Regel „Easy When-And-Then“, die sich wie folgt aufschlüsseln lässt:

#### [When](./#when-trigger) (Auslöser)

* **Definition**: Die Komponente „When“ steht für den _Auslöser_ des Workflows. Das ist das Ereignis oder die Bedingung, die die Ausführung des Workflows startet. Auslöser können verschiedene Vorgänge sein, etwa der Eingang einer neuen E-Mail, ein bestimmtes Datum und eine bestimmte Uhrzeit oder das Anlegen eines neuen Dokuments.
* **Beispiel**: „Wenn ein neues Kundenformular übermittelt wird...“

#### [And](./#and-condition) (Bedingung)

* **Definition**: Die Komponente „And“ führt die _Bedingung_ ein, die erfüllt sein muss, damit die Aktion ausgeführt wird. Bedingungen dienen als Filter oder Kriterien, die den Auslöser verfeinern, damit der Workflow nur unter bestimmten Umständen ausgeführt wird.
* **Beispiel**: „...und der Kunde gehört zum Segment 'Enterprise'...“

#### [Then](./#then-action) (Aktion)

* **Definition**: Schließlich legt der Teil „Then“ die _Aktion_ fest, die ausgeführt wird, sobald der Auslöser eingetreten und die Bedingung erfüllt ist. Aktionen sind die Aufgaben oder Vorgänge, die der Workflow ausführt, etwa eine E-Mail senden, eine Datenbank aktualisieren oder eine Aufgabe in einem Projektmanagementwerkzeug erstellen.
* **Beispiel**: „...dann weisen Sie den Lead dem Enterprise-Vertriebsteam zu und senden Sie eine Willkommens-E-Mail.“

### Komponenten kombinieren für leistungsstarke Automatisierungen

Indem Anwender diese drei Komponenten – Auslöser, Bedingung und Aktion – zusammenstellen, erlaubt die DocBits Workflow Engine hoch angepasste und effiziente Workflows. Der modulare Ansatz vereinfacht nicht nur das Einrichten von Automatisierungen, sondern bietet auch die Flexibilität, komplexe Workflows zu erstellen, die eine breite Bandbreite an Aufgaben und Prozessen abdecken.

## Lernweg vom Anfänger zum Experten

[Lernweg vom Anfänger zum Experten](workflow-learning-path/). Arbeiten Sie die Stufen der Reihe nach durch. Lesen allein genügt nicht: Schließen Sie jede Stufe mit einer eigenen Konfiguration, einer prüfbaren Erwartung und einem Nachweis ab. P0 verhindert grundlegende Ausführungsfehler; P1 entwickelt Datenhandling, Geschäftsentscheidungen und Integrationen.

**Wann startet der Workflow?** · [Freigabe und Workflow](../../practice/50-cases.md#set-5) · [Einen Workflow validieren](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/v3/de/b4e0e626e99a1297/index.html?v=short-workflow-validate)
