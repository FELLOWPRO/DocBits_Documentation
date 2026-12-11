# Freigaben und Zugriffsstufen

Der DocBits-Assistent kann mehr als antworten. Er kann einen Agenten anlegen, eine Automatisierung einrichten oder ein Formular ausfüllen. Bevor er etwas ändert, fragt er Sie, sofern Sie nichts anderes gewählt haben. Diese Seite erklärt die drei Zugriffsstufen und wie Sie eine Änderung freigeben oder ablehnen.

Der Assistent handelt in Ihrem Namen. Er sieht und ändert genau das, was Ihre Rolle im Arbeitsbereich erlaubt. Die Zugriffsstufe schränkt das nur weiter ein und erweitert es nie.

## Die drei Zugriffsstufen

| Stufe | Was der Assistent tut |
| --- | --- |
| **Nur lesen** | Schaut nach und ändert nie etwas. |
| **Zuerst fragen** | Fragt Sie vor jeder Änderung oder Löschung. |
| **Automatisch** | Nimmt wiederherstellbare Änderungen direkt vor. Vor einer Löschung fragt er trotzdem. |

## Ihre Stufe wählen

1. Öffnen Sie **Company Brain** → **Einstellungen** und bleiben Sie auf **Meine Einstellungen**.
2. Öffnen Sie den Reiter **Assistent**.
3. Wählen Sie unter **Ihre Einstellungen** die **Zugriffsstufe**.

Die Stufe können Sie auch unterhalb des Eingabefelds des Assistenten umschalten.

<figure><img src="../../.gitbook/assets/cb-access-level-de.png" alt="Company Brain Einstellungen, Reiter Assistent, Meine Einstellungen: der Hinweis, dass der Assistent nur kann, was Sie können, und die Zugriffsstufe mit den Auswahlmöglichkeiten Nur lesen, Zuerst fragen und Automatisch"><figcaption><p>Die Zugriffsstufe unter Einstellungen, Assistent. In diesem Beispiel hat der Administrator des Arbeitsbereichs sie auf „Zuerst fragen“ begrenzt, daher steht Automatisch nicht zur Wahl.</p></figcaption></figure>

Dieselbe Seite lässt Sie wählen, wo sich der Assistent öffnet (**Einstiegspunkt**: **Seitenrand** oder **Nur Befehlspalette**) und welches **Layout** er hat (**Angedockt** oder **Schwebend**). Über die Befehlspalette öffnet sich der Assistent jederzeit.

### Die Obergrenze Ihres Administrators

Ein Administrator des Arbeitsbereichs legt unter **Arbeitsbereich** auf derselben Seite die **Höchste Zugriffsstufe** fest, die Mitglieder wählen dürfen. Hat Ihr Administrator sie auf „Zuerst fragen“ begrenzt, steht **Automatisch** nicht zur Wahl, und die Seite sagt das. Bei der Obergrenze **Nur lesen** ändert der Assistent nichts im Arbeitsbereich. Administratoren können dem Assistenten außerdem einen Namen geben, den alle Mitglieder sehen (**Name des Assistenten**).

## Eine Änderung freigeben oder ablehnen

Bei der Stufe **Zuerst fragen** hält eine Änderung an, und der Chat zeigt eine Freigabekarte. Die Karte nennt, was der Assistent tun möchte, und seine Argumente.

* Mit der Schaltfläche zum Ausführen führen Sie die Änderung durch.
* Mit der Schaltfläche zum Ablehnen verwerfen Sie sie.
* Mit der Option, dies für den Rest des Gesprächs zu erlauben, geben Sie dieselbe Art von Änderung für das laufende Gespräch frei.

Mehrere offene Anfragen erscheinen nacheinander in einer Leiste mit Schaltflächen zum Vor- und Zurückblättern. Eine Anfrage, die niemand beantwortet, wartet im Hintergrund. Sie können später antworten.

## Freigaben in Automatisierungen

Eine Automatisierung läuft ohne Sie und kann daher keine Fragen stellen. Bei der Stufe **Zuerst fragen** hält jede Änderung den Lauf an und benachrichtigt Sie („Automatisierung braucht Freigabe“). Bei der Stufe **Automatisch** laufen umkehrbare Änderungen direkt, Löschungen und ähnliche Aktionen halten den Lauf weiter an. Bei **Nur lesen** liest die Automatisierung nur.

* Das Feld „Wartezeit auf Freigabe“ begrenzt, wie lange ein Lauf wartet. Ein Lauf, der danach noch wartet, schlägt fehl.
* Dauerhafte Freigaben („Standing approvals“) listen die Aufrufe, die Sie für spätere Läufe erlaubt haben. Jede gilt für bestimmte Ressourcen. Sie verfallen, wenn sich die Agenteneinrichtung der Automatisierung, Ihre Rolle oder die Obergrenze ändert, wenn sie ablaufen oder wenn sie lange ungenutzt bleiben. Werkzeuge, die immer eine Freigabe brauchen, erscheinen dort nie.

Siehe [Automatisierungen](automations.md).

## Was Freigaben nicht abdecken

Eine Freigabe steuert Änderungen, die der Assistent vornimmt. Sie prüft nicht, ob eine Antwort stimmt. Öffnen Sie die Quelle jeder Antwort, bevor Sie danach handeln. Siehe [Chat mit Quellen](chat-with-sources.md).

<!-- Belegstand: Zugriffsstufen, Obergrenze, Freigabekarte, Standing approvals aus agent.ts (Frame-Code, locales en-US) und Oberfläche dev (Settings, Assistant, Access level mit Hinweis "Your workspace admin capped it at Ask first"). Freigabekarte im Chat selbst nicht in einem Lauf im Browser gesehen. -->
