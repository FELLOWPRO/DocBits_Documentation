# Modelle, Grenzen und Glossar

Diese Seite erklärt, was Company Brain zum Lesen, Suchen und Antworten nutzt, was der Wissensgraph nicht kann und welche Begriffe in diesem Bereich vorkommen.

## Was Company Brain nutzt

Company Brain arbeitet mit Modellen verschiedener Aufgaben. Die Plattform stellt sie bereit.

| Aufgabe | Was es tut |
| --- | --- |
| **Embedding-Modell** | Wandelt Text in Zahlen um, damit ähnliche Textstellen gefunden werden. Es wird beim Lesen der Dokumente und bei Ihrer Frage benutzt |
| **Reranking-Modell** | Sortiert die gefundenen Textstellen danach, wie gut sie die Frage beantworten |
| **Chat-Modell** | Schreibt die Antwort. Es liest außerdem Dokumente, um die Verbindungsarten des Wissensgraphen vorzuschlagen |
| **Bildmodell** | Liest Fotos und Bilder in Dokumenten |

Fragen zum Verarbeitungsort, zum eingesetzten Sprachmodell und zu Auftragsverarbeitungsverträgen werden für Ihre Umgebung verbindlich in Ihrem Angebot beantwortet. Diese Dokumentation macht dazu keine Aussage.

## Wo der Wissensgraph liegt

Die Verbindungen des Wissensgraphen liegen im selben Suchsystem wie Ihre Dokumente (OpenSearch). Das Prüfen der Verbindungsarten ([Verbindungsarten prüfen](review-connection-types.md)) und die Quellen ([Festlegen, woher eine Verbindung kommt](set-connection-source.md)) arbeiten mit diesem Speicher. Nutzt eine Wissensdatenbank einen anderen Graphspeicher, wird die Prüfung nicht angeboten.

## Grenzen

* **Ausgeblendet bis zur Freigabe.** Ist **Neue Verbindungsarten automatisch finden** eingeschaltet, erscheinen neue Verbindungsarten in Suche und Chat erst, wenn jemand sie freigibt.
* **Nur neue Dokumente.** Das Einschalten der Einstellung und das Speichern einer Quellenregel gelten für Dokumente, die danach gelesen werden. Vorhandene Verbindungen ändern sich nicht.
* **Eine Quelle je Dokument.** Ein Dokument zählt als Dokument, DocBits-Beleg, Tabelle oder Wiki-Seite, nie als zwei zugleich.
* **Vorschläge hängen vom Modell ab.** Welche Verbindungsarten vorgeschlagen werden, hängt vom Sprachmodell und von Ihren Dokumenten ab. Die Namen können von Dokument zu Dokument abweichen („stellt aus“, „hat ausgestellt“). Mit **Ist dasselbe wie …** führen Sie sie zusammen.
* **Regeln nach Eintragsart** hängen von der Art ab, die das Modell benennt. Sie sind weniger genau als Regeln auf Verbindungsarten.
* **Umfang.** Die Prüfung listet höchstens die 100 häufigsten Arten je Liste. Die Liste der freigegebenen Arten fasst höchstens 50 Arten.
* **Wer entscheidet.** Nur Personen, die die Wissensdatenbank bearbeiten dürfen, können prüfen und entscheiden.

## Glossar

| Begriff | Bedeutung |
| --- | --- |
| **Wissensdatenbank** | Eine Sammlung von Dokumenten, zu der Sie Fragen stellen können |
| **Wissensgraph** | Die in den Dokumenten gefundenen Dinge (Einträge) und die Verbindungen zwischen ihnen |
| **Eintrag** | Ein Ding im Graphen, zum Beispiel eine Firma, eine Rechnung oder eine Bestellung |
| **Art von Eintrag** | Was ein Eintrag ist, zum Beispiel „Bestellung“ oder „Lieferant“. Sie kann für eine Quellenregel genutzt werden |
| **Verbindung** | Eine Beziehung zwischen zwei Einträgen, zum Beispiel „Müller GmbH stellt Rechnung RE-2291 aus“ |
| **Verbindungsart** | Die Art einer Verbindung, zum Beispiel „stellt aus“ |
| **Freigegeben, abgelehnt** | Ihre Entscheidung über eine vorgeschlagene Verbindungsart. Abgelehnte Arten sind ausgeblendet und werden nicht erneut vorgeschlagen |
| **Quelle** | Wo eine Verbindung gefunden wurde: Dokument, DocBits-Beleg, Tabelle oder Wiki |
| **Unterorganisation** | Ein Teil Ihrer Organisation in DocBits. Wissensdatenbanken und Dokumente gehören zu Unterorganisationen. Siehe [Was Company Brain kann und was nicht](what-it-can-and-cannot-do.md) |
| **CROSS** | Die Sicht über alle Unterorganisationen. Sie ist schreibgeschützt, und Chats bleiben privat. Um eine Wissensdatenbank anzulegen oder Dokumente hochzuladen, wählen Sie zuerst eine Unterorganisation |
