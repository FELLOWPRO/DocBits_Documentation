# Analyse-Dashboard

## Übersicht

Das Analyse-Dashboard zeigt, wie lange Dokumente in jeder Phase vom Import bis zum Export verweilen. Sie können Engpässe identifizieren, Organisationen, Dokumenttypen und Lieferanten vergleichen und Ihre Ergebnisse mit dem DocBits Global Average vergleichen.

Jedes Dokument durchläuft einzelne Phasen:

**New** (importiert) → **Running** (in Verarbeitung) → **Ready for Validation** (wartet auf Prüfung durch den Benutzer) → **Pending Approval** (wartet auf Genehmigung) → **Export** (abgeschlossen & exportiert)

In jeder Phase vergeht Zeit – das Analytics Dashboard zeigt Ihnen genau, **wie viel** und **wo** Sie Ihre Verbesserungen ansetzen sollten.

### Zwei Arten von Engpässen

Das Dashboard hilft Ihnen, zu unterscheiden zwischen:

* **System-Engpässe** – Wie lange DocBits mit der automatischen Verarbeitung beschäftigt ist (OCR & Textextraktion, Dokumentenklassifizierung, Feldextraktion, automatische Validierung). Optimierbar durch Konfiguration und Systemressourcen.
* **Benutzer-Engpässe** – Zeit, die mit dem Warten auf manuelle Validierung und Genehmigung verbracht wird (Wartezeit in der Warteschlange, manuelle Datenkorrektur, Prüfung & Validierung, Genehmigungsworkflows). Optimierbar durch Workflow und Ressourcenzuweisung.

## So aktivieren Sie es

Das Analytics Dashboard wird über eine Moduleinstellung gesteuert. Nach der Aktivierung erscheint in der linken Seitenleiste ein Eintrag **Analytics Dashboard**.

1. Navigieren Sie zu **Settings → Document Processing → Module → Dashboard and Analytics**.
2. Aktivieren Sie die Option **Analytics Dashboard**.

<mark style="color:red;">**Note**</mark>: Das Analytics Dashboard erfordert ein **AI Dashboard Subscription**.

<mark style="color:red;">**Note**</mark>: Der Zugriff auf das Analytics Dashboard ist auf Benutzer mit **Administrator**-Rechten beschränkt.

## Flow-Typen

Wählen Sie die passende Perspektive für Ihre Analyse. Jeder Flow-Typ bietet Ihnen eine andere Sicht auf dieselben Daten.

| Flow Type            | Zweck                                          | Schlüsselfrage                                                      |
| -------------------- | ---------------------------------------------- | ------------------------------------------------------------------- |
| **Status**           | Dokumentenlebenszyklus vom Import bis zum Export verfolgen | _"Wie hoch ist die Gesamtzeit meiner Dokumente vom Import bis zum Export?"_ |
| **Processing**       | Technische Analyse der Modulleistung           | _"Welche Verarbeitungsschritte sind Engpässe?"_                     |
| **User Interaction** | Menschliche Berührungspunkte und Wartezeiten   | _"Wie lange warten Dokumente auf Benutzer?"_                        |

Verwenden Sie den Schalter **Flow Type** oben im Dashboard, um zwischen den Perspektiven zu wechseln.

<figure><img src="../../.gitbook/assets/s150-analytics_dashboard_flow_types-de.png" alt="Verarbeitungs-, Benutzerinteraktions- und Statusansichten der Analyse."><figcaption><p>Verarbeitungs-, Benutzerinteraktions- und Statusansichten der Analyse.</p></figcaption></figure>

### Status-Flow

Verfolgt den Dokumentenweg von **New** bis **Exported** – nützlich für eine End-to-End-Analyse des Lebenszyklus.

<figure><img src="../../.gitbook/assets/s150-analytics_dashboard_status_flow-de.png" alt="Statusansicht der Analyse."><figcaption><p>Statusansicht der Analyse.</p></figcaption></figure>

### Processing-Flow

