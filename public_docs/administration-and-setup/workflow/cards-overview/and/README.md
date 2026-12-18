# Und

Die Aufnahmen zeigen die deutsche Und-Kartenauswahl. Einzelne Platzhalter wie **Search Pattern**, **data** und **Statuscode** sowie einige Sätze der Angebotspreis-Karten sind im Produkt noch englisch.

Verwenden Sie eine **And**-Karte, um zu entscheiden, ob ein Workflow nach seinem **When**-Auslöser fortgesetzt werden soll. Fügen Sie die erforderlichen Prüfungen vor der Aktion **Then** hinzu. Auf jeder Karte werden die auszufüllenden Felder angezeigt, z. B. **Operator**, **Field Name** oder **Value**; die Screenshots zeigen die verfügbaren Kartenvorlagen, keine abgeschlossenen Regeln.

Wählen Sie im **Workflow Builder** unter **And...** **Add Card** aus. Wählen Sie links eine Kategorie oder geben Sie einen Kartennamen in **Search Card** ein. Wählen Sie eine Kartenvorschau aus, um sie dem Workflow hinzuzufügen. Sie können durch die Vorschauliste scrollen, um weitere Karten anzuzeigen. Verwenden Sie **×**, um die Auswahl zu schließen, ohne eine andere Karte auszuwählen. Speichern Sie den Workflow nach der Konfiguration der Karten. Siehe [Workflow](../..) für die umgebenden Schritte **When**, **And** und **Then**.

## Vergleichen Sie mit der Bestellung

Verwenden Sie diese Karten, um Bestell- oder Rechnungsdaten mit einer Bestellung zu vergleichen, z. B. Stückpreis, versprochenes Lieferdatum, Gebühren oder Menge. Wählen Sie die Felder, den Operator und alle Toleranzen aus, die für die ausgewählte Karte erforderlich sind. Die einzelnen Karten finden Sie unter [Mit Bestellung vergleichen](../../and/compare-with-purchase-order).

<figure><img src="../../../../.gitbook/assets/workflow-card-qa-20261021-category-72e8f3204ac8-de.png" alt="Verfügbare Karten der ausgewählten Kategorie. Füllen Sie die Platzhalter vor der Verwendung aus. Einzelne Beschriftungen dieser Kartenversion sind in der Oberfläche noch unübersetzt oder fachlich ungenau. Die Erläuterungen auf dieser Seite verwenden die passenden Begriffe."><figcaption><p>Verfügbare Karten der ausgewählten Kategorie. Füllen Sie die Platzhalter vor der Verwendung aus. Einzelne Beschriftungen dieser Kartenversion sind in der Oberfläche noch unübersetzt oder fachlich ungenau. Die Erläuterungen auf dieser Seite verwenden die passenden Begriffe.</p></figcaption></figure>

## Dokumentfeld

Wählen Sie diese Kategorie, um zu prüfen, ob ein Kontrollkästchen aktiviert ist, einen Feldstatus abzufragen, ein Feld mit einem Wert zu vergleichen oder zwei Felder zu vergleichen. Füllen Sie die Platzhalter **Field Name** und **Operator** auf der ausgewählten Karte aus. Manche Vergleiche verlangen auch eine Toleranz. Siehe [Dokumentfeld](../../and/document-field).

<figure><img src="../../../../.gitbook/assets/workflow-card-qa-20261021-category-833c7249ffc8-de.png" alt="Verfügbare Karten der ausgewählten Kategorie. Füllen Sie die Platzhalter vor der Verwendung aus."><figcaption><p>Verfügbare Karten der ausgewählten Kategorie. Füllen Sie die Platzhalter vor der Verwendung aus.</p></figcaption></figure>

## Datum und Uhrzeit

Verwenden Sie **Date & Time**, um ein Datum oder eine Uhrzeit mit einem Bereich zu vergleichen, oder vergleichen Sie **Today** mit einem ausgewählten Datum. Wählen Sie den **Operator** und die Datumswerte auf der Karte aus. Siehe [Datum und Uhrzeit](../../and/date-and-time).

<figure><img src="../../../../.gitbook/assets/workflow-card-qa-20261021-category-1ee68574d713-de.png" alt="Verfügbare Karten der ausgewählten Kategorie. Füllen Sie die Platzhalter vor der Verwendung aus."><figcaption><p>Verfügbare Karten der ausgewählten Kategorie. Füllen Sie die Platzhalter vor der Verwendung aus.</p></figcaption></figure>

## Dokument

Verwenden Sie diese Karten, wenn ein Workflow vom **document type** oder von der **sub-organization** abhängen soll. Wählen Sie den auf der Karte genannten Typ oder die Organisation aus. Siehe [Dokument](../../and/document).

<figure><img src="../../../../.gitbook/assets/workflow-card-qa-20261021-category-3c1a15fa2e11-de.png" alt="Verfügbare Karten der ausgewählten Kategorie. Füllen Sie die Platzhalter vor der Verwendung aus."><figcaption><p>Verfügbare Karten der ausgewählten Kategorie. Füllen Sie die Platzhalter vor der Verwendung aus.</p></figcaption></figure>

## Logik

