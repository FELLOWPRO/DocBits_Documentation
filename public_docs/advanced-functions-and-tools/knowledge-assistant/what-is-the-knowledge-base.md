# Was ist die DocBits Wissensdatenbank?

Die **DocBits Wissensdatenbank** ist Ihre eigene Bibliothek in Company Brain. Sie legen Dokumente hinein, und der Assistent beantwortet Fragen genau aus diesen Dokumenten. Jede Antwort nennt das Dokument, aus dem sie stammt, und ein Klick öffnet dieses Dokument neben der Antwort an der Stelle, an der die Information gefunden wurde.

<figure><img src="../../.gitbook/assets/knowledge-base-overview-de.png" alt="Übersicht in drei Spalten: Dokumente hinzufügen, Fragen stellen, Quelle prüfen. Jede Spalte zeigt drei Schritte."><figcaption><p>Die Wissensdatenbank in drei Schritten: Dokumente hinein, in Alltagssprache fragen, jede Antwort zeigt ihre Quelle.</p></figcaption></figure>

## Kurz gesagt

* **Was sie ist:** eine Sammlung Ihrer eigenen Dokumente, die der Assistent durchsuchen kann. Sie können mehrere Wissensdatenbanken anlegen, zum Beispiel eine je Thema oder Abteilung.
* **Wofür sie da ist:** Informationen in Verträgen, Richtlinien, Lieferscheinen und anderen Dokumenten finden, indem Sie eine Frage stellen, statt Dateien zu durchsuchen.
* **Wie sie funktioniert:** DocBits liest jedes Dokument, macht es durchsuchbar und antwortet mit dem Dokument als Quelle.
* **Was sie nicht ist:** ein Archiv, ein Berichtswerkzeug oder ein Entscheider (siehe unten).

## Was Sie hineinlegen können

* **Dateien:** PDF, gescanntes PDF, Word, Excel, Markdown, Text und Fotos. Auf dem Bildschirm steht ein Maximum von 50 MB je Datei.
* **Ganze Ordner:** Die Ordnerstruktur bleibt erhalten.
* **Selbst geschriebener Text:** Mit **Online bearbeiten** schreiben Sie ein Markdown-Dokument direkt in der Wissensdatenbank.
* **Dokumente, die DocBits bereits hält,** zum Beispiel Rechnungen: Verwenden Sie **Aus DocBits**, statt sie erneut hochzuladen.

{% hint style="warning" %}
Jeder, der eine Wissensdatenbank öffnen kann, kann den Inhalt der hinzugefügten Dokumente lesen, auch wenn er sie in DocBits nicht öffnen kann. Fügen Sie nur Dokumente hinzu, die alle Leser der Wissensdatenbank sehen dürfen.
{% endhint %}

## Was mit einem Dokument geschieht

1. DocBits **liest** es. Gescannte PDFs werden per Texterkennung gelesen.
2. Der Text wird in **Abschnitte geteilt**. Sie können die Abschnitte ansehen und korrigieren (**Abschnitte anzeigen**).
3. Das Dokument wird **durchsuchbar**. Die Spalte Status zeigt Abgeschlossen, Fehlgeschlagen oder Möglicherweise hängend.

Sie ordnen Dokumente mit Ordnern und Tags, und Sie können je Dokument bis zu 20 eigene Felder anlegen.

## So nutzen Sie sie

1. Öffnen Sie **Company Brain** → **Chat**, wählen Sie einen Agenten und stellen Sie Ihre Frage in eigenen Worten.
2. Lesen Sie die Antwort und klicken Sie auf den Quellenverweis darunter. Das Dokument öffnet sich neben der Antwort an der Stelle, an der die Information gefunden wurde.
3. Steht die Information nicht in Ihren Dokumenten, sagt der Assistent das („nicht in den Dokumenten“), statt einen Wert zu erfinden.

Die Antwort folgt der Sprache Ihrer Frage, auch wenn das Dokument in einer anderen Sprache geschrieben ist.

## Was sie nicht ist

* Sie ist **kein Archiv.** Ihr Archiv oder Dokumentenmanagementsystem bleibt der Ort für Originale.
* Sie **ersetzt keine Berichte und Dashboards** in DocBits. Summen, Listen und Filter über viele Dokumente kommen aus dem DocBits-Dashboard und den extrahierten Feldern.
* Sie gibt **keine Rechtsberatung** und trifft keine Freigabe-, Zahlungs- oder Compliance-Entscheidung.
* Sie ist **kein validiertes System.** Öffnen Sie die Quelle und prüfen Sie den Wert, bevor Sie entscheiden.

## Technischer Hintergrund

Technisch arbeitet die Wissensdatenbank mit Retrieval-Augmented Generation (RAG): Dokumente werden in Abschnitte geteilt und indexiert; zu jeder Frage werden die am besten passenden Abschnitte gesucht und dem Sprachmodell als Grundlage für seine Antwort übergeben.

## Nächste Schritte

[Company Brain](README.md) · [Aufgaben und wo Sie sie finden](tasks-and-where-to-find-them.md) · [Was Company Brain kann und was nicht](what-it-can-and-cannot-do.md)