Analysiert die Leistung über alle **technischen Verarbeitungsmodule** (OCR, Klassifizierung, Extraktion, Validierung) hinweg – nützlich zum Identifizieren systemseitiger Engpässe.

<figure><img src="../../.gitbook/assets/s150-analytics_dashboard_flow_types-de.png" alt="Verarbeitungsansicht mit aggregierten Flow-Schritten."><figcaption><p>Verarbeitungsansicht mit aggregierten Flow-Schritten.</p></figcaption></figure>

### User Interaction Flow

Konzentriert sich auf **menschliche Berührungspunkte** – Wartezeit in der Warteschlange, manuelle Validierung, Prüfung und Genehmigung – nützlich zum Identifizieren von Engpässen in Workflow und Personalbesetzung.

<figure><img src="../../.gitbook/assets/s150-analytics_dashboard_user_interaction_flow-de.png" alt="Benutzerinteraktionsansicht ohne Daten für die ausgewählten Filter."><figcaption><p>Benutzerinteraktionsansicht ohne Daten für die ausgewählten Filter.</p></figcaption></figure>

## Filteroptionen

Sie können mehrere Filter kombinieren. Diagramme, Karten und Tabellen aktualisieren sich in Echtzeit anhand der aktiven Filter.

### Suche

Finden Sie sofort jedes Dokument anhand des **Namens** oder der **eindeutigen ID**.

<figure><img src="../../.gitbook/assets/s150-analytics_dashboard_filter_search-de.png" alt="Analyse gefiltert nach dem Begriff Validation."><figcaption><p>Analyse gefiltert nach dem Begriff Validation.</p></figcaption></figure>

### Flow Steps

Wählen Sie bestimmte Schritte aus, um Ihre Analyse zu fokussieren. Das Ein- und Ausschalten von Schritten berechnet auch die Zeitmetriken der anderen Komponenten des Dashboards neu.

<figure><img src="../../.gitbook/assets/s150-analytics_dashboard_filter_flow_steps-de.png" alt="Filter für Flow Steps oberhalb des Analyse-Dashboards."><figcaption><p>Filter für Flow Steps oberhalb des Analyse-Dashboards.</p></figcaption></figure>

### Sub-Organization, Document Type, Supplier, Group

Vergleichen Sie die Leistung über:

* **Sub-Organizations** – verschiedene Geschäftsbereiche oder Mandanten
* **Document Types** – Rechnungen, Bestellaufträge, Lieferscheine usw.
* **Suppliers** – um zu identifizieren, welche Lieferanten die längsten Verarbeitungszeiten verursachen
* **Groups** – um die Leistung über zugewiesene Benutzergruppen zu vergleichen (verfügbar für die Flow-Typen **Status** und **User Interaction**)

<figure><img src="../../.gitbook/assets/s150-analytics_dashboard_filter_dimensions-de.png" alt="Analysefilter für Flow Steps, Sub-Organization, Document Type und Supplier."><figcaption><p>Analysefilter für Flow Steps, Sub-Organization, Document Type und Supplier.</p></figcaption></figure>

<mark style="color:red;">**Note**</mark>: Der Filter **Group** gilt nur für Dokumente, die **direkt einer Gruppe zugewiesen** sind. Dokumente, die einem einzelnen Benutzer zugewiesen sind – selbst wenn dieser Benutzer Mitglied einer Gruppe ist – sind **nicht** in den Ergebnissen des Gruppenfilters enthalten.

### Nur exportierte Dokumente

Standardmäßig aktiviert – nur Dokumente, die den Export abgeschlossen haben, werden in den Dashboard-Metriken berücksichtigt.

<mark style="color:red;">**Note**</mark>: Das Deaktivieren dieser Option kann zu ungenauen Durchschnittswerten führen, da auch Dokumente, die noch nicht abgeschlossen sind, in die Berechnungen einbezogen werden.

<figure><img src="../../.gitbook/assets/s150-analytics_dashboard_only_exported_toggle-de.png" alt="Schalter für nur exportierte Dokumente in der Analyse."><figcaption><p>Schalter für nur exportierte Dokumente in der Analyse.</p></figcaption></figure>