Diese Kategorie umfasst Prüfungen anhand einer Entscheidungstabelle, einer HTTPS-Antwort, der Modulverfügbarkeit, eines angegebenen Artikelpreises, eines Zufallswerts oder zweier Werte. Öffnen Sie die jeweilige Karte und füllen Sie die benannten Platzhalter aus; beispielsweise fragt die HTTPS-Karte nach einer URL, einer Methode und einem akzeptierten Statuscode. Siehe [Logik](../../and/logic).

<figure><img src="../../../../.gitbook/assets/workflow-card-qa-20261021-category-6b17199fc268-de.png" alt="Verfügbare Karten der ausgewählten Kategorie. Füllen Sie die Platzhalter vor der Verwendung aus. Einzelne Beschriftungen dieser Kartenversion sind in der Oberfläche noch unübersetzt oder fachlich ungenau. Die Erläuterungen auf dieser Seite verwenden die passenden Begriffe."><figcaption><p>Verfügbare Karten der ausgewählten Kategorie. Füllen Sie die Platzhalter vor der Verwendung aus. Einzelne Beschriftungen dieser Kartenversion sind in der Oberfläche noch unübersetzt oder fachlich ungenau. Die Erläuterungen auf dieser Seite verwenden die passenden Begriffe.</p></figcaption></figure>

## Status

Verwenden Sie **Status**, um zu prüfen, ob ein Dokument einen ausgewählten Status hat oder ob sich sein Status in einem ausgewählten Satz befindet. Wählen Sie in der Karte den **Operator** und **Status**. Siehe [Status](../../and/status).

<figure><img src="../../../../.gitbook/assets/workflow-card-qa-20261021-category-ff11a606e5a1-de.png" alt="Verfügbare Karten der ausgewählten Kategorie. Füllen Sie die Platzhalter vor der Verwendung aus."><figcaption><p>Verfügbare Karten der ausgewählten Kategorie. Füllen Sie die Platzhalter vor der Verwendung aus.</p></figcaption></figure>

## Tabelle

Diese Karten untersuchen Dokumenttabellenzeilen. Zu den sichtbaren Optionen gehören Datumsprüfungen, Textmuster, Haltbarkeit und Vergleiche zwischen Spalten. Wählen Sie den Tabellennamen und den Spaltennamen aus, bevor Sie einen Operator oder ein Muster auswählen. Siehe [Tabelle](../../and/table).

<figure><img src="../../../../.gitbook/assets/workflow-card-qa-20261021-category-526dc164847b-de.png" alt="Verfügbare Karten der ausgewählten Kategorie. Füllen Sie die Platzhalter vor der Verwendung aus. Einzelne Beschriftungen dieser Kartenversion sind in der Oberfläche noch unübersetzt oder fachlich ungenau. Die Erläuterungen auf dieser Seite verwenden die passenden Begriffe."><figcaption><p>Verfügbare Karten der ausgewählten Kategorie. Füllen Sie die Platzhalter vor der Verwendung aus. Einzelne Beschriftungen dieser Kartenversion sind in der Oberfläche noch unübersetzt oder fachlich ungenau. Die Erläuterungen auf dieser Seite verwenden die passenden Begriffe.</p></figcaption></figure>

## Vergleichen Sie mit dem Angebotspreis

Verwenden Sie diese Karten, um einen Artikel mit den angegebenen Preisdaten zu vergleichen. Die sichtbaren Auswahlmöglichkeiten umfassen Artikel-ID, Lieferantentyp, Lieferantenartikel-ID, Stückpreis und Maßeinheit. Der **Operator** und die Datenplatzhalter hängen von der von Ihnen ausgewählten Karte ab.

<figure><img src="../../../../.gitbook/assets/workflow-card-qa-20261021-category-4a7af1d99c73-de.png" alt="Verfügbare Karten der ausgewählten Kategorie. Füllen Sie die Platzhalter vor der Verwendung aus. Einzelne Beschriftungen dieser Kartenversion sind in der Oberfläche noch unübersetzt oder fachlich ungenau. Die Erläuterungen auf dieser Seite verwenden die passenden Begriffe."><figcaption><p>Verfügbare Karten der ausgewählten Kategorie. Füllen Sie die Platzhalter vor der Verwendung aus. Einzelne Beschriftungen dieser Kartenversion sind in der Oberfläche noch unübersetzt oder fachlich ungenau. Die Erläuterungen auf dieser Seite verwenden die passenden Begriffe.</p></figcaption></figure>

## Zuweisung

Verwenden Sie **Assignee**, wenn die Bedingung vom zugewiesenen Benutzer oder der zugewiesenen Gruppe abhängt. Wählen Sie, ob Sie mit einem Benutzer oder einer Gruppe oder einem ausgewählten Satz vergleichen möchten. Siehe [Beauftragter](../../and/assignee).

<figure><img src="../../../../.gitbook/assets/workflow-card-qa-20261021-category-08cbb6fd429c-de.png" alt="Verfügbare Karten der ausgewählten Kategorie. Füllen Sie die Platzhalter vor der Verwendung aus."><figcaption><p>Verfügbare Karten der ausgewählten Kategorie. Füllen Sie die Platzhalter vor der Verwendung aus.</p></figcaption></figure>

[Detaillierte Angebotsvergleichskarten und Beliebige/Alle-Verhalten](../quote-comparison-guide.md).
