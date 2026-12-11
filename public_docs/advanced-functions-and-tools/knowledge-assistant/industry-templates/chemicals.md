# Company Brain für Chemie

Für Charge CH-2601-6586 nennt das Zertifikat 0,93 % Wassergehalt, die Kopie 1,36 %. Fragen Sie im Chat nach Abweichungen und öffnen Sie die Quellen. So kann das Labor gezielt die zwei Messwerte klären, bevor Sie die Charge weitergeben.

[Vom Chat zur Wochenliste mit RAG, Wiki, Graph und eigenem Agenten – Film und drei Übungsdateien](../README.md)

## Dieselbe Charge, fast 50 % mehr Wasser?

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/knowledge-assistant/industry-chemicals/v2/de.mp4" %}

[Film mit deutschen Untertiteln · 1:32 Min.](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/knowledge-assistant/industry-chemicals/v2/de.html) · [Video herunterladen](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/knowledge-assistant/industry-chemicals/v2/de.mp4)

[Eigene Wissensdatenbank einrichten](../set-up-a-knowledge-base.md) · [Agenten einrichten](../agents.md) · [Alle neun Branchenfilme](README.md)

## Weitere Demo mit Beispieldokumenten

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/rag/chemicals/v1/de.mp4" %}

_Demo mit erfundenen Daten · Deutsch · 1:19 Min. · FullHD_

[Video mit Untertiteln](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/rag/chemicals/v1/de.html) · [Video herunterladen](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/rag/chemicals/v1/de.mp4)

{% hint style="info" %}
Die Beispiele auf dieser Seite verwenden **erfundene Demo-Daten**: 30 fiktive Dokumente für diese Branche. Firmennamen, Dokumentnummern und Werte sind ausgedacht.
{% endhint %}

## Was die Vorlage bietet

Ein Administrator schaltet die Vorlage dieser Branche unter **Company Brain** → **Einstellungen** → **Organisation** → **Branchenvorlagen** ein. Siehe [Aufgaben und wo Sie sie finden](../tasks-and-where-to-find-them.md#eine-branchenvorlage-einschalten-administrator). Die Karte zeigt dann „An“ und „3 Agenten · 3 Wissensbasen“.

**Wissensdatenbanken** (in sie laden Sie Ihre Dokumente hoch):

* Sicherheitsdatenblätter und Stoffdaten
* Chargen und Zertifikate
* Compliance und Fristen

**Agenten** (Sie wählen einen unter **Eigene Agenten** im Chat):

* SDB-Prüfer
* Rechnungsabgleich Chemie
* Wochenbericht Fristen und Zertifikate

Die Namen und Beschreibungen kommen mit der Vorlage. Sie werden in der Sprache der Person angelegt, die die Vorlage einschaltet; hier stehen die deutschen Namen. Dieselben Namen erscheinen unter **Wissensdatenbank** und in der Agentenauswahl im Chat.

## Beispielfragen aus dem Demo-Satz

| Frage | Antwort |
| --- | --- |
| Welcher Wert gilt aktuell für Mengenschwelle bei Prüfbericht PB-2601-4654? | 161 t laut Version 2. Version 1 nannte 285 t und gilt nicht mehr. Beide Dateien sind verlinkt. |
| Gibt es widersprüchliche Angaben zum Wassergehalt bei Charge CH-2601-6586? | Ja: 0,93 % im Original und 1,36 % in der Kopie, jeweils mit Dateinamen. |
| Ist Spezifikation SP-2601-6995 heute (23.11.2026) noch gültig? | Nein. Das Dokument nennt „gültig bis 27.05.2025“. |

Sie können auf Deutsch, Englisch oder Französisch fragen. In unseren Tests folgte die Antwort der Sprache der Frage, gleich in welcher Sprache das Dokument geschrieben war.

## Was bei Ihnen bleibt

* **Prüfung:** Jede Antwort nennt ihre Quelle. Öffnen Sie sie und lesen Sie die Stelle, bevor Sie handeln. Steht etwas nicht in Ihren Dokumenten, sagt der Assistent „nicht in den Unterlagen“.
* **Kontrolle:** Die Vorlage ist aus, bis Ihr Administrator sie einschaltet. Beim Ausschalten verschwinden die Assistenten; Ihre Dokumente bleiben.
* **Trennung:** Dokumente und Antworten sind je Organisation getrennt.
* **Entscheidung:** Der Assistent schlägt nach und vergleicht. Freigeben, Zahlen und Bewerten bleiben bei Ihren Fachleuten. Er gibt keine Rechtsberatung.

## Am Demo-Satz nicht getestet

Der Rechnungsabgleich und das abschnittsweise Lesen von Sicherheitsdatenblättern (Abschnitte 1 bis 16) wurden am Demo-Satz nicht getestet. Der Assistent ist eine Nachschlagehilfe: Er ersetzt weder das Sicherheitsdatenblatt noch eine Gefährdungsbeurteilung und gibt keine Rechtsberatung.

Wie gut der Assistent mit Ihren Dokumenten arbeitet, etwa mit langen Verträgen, Handschrift, Stempeln oder schlechten Kopien, zeigt nur ein Pilot mit Ihren eigenen Dokumenten. Siehe [Was Company Brain kann und was nicht](../what-it-can-and-cannot-do.md).