### Zeitbereich

Analysieren Sie einen beliebigen Zeitraum von **7 Tagen** bis zu einem **vollen Jahr**, oder legen Sie mit der Datumsauswahl einen **benutzerdefinierten Bereich** fest.

<figure><img src="../../.gitbook/assets/s150-analytics_dashboard_filter_time_range-de.png" alt="Benutzerdefinierter Zeitraum in der englischen Filterleiste der Analyse."><figcaption><p>Benutzerdefinierter Zeitraum in der englischen Filterleiste der Analyse.</p></figcaption></figure>

## Flow Steps-Karten

Jede Karte repräsentiert einen Flow-Schritt basierend auf dem ausgewählten **Flow Type**. Die Karten passen sich Ihrer Auswahl an – sie zeigen Lebenszyklusphasen für _Status_, Verarbeitungsmodule für _Processing_ oder Benutzerberührungspunkte für _User Interaction_.

Jede Karte zeigt:

* **Min, Avg, Max**-Zeiten für den Schritt
* Einen Vergleich zwischen **Ihre Avg Time** und dem **DocBits Global Average** (wenn der Vergleichsschalter aktiviert ist)
* Einen Auswahlkreis, um den Schritt in die aggregierten Zeitberechnungen von Average Time Chart, Time Trend Chart und Data Table **einzubeziehen oder auszuschließen**

Ein **Select All**-Schalter im Header ermöglicht es Ihnen, alle Schritte gleichzeitig einzubeziehen oder auszuschließen.

<figure><img src="../../.gitbook/assets/s150-analytics_dashboard_flow_steps_card-de.png" alt="Flow Step-Karten mit aggregierten Verarbeitungszeiten."><figcaption><p>Flow Step-Karten mit aggregierten Verarbeitungszeiten.</p></figcaption></figure>

<figure><img src="../../.gitbook/assets/analytics_dashboard_step_toggle.png" alt="Schritte ein-/ausschalten"><figcaption></figcaption></figure>

### Compare with Global Average

Der Schalter **Compare with Global Average** steuert, ob der DocBits Global Average auf den Karten und im Diagramm angezeigt wird. Wenn aktiviert, ist die durchschnittliche Zeit auf jeder Karte farblich codiert:

* **Green** – Ihre Avg Time liegt auf oder unter dem Global Average
* **Orange** – Ihre Avg Time liegt bis zu **+25%** über dem Global Average
* **Red** – Ihre Avg Time liegt **+25%** oder mehr über dem Global Average

<figure><img src="../../.gitbook/assets/s150-analytics_dashboard_global_average_comparison-de.png" alt="Durchschnittliche Verarbeitungszeit im Vergleich zum globalen Durchschnitt."><figcaption><p>Durchschnittliche Verarbeitungszeit im Vergleich zum globalen Durchschnitt.</p></figcaption></figure>

## Average Time Chart

Das Average Time Chart visualisiert, wie sich die Verarbeitungszeit auf die ausgewählten Flow Steps verteilt. Verwenden Sie den Selektor **Group By**, um über verschiedene Dimensionen hinweg zu vergleichen:

* **Flow Steps** – sehen Sie, welche Schritte die meiste Zeit beanspruchen
* **Sub-Organization** – identifizieren Sie Abweichungen zwischen Geschäftsbereichen
* **Document Type** – vergleichen Sie Verarbeitungszeiten über Dokumenttypen hinweg
* **Supplier** – entdecken Sie, welche Lieferanten die längsten Verarbeitungszeiten haben
* **Group** – vergleichen Sie über zugewiesene Benutzergruppen (nur Flow-Typen Status und User Interaction)

Wenn **Compare with Global Average** aktiviert ist, zeigt das Diagramm zusätzlich den DocBits Global Average als Benchmark an.

<figure><img src="../../.gitbook/assets/analytics_dashboard_average_time_chart.png" alt="Average Time Chart"><figcaption></figcaption></figure>

