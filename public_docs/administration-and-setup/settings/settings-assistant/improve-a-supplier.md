---
description: >-
  Den Lieferanten finden, dessen Belege am häufigsten korrigiert werden, und aus
  einer wiederkehrenden Korrektur eine getestete Regel machen.
---

# Einen Lieferanten verbessern

Wenn beim selben Lieferanten immer wieder dasselbe Feld korrigiert wird, kann das eine Regel übernehmen. Der Einstellungs-Assistent findet diese Korrekturen, schlägt eine Regel vor und testet sie an früheren Belegen, bevor Sie sie einschalten.

## Bevor Sie beginnen

* Sie sind Administrator Ihrer Organisation.
* Es gibt mindestens 10 fertige Belege des Lieferanten aus den letzten 60 Tagen, und mindestens 5 davon wurden korrigiert.

## Lieferanten-Optimierer öffnen

Öffnen Sie den Einstellungs-Assistenten und geben Sie `/suppliers` ein. Oder fragen Sie zum Beispiel „Welcher Lieferant verursacht die meisten Korrekturen?“ und klicken Sie auf **Lieferant mit den meisten Korrekturen finden**.

## Beispiel: Die Zahlungsbedingung fehlt immer

### 1. Lieferant wählen

Die Liste zeigt die Lieferanten mit den meisten Korrekturen der letzten 60 Tage. Im Beispiel gehören alle 12 Korrekturen zu _Musterlieferant GmbH_. Klicken Sie auf **Ursachen zeigen**.

<figure><img src="../../../.gitbook/assets/flow-supplier-list-20261224-de.png" alt="Korrekturen je Lieferant mit Musterlieferant GmbH, 12 Korrekturen in 12 Belegen"><figcaption><p>Der Lieferant mit den meisten Korrekturen steht oben.</p></figcaption></figure>

### 2. Vorgeschlagene Regel lesen

Der Assistent zeigt die Felder, die am häufigsten korrigiert werden. Hier hat jemand in jeder Rechnung _30 days net_ als **Payment Terms** eingetragen. Die Korrekturen folgen einem festen Muster, deshalb schlägt der Assistent eine Regel vor. Sie gilt nur für diesen Lieferanten.

<figure><img src="../../../.gitbook/assets/flow-supplier-rule-20261224-de.png" alt="Vorgeschlagene Regel: Payment Terms auf 30 days net setzen, nur für diesen Lieferanten, mit dem Test an früheren Belegen"><figcaption><p>Die vorgeschlagene Regel und ihr Test.</p></figcaption></figure>

Wenn es kein festes Muster gibt, sagt der Assistent das und schlägt nichts vor.

### 3. Test prüfen

Der Assistent wendet die Regel auf frühere Belege an, ohne sie zu ändern, und zählt, wie viele besser, unverändert oder schlechter wären.

**Schlechter** bedeutet, dass die Regel einen richtigen Wert ersetzen würde. Sehen Sie sich jeden dieser Belege an und setzen Sie den Haken bei **Ich habe diesen Beleg angesehen**. Erst dann können Sie die Regel einschalten.

### 4. Regel einschalten

Klicken Sie auf **Regel anlegen und einschalten**. Wenn Regeln für diesen Dokumenttyp ausgeschaltet waren, werden sie mit eingeschaltet. Der Assistent sagt Ihnen, welche anderen Regeln dadurch starten.

<figure><img src="../../../.gitbook/assets/flow-supplier-active-20261224-de.png" alt="Hier angelegte Regeln mit der neuen Regel und der Schaltfläche Rückgängig machen"><figcaption><p>Die Regel ist aktiv.</p></figcaption></figure>

Unter **Hier angelegte Regeln** sehen Sie später, wie oft das Feld vorher und seitdem korrigiert wurde. Dafür sind mindestens 10 fertige Belege nach dem Start nötig.

## Regel zurücknehmen

Klicken Sie neben der Regel auf **Rückgängig machen**. Die Regel wird ausgeschaltet. Bereits verarbeitete Belege bleiben, wie sie sind.

## Wenn es keinen Vorschlag gibt

| Meldung | Was sie bedeutet |
|---|---|
| Es gibt … fertige Belege | Eine Regel braucht mindestens 10 fertige Belege des Lieferanten. Erst vor Kurzem fertiggestellte Belege werden etwas später gezählt. |
| DocBits liest diesen Lieferanten nicht zuverlässig | Eine Regel ließe sich nicht auf diesen Lieferanten begrenzen. Prüfen Sie zuerst Lieferantennummer und Name. |
| Die Korrekturen folgen keinem festen Muster | Sie können über **Regeln öffnen** trotzdem selbst eine Regel anlegen. |

## Verwandte Seiten

* [Einstellungs-Assistent: Was der Chat kann](settings-assistant-chat.md)
