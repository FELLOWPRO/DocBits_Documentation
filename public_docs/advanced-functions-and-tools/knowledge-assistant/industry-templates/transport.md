# Company Brain für Transport, Zoll und Luftfahrtteile

Die Spedition fragt, wann der Schaden aufgefallen ist. Suchen Sie im Chat nach Sendung CMR-2602-1062 und öffnen Sie den englischen Frachtbrief. Der Eintrag „pallet tipped“ belegt, dass eine gekippte Palette vermerkt wurde. Wer dafür verantwortlich ist, bleibt zu klären.

[Vom Chat zur Wochenliste mit RAG, Wiki, Graph und eigenem Agenten – Film und drei Übungsdateien](../README.md)

## Wo steht der Schadenvermerk?

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/knowledge-assistant/industry-transport/v1/de.mp4" %}

[Film mit deutschen Untertiteln · 1:27 Min.](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/knowledge-assistant/industry-transport/v1/de.html) · [Video herunterladen](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/knowledge-assistant/industry-transport/v1/de.mp4)

[Eigene Wissensdatenbank einrichten](../set-up-a-knowledge-base.md) · [Agenten einrichten](../agents.md) · [Alle neun Branchenfilme](README.md)

## Weitere Demo mit Beispieldokumenten

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/rag/transport/v2/de.mp4" %}

_Demo mit erfundenen Daten · Deutsch · 1:22 Min. · FullHD_

[Video mit Untertiteln](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/rag/transport/v2/de.html) · [Video herunterladen](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/rag/transport/v2/de.mp4)

{% hint style="info" %}
Die Beispiele auf dieser Seite verwenden **erfundene Demo-Daten**: 30 fiktive Dokumente für diese Branche. Firmennamen, Dokumentnummern und Werte sind ausgedacht.
{% endhint %}

## Was die Vorlage bietet

Ein Administrator schaltet die Vorlage dieser Branche unter **Company Brain** → **Einstellungen** → **Organisation** → **Branchenvorlagen** ein. Siehe [Aufgaben und wo Sie sie finden](../tasks-and-where-to-find-them.md#eine-branchenvorlage-einschalten-administrator). Die Karte zeigt dann „An“ und „3 Agenten · 3 Wissensbasen“.

**Wissensdatenbanken** (in sie laden Sie Ihre Dokumente hoch):

* Frachtverträge und Schadensfälle
* Zoll und Gefahrgut
* Luftfahrt: Teile und Freigaben

**Agenten** (Sie wählen einen unter **Eigene Agenten** im Chat):

* Frachtschaden-Assistent CMR
* Nachweis-Wächter
* Teile-Herkunftsprüfer

Die Namen und Beschreibungen kommen mit der Vorlage. Sie werden in der Sprache der Person angelegt, die die Vorlage einschaltet; hier stehen die deutschen Namen. Dieselben Namen erscheinen unter **Wissensdatenbank** und in der Agentenauswahl im Chat.

## Beispielfragen aus dem Demo-Satz

| Frage | Antwort |
| --- | --- |
| Welches Kennzeichen und welcher Schadenvermerk sind zu Sendung CMR-2602-1062 vermerkt? | Kennzeichen XX-NR 4471, Schadenvermerk „Palette gekippt“, mit dem Frachtbrief als Quelle. |
| Gibt es widersprüchliche Angaben zur Rohmasse bei Zollanmeldung ZA-2609-9833? | Ja: 17.478 kg im Original und 8.194 kg in der Kopie. Der Assistent nennt beide Dateien und sagt, dass sie einander widersprechen. |
| Ist Freigabebescheinigung PN-2607-5726 heute (23.11.2026) noch gültig? | Das Dokument nennt „gültig bis 8. Juni 2025“. Der Assistent nennt das Datum, weist auf den Widerspruch zum Status hin und überlässt Ihnen die Entscheidung. |

Sie können auf Deutsch, Englisch oder Französisch fragen. In unseren Tests folgte die Antwort der Sprache der Frage, gleich in welcher Sprache das Dokument geschrieben war.

## Was bei Ihnen bleibt

* **Prüfung:** Jede Antwort nennt ihre Quelle. Öffnen Sie sie und lesen Sie die Stelle, bevor Sie handeln. Steht etwas nicht in Ihren Dokumenten, sagt der Assistent „nicht in den Unterlagen“.
* **Kontrolle:** Die Vorlage ist aus, bis Ihr Administrator sie einschaltet. Beim Ausschalten verschwinden die Assistenten; Ihre Dokumente bleiben.
* **Trennung:** Dokumente und Antworten sind je Organisation getrennt.
* **Entscheidung:** Der Assistent schlägt nach und vergleicht. Freigeben, Zahlen und Bewerten bleiben bei Ihren Fachleuten. Er gibt keine Rechtsberatung.

## Am Demo-Satz nicht getestet

Das Entwerfen eines Schadenschreibens und der Abgleich von Bestellung, Lieferschein und Freigabebescheinigung für Teile wurden am Demo-Satz nicht getestet. Der Assistent gibt keine Rechtsberatung, erkennt keine Haftung an und gibt kein Teil frei.

Wie gut der Assistent mit Ihren Dokumenten arbeitet, etwa mit langen Verträgen, Handschrift, Stempeln oder schlechten Kopien, zeigt nur ein Pilot mit Ihren eigenen Dokumenten. Siehe [Was Company Brain kann und was nicht](../what-it-can-and-cannot-do.md).