## Top Documents

Die Karte **Top Documents** listet einzelne Dokumente auf, die dem aktiven Filtersatz entsprechen, sortiert nach der insgesamt aufgewendeten Zeit.

* Schalter **Sort order** – wechseln Sie zwischen **absteigend** (langsamste zuerst) und **aufsteigend** (schnellste zuerst).
* Dropdown **Page size** und Paginierung – blättern Sie durch die Ergebnismenge.
* Dokument über das Augensymbol daneben **ausblenden / anzeigen** – ausgeblendete Dokumente sind von allen Zeitberechnungen im Dashboard ausgeschlossen.
* **Alle ausblenden / anzeigen** von Dokumenten im Filter über das Augensymbol im Header.
* **Auf ein Dokument klicken** (Dateiname oder Fortschrittsbalken), um seine Document ID in die Zwischenablage zu kopieren.

<figure><img src="../../.gitbook/assets/analytics_dashboard_top_documents.png" alt="Top Documents"><figcaption></figcaption></figure>

## Time Trend Chart

Verfolgen Sie Leistungstrends im Zeitverlauf und erkennen Sie Anomalien. Das Time Trend Chart zeigt die **Avg Time** der aktuell ausgewählten Flow Steps und kann gruppiert werden nach:

* **Flow Steps** – eine Linie pro ausgewähltem Schritt
* **Sub-Organization**
* **Document Type**
* **Supplier**
* **Group** (verfügbar für die Flow-Typen **Status** und **User Interaction**)

Dadurch lässt sich ein plötzlicher Anstieg bei einem bestimmten Lieferanten oder ein allmählicher Anstieg bei einem bestimmten Dokumenttyp leicht erkennen, bevor er zu einem kritischen Problem wird.

<figure><img src="../../.gitbook/assets/analytics_dashboard_time_trend.png" alt="Time Trend Chart"><figcaption></figcaption></figure>

<figure><img src="../../.gitbook/assets/analytics_dashboard_time_trend_grouped.png" alt="Time Trend Chart gruppiert"><figcaption></figcaption></figure>

## Data Table

Die Data Table bietet vollständigen Zugriff auf alle zugrunde liegenden Zeilendaten für den aktiven Filtersatz.

* **Spalten in das Panel Hidden Columns ziehen** (links neben der Tabelle), um sie aus der Ansicht zu entfernen. Ausgeblendete Spalten werden zur Aggregation verwendet – **Min / Max / Avg**-Zeiten werden dynamisch basierend auf den sichtbaren Spalten neu berechnet. Ziehen Sie einen Chip zurück in die Tabelle (oder klicken Sie auf das Symbol **+**), um die Spalte wiederherzustellen.
* **Sortieren** Sie durch Klicken auf Spaltenüberschriften und **ordnen Sie Spalten neu** per Drag-and-Drop.
* **Download CSV** über die Schaltfläche im Karten-Header – nur die aktuell sichtbaren Spalten werden exportiert.

<figure><img src="../../.gitbook/assets/s150-analytics_dashboard_data_table-de.png" alt="Datentabelle der Analyse mit englischen Spaltenüberschriften; Dokumentwerte sind ausgeblendet."><figcaption><p>Datentabelle der Analyse mit englischen Spaltenüberschriften; Dokumentwerte sind ausgeblendet.</p></figcaption></figure>

<figure><img src="../../.gitbook/assets/analytics_dashboard_data_table_hide_columns.png" alt="Spalten ausblenden, um Aggregationen neu zu berechnen"><figcaption></figcaption></figure>

<figure><img src="../../.gitbook/assets/analytics_dashboard_data_table_export.png" alt="Data Table als CSV exportieren"><figcaption></figcaption></figure>

## Touchless Intelligence

Der Tab **Touchless Intelligence** zeigt, wie viele Dokumente ohne menschliches Zutun durch DocBits laufen und warum die anderen stehen bleiben. Siehe [Touchless Intelligence](touchless-intelligence/).
