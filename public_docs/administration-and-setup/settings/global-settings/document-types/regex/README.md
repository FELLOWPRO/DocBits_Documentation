# Reguläre Ausdrücke (Regex)

Ein regulärer Ausdruck (Regex) beschreibt ein Textmuster, zum Beispiel ein Wort wie „Gutschrift“ oder die Form einer Bestellnummer. DocBits verwendet reguläre Ausdrücke an zwei Stellen: zum Klassifizieren von Dokumenten mit dem Regex-Manager und in Skripten, um Werte zu lesen oder zu bereinigen.

## Dokumente mit dem Regex-Manager klassifizieren

Der Regex-Manager klassifiziert ein Dokument, indem er dessen Text nach einem Muster durchsucht. Passt das Muster, erhält das Dokument den Dokumenttyp (und bei einem Herkunftsmuster die Herkunft), zu dem das Muster gehört. Ein Muster für „Gutschrift“ kann ein Dokument zum Beispiel als Gutschrift klassifizieren.

Sie arbeiten damit, wenn Sie einen eigenen Dokumenttyp anlegen: Wählen Sie im Anlageschritt **Regex** statt **Auto**. Auf den Dokumenttypkarten gibt es keinen eigenen Regex-Eintrag. Die Schritte sind unter [Regex-Manager](../../../../setup/document-types/regex-manager.md) beschrieben.

## Reguläre Ausdrücke in Skripten verwenden

Skripte können Text mit den Funktionen `re_search`, `re_sub` und `re_findall` suchen und ersetzen, zum Beispiel um eine Bestellnummer aus dem Dokumenttext zu extrahieren oder unerwünschte Zeichen aus einer Rechnungsnummer zu entfernen. Siehe [Hilfsfunktionen](../script/scripting-in-docbits/utility-functions.md) und [Skripting in DocBits](../script/scripting-in-docbits/README.md).

## Muster schreiben und testen

1. Notieren Sie, was das Muster finden muss, und sammeln Sie echte Beispiele, auch Werte, die **nicht** passen dürfen.
2. Halten Sie das Muster so einfach wie möglich. Verwenden Sie `\d` für eine Ziffer, `\w` für einen Buchstaben, eine Ziffer oder einen Unterstrich, `\s` für ein Leerzeichen, `.` für ein beliebiges Zeichen, `?` für null oder einmal, `+` für einmal oder öfter und `*` für beliebig viele Wiederholungen. Maskieren Sie Sonderzeichen wie `.` mit einem Backslash, wenn Sie das Zeichen selbst meinen.
3. Seien Sie spezifisch genug, um Fehltreffer zu vermeiden, zum Beispiel `Bestellnummer:\s*(\d+)` statt `\d+`.
4. Testen Sie mit Dokumenten verschiedener Lieferanten und Layouts, bevor Sie sich auf das Muster verlassen. Testen Sie in einer Kundenumgebung zuerst in einer Testorganisation.
5. Dokumentieren Sie, wofür das Muster gedacht ist, damit Kollegen es pflegen können.

Passt ein Muster auf zu viel, prüfen Sie gierige Teile wie `.*` und machen Sie sie spezifischer. Passt es auf nichts, prüfen Sie Leerzeichen, Zeilenumbrüche und Sonderzeichen im Text des Dokuments.
