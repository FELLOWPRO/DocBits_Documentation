# Validierung des Gesamtbetrags

Die **Validierung des Gesamtbetrags** legt fest, wie streng DocBits den **berechneten** Gesamtbetrag eines Dokuments mit dem **extrahierten** Gesamtbetrag vergleicht. Weichen beide stärker als erlaubt voneinander ab, wird das Feld im Validierungsbildschirm rot markiert. Mit der Einstellung akzeptieren Sie kleine Rundungsdifferenzen oder bestehen auf einer exakten Übereinstimmung.

Die Einstellung gilt jeweils für einen Dokumenttyp. Die Karte wird nur für diese Dokumenttypen angezeigt: **Rechnung**, **Auftragsbestätigung**, **Gutschrift** und **Kundenaufträge**.

## Einstellung öffnen

1. Öffnen Sie **Einstellungen → Dokumentenverarbeitung → Dokumenttypen**.
2. Wählen Sie auf der Karte des Dokumenttyps das Zahnradsymbol (**Weitere Einstellungen**).
3. Klappen Sie **Validierung des Gesamtbetrags** auf. Der Untertitel lautet *Prüfung des berechneten gegenüber dem extrahierten Gesamtbetrag*.

## Der Toleranzschalter

Die Karte hat einen Schalter, **Toleranz für den Gesamtbetrag zulassen**. Er hat drei Zustände:

| Zustand | Wirkung |
| --- | --- |
| Für diesen Dokumenttyp nie gespeichert | Die Karte zeigt einen Hinweis, dass die Standard-Rundungstoleranz der Organisation gilt. Das ist der Zustand eines Dokumenttyps, bevor jemand den Schalter benutzt hat. |
| **Aus** (gespeichert) | Jede Differenz zwischen berechnetem und extrahiertem Gesamtbetrag markiert das Feld rot, auch eine Differenz von 0,01. |
| **Ein** | Differenzen bis zu dem von Ihnen festgelegten Maximum werden akzeptiert. |

Um bei einem noch nie gespeicherten Dokumenttyp eine exakte Übereinstimmung zu verlangen, schalten Sie die Toleranz ein und wieder aus.

Ist der Schalter eingeschaltet, erscheinen zwei Felder:

| Feld | Bedeutung |
| --- | --- |
| **Max. Differenz** | Die größte akzeptierte Differenz. Geben Sie eine Zahl von 0 oder größer ein. Der Standardwert ist **0,1**. |
| Einheit | **Wert** für einen absoluten Betrag oder **%** für einen Prozentsatz des berechneten Gesamtbetrags. Ein Prozentsatz muss zwischen 0 und 100 liegen. |

Jede Änderung wird sofort gespeichert, mit der Meldung *Erfolgreich gespeichert!*.

{% hint style="info" %}
Eine Toleranz macht die Prüfung nachsichtiger. Halten Sie sie so klein, wie Ihr Prozess es zulässt, denn eine größere Toleranz lässt echte Extraktionsfehler im Gesamtbetrag unbemerkt durchgehen.
{% endhint %}

## Verwandte Seiten

* [Weitere Einstellungen](README.md)
* [Benutzerdefinierte Validierungsregeln](../custom-validation-rules.md)
