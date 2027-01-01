---
description: 'P1: Tabellen berechnen und Regex-Abhängigkeit prüfen'
---

# P1: Tabellen berechnen und Regex-Abhängigkeit prüfen

**Calculate Columns** berechnet zwei Spalten innerhalb einer Zeile und schreibt die Ergebnisspalte. **Calculate in / CALC\_COLUMNS\_REGEX** fügt eine Regex-Bedingung an einer dritten Spalte hinzu. Hier entscheidet die Regex, ob gerechnet wird; sie extrahiert oder ersetzt keinen Text. Die frühere Erklärung zum Ersetzen beschreibt diese Karte nicht.

Beispiel: `QTY=2`, `PRICE=10`, Operation `*`, Ergebnis `TOTAL=20.0`. Für die Regex-Variante verwenden Sie `TYPE` und das Muster `^A$`. Eine A-Zeile wird berechnet. Für eine nicht passende B-Zeile schreibt der geprüfte Code ein leeres Ergebnis; ein vorhandenes TOTAL bleibt nicht automatisch erhalten.

Die Rechenhilfe rundet numerische Ergebnisse auf vier Dezimalstellen. Ein einzelner leerer Operand kann zu 0 werden; zwei leere Zeichenketten ergeben leer. Mit `+` kann nichtnumerischer Text verkettet werden. In der geprüften Hilfe löst `10/0` einen Fehler aus. Prüfen Sie Zahlen und erforderliche Zellen vor der Berechnung und sehen Sie eine Fehlerroute vor.

Führen Sie eine vollständige Vorher-/Nachher-Tabelle: zwei passende Zeilen, eine Zeile ohne Regex-Treffer, leere Eingabe, ungültiger Text und Division durch null. Verbinden Sie bei abhängigen A→B-Berechnungen die Karten ausdrücklich und prüfen Sie den aktualisierten Wert, den die zweite Karte liest. Vergleichen Sie jede Zeile und unbeteiligte vorhandene Spalten, nicht nur den Dokumentstatus.

## Karten und Beispielparameter

Diese Werte beschreiben einzelne Kartenparameter, nicht einen importierbaren vollständigen Workflow. Ersetzen Sie YOUR\_\* durch Ihre eigenen Testauswahlen. Die verborgene ID des Aufrufers verwaltet der Designer. Katalog: Dev, DocFlow 2.10.38, 21. Oktober 2026; prüfen Sie verfügbare Versionen und Berechtigungen in Ihrer eigenen Organisation.

### `calc_columns` · v2

Identität: `92d7a634-736a-4e1f-80b3-2b521efcd81c`

| Parameter                 | Typ / Auswahl                 | Beispiel       |
| ------------------------- | ----------------------------- | -------------- |
| `result_column_name`      | `result_column_name:str`      | `"TOTAL"`      |
| `table_column_name_left`  | `table_column_name_left:str`  | `"QTY"`        |
| `math_operator`           | `+ / - / / / *`               | `"*"`          |
| `table_column_name_right` | `table_column_name_right:str` | `"PRICE"`      |
| `table_name`              | `table_name:str`              | `"LINE_ITEMS"` |

### `calc_columns_regex` · v2

Identität: `dbf035c8-927b-444a-9e5a-18555f5deacf`

| Parameter                 | Typ / Auswahl                 | Beispiel       |
| ------------------------- | ----------------------------- | -------------- |
| `table_name`              | `table_name:str`              | `"LINE_ITEMS"` |
| `result_column_name`      | `result_column_name:str`      | `"TOTAL"`      |
| `regex_pattern`           | `regex_pattern:str`           | `"^A$"`        |
| `column_name_dependency`  | `column_name_dependency:str`  | `"TYPE"`       |
| `table_column_name_right` | `table_column_name_right:str` | `"PRICE"`      |
| `math_operator`           | `+ / - / / / *`               | `"*"`          |
| `table_column_name_left`  | `table_column_name_left:str`  | `"QTY"`        |

## Geschäftstestfälle

| Fall    | Eingabe / Aufbau                       | Erwartetes Ergebnis |
| ------- | -------------------------------------- | ------------------- |
| CALC-01 | QTY=2; PRICE=10; TYPE=A; ^A$           | TOTAL=20.0          |
| CALC-02 | QTY=2; PRICE=10; TYPE=B; ^A$; TOTAL=99 | TOTAL=""            |
| CALC-03 | 10 / 3                                 | 3.3333              |
| CALC-04 | 10 / 0                                 | error               |
| CALC-05 | "" + 2                                 | 2.0                 |
| CALC-06 | x + y                                  | "x y"               |

## Nachweise und Grenzen

Parameter und Verhalten wurden gegen den Dev-Katalog und die geprüfte Quellrevision kontrolliert. Die Geschäftstestfälle sind ein Abnahmeverfahren. Persönliche Genehmigungen, echte Datenänderungen und Zustellung wurden für dieses Kapitel nicht durchgeführt.

[Weiterlernen](./) · [Übungspaket](workflow-training-kit.md)
