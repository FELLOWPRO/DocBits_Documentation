# Chat mit Quellen

[Welcher Agent passt zu meiner Frage?](choose-the-right-agent.md)

Im **Chat** stellen Sie eine Frage in Ihren eigenen Worten, und Company Brain antwortet aus den Dokumenten Ihrer Wissensbasen. Jede Antwort, die aus einem Dokument stammt, zeigt einen Quellenhinweis. Ein Klick öffnet das Dokument neben der Antwort.

{% hint style="info" %}
Alle Beispiele auf dieser Seite verwenden **erfundene Demo-Daten**: fiktive Firmen, Dokumentnummern und Werte.
{% endhint %}

## Eine Frage stellen

1. Öffnen Sie **Company Brain** → **Chat**.
2. Wählen Sie mit der Schaltfläche unter dem Eingabefeld einen Agenten. **Standard** ist voreingestellt.
3. Tippen Sie die Frage in das Feld **Stellen Sie eine Frage oder beschreiben Sie eine Aufgabe...** und senden Sie sie ab.

<figure><img src="../../.gitbook/assets/cb-agent-picker-de.png" alt="Chat-Eingabe mit geöffneter Agentenauswahl: integrierte Agenten Standard, Gründlich, Wiki-Fragen und DocBits Datenanalyst, darunter die eigenen Agenten"><figcaption><p>Die Agentenauswahl unter dem Eingabefeld. Zuerst kommen die integrierten Agenten, dann Ihre eigenen.</p></figcaption></figure>

Unter dem Eingabefeld finden Sie außerdem:

* **Büroklammer:** hängt eine Datei an die Frage an.
* **@:** wählt für diese Frage eine oder mehrere Wissensbasen. Sie erscheinen als Chips über dem Eingabefeld. Ohne Auswahl gelten die Einstellungen des gewählten Agenten.
* **Modell:** zeigt das Modell, das der Agent nutzt, zum Beispiel **DocBits Fast**.

Fragen Sie genau. Nennen Sie die Dokumentnummer, wenn Sie sie haben. Fragen Sie nach einer Nummer, die es nicht gibt, antwortet der Assistent „nicht in den Unterlagen“, statt den Wert einer ähnlichen Nummer zu nennen.

## Standard oder Gründlich

| Modus | Was er tut | Wofür |
| --- | --- | --- |
| **Standard** | Eine schnelle Antwort aus Ihren Dokumenten. | Einzelne Werte und klare Fragen. |
| **Gründlich** | Sucht in mehreren Schritten und prüft die Quellen. | Vergleiche, Widersprüche und Fragen, die mehrere Dokumente brauchen. |

Die übrigen integrierten Agenten und die Agenten Ihrer Branchenvorlagen beschreiben [Den richtigen Agenten wählen](choose-the-right-agent.md) und [Agenten](agents.md).

## Die Antwort lesen und die Quelle öffnen

Eine Antwort zeigt, wie viele Werkzeugaufrufe der Agent brauchte und wie lange er dauerte, zum Beispiel „2 Werkzeugaufruf(e) · 5s“. Der Text nennt das Dokument und die Stelle, an der der Wert steht. Darunter trägt ein Quellenchip den Dateinamen.

<figure><img src="../../.gitbook/assets/cb-chat-answer-de.png" alt="Chat-Antwort zum Bruttogewicht einer Sendung mit einem Quellenchip unter dem Text und der gewählten Wissensbasis über der Frage"><figcaption><p>Eine Antwort mit ihrem Quellenchip. Die Wissensbasis der Frage steht darüber.</p></figcaption></figure>

Klicken Sie den Quellenchip an. Die Vorschau öffnet sich rechts und zeigt das Dokument mit der Seite, auf der die Antwort gefunden wurde. Wie sich die einzelnen Dateitypen in der Vorschau verhalten, steht unter [Aufgaben und wo Sie sie finden](tasks-and-where-to-find-them.md#eine-frage-stellen-und-die-quelle-öffnen).

* Fehlt ein Wert in Ihren Dokumenten, lautet die Antwort „nicht in den Unterlagen“. Die Quellenhinweise daneben nennen Dokumente, die der Agent geprüft hat. Sie sind kein Beleg für einen Wert.
* Gibt es ein Dokument in zwei Fassungen, nennt die Antwort den neueren Wert und die Fassung, die er ersetzt hat.
* Widersprechen sich zwei Dokumente, nennt die Antwort beide Werte mit ihren Quellen.

## Chatverlauf

Die Liste links bewahrt Ihre Gespräche auf. Mit **Neuer Chat** beginnen Sie ein leeres Gespräch, mit **Chats durchsuchen** finden Sie ein früheres. Öffnen Sie ein Gespräch, um Antworten und Quellen noch einmal zu lesen. Die Einstellungen **Chat history** und **Memory** unter **Einstellungen** steuern, was aufbewahrt wird.

## Den Assistenten etwas ändern lassen

Der Assistent kann für Sie einen Agenten anlegen, eine Automatisierung einrichten oder ein Formular ausfüllen. Bevor er etwas ändert, fragt er Sie, sofern Sie keine andere Zugriffsstufe gewählt haben. Siehe [Freigaben und Zugriffsstufen](approvals.md).

## Grenzen

* Die Antwort ist eine Recherchehilfe. Öffnen Sie die Quelle, bevor Sie nach einem Wert handeln.
* Ein Agent antwortet nur aus den Wissensbasen, die er nutzen darf. Eine Frage zu einem Thema, das dort nicht steht, ergibt „nicht in den Unterlagen“.
* Summen und Filter über viele Dokumente („alle offenen Rechnungen über 10.000 EUR“) kommen aus dem DocBits-Dashboard, nicht aus dem Chat.

Siehe [Was Company Brain kann und was nicht](what-it-can-and-cannot-do.md) und [Fehlerbehebung](troubleshooting.md).
