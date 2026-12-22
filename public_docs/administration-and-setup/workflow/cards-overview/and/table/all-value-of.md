# Alle Tabellenwerte prüfen

<figure><img src="../../../../../.gitbook/assets/workflow_card_condition_table_column_regex_all_v1-de-de.png" alt="Alle Tabellenwerte prüfen, Version 1" width="634"><figcaption><p>Version 1</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/workflow_card_condition_table_column_regex_all_v2-de-de.png" alt="Alle Tabellenwerte prüfen, Version 2" width="634"><figcaption><p>Version 2</p></figcaption></figure>

## **Zweck:**

Diese DocBits-Karte wird verwendet, um zu validieren, ob **alle Werte** in einer bestimmten Tabellenspalte mit einem angegebenen Regex-Muster übereinstimmen. Damit der Workflow fortgesetzt wird, muss jeder Eintrag in der Spalte die Bedingung erfüllen, wodurch sich diese Karte ideal eignet, um Konsistenz und Datenintegrität über alle Einträge hinweg sicherzustellen.

## **Funktionalität:**

* **Validierung mit Regex-Muster:** Diese Karte prüft, ob **alle Werte** in einer angegebenen Tabellenspalte mit dem angegebenen regulären Ausdruck übereinstimmen. Der Workflow wird nur fortgesetzt, wenn jeder Eintrag in der Spalte die Bedingung erfüllt.
* **Operator:** Benutzer definieren die Spalte und geben das Regex-Muster an. Die verfügbare Bedingung umfasst:
  * **Matches Regex Pattern:** Überprüft, ob jeder Wert in der angegebenen Spalte mit dem Regex-Muster übereinstimmt.
* **Tabellen- und Spaltenauswahl:** Benutzer geben die Tabelle und die Spalte an, die sie auf vollständige Regex-Muster-Übereinstimmungen prüfen möchten.

## **Verwendung:**

Diese Karte eignet sich ideal für Fälle, in denen Datenuniformität erforderlich ist, etwa um sicherzustellen, dass alle Telefonnummern, Produkt-IDs oder andere Feldeinträge einem bestimmten Format entsprechen. Sie stellt sicher, dass Workflows nur dann fortfahren, wenn jeder relevante Eintrag dem Muster entspricht.

## **Beispiel-Szenario:**

* Ein Benutzer stellt die Karte so ein, dass sie die Spalte "Phone Number" in der Tabelle "Contacts" prüft, und verwendet ein Regex-Muster zur Validierung von Telefonnummernformaten. Stimmt jeder Telefonnummerneintrag in der Spalte mit dem Muster überein, löst die Karte den nächsten Schritt im Workflow aus und bestätigt so eine einheitliche Datenformatierung.

Durch die Verwendung der Karte "All Values Regex Pattern Matching" können Organisationen strenge Datenstandards durchsetzen und die Workflow-Genauigkeit verbessern, indem sichergestellt wird, dass jeder Eintrag in einer angegebenen Spalte das erforderliche Format erfüllt, bevor fortgefahren wird.

**Passende Anleitungen** · [P1: Tabellen berechnen und Regex-Abhängigkeit prüfen](../../../workflow-learning-path/table-calculations.md) · [Field is, Docfield is und zwei Felder vergleichen](../../../workflow-learning-path/field-conditions.md)
