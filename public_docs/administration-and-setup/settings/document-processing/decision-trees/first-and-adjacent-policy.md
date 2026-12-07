# Erste & Angrenzende

Diese Policy ist für Genehmigungsketten auf Basis einer Kostenstelle und eines Anforderers gedacht. Sie gibt zwei Ergebnisse zurück: das Ergebnis der ersten Regel, deren Bedingungen zutreffen, und das Ergebnis einer zweiten Regel, die über den **Anforderer (requisitioner)** mit der ersten verknüpft ist.

So funktioniert es:

1. Die Regeln werden von oben nach unten geprüft. Die erste Regel, deren Bedingungen alle zutreffen, liefert das erste Ergebnis, typischerweise einen Benutzer.
2. DocBits sucht dann eine Regel, die eine Bedingung auf das Feld **requisitioner** hat, deren Wert der von der ersten Regel zurückgegebene Benutzer ist und deren übrige Bedingungen ebenfalls zutreffen. Ihr Ergebnis wird das zweite Ergebnis, zum Beispiel der nächste Genehmiger in der Kette.
3. Trifft in Schritt 1 keine Regel zu, meldet der Entscheidungsbaum, dass für Kostenstelle und Benutzer keine passenden Bedingungen gefunden wurden.

Da die Policy von den Feldern **requisitioner** und Kostenstelle abhängt, verwenden Sie sie nur für Genehmigerketten-Bäume dieser Art. Für alle anderen Entscheidungen verwenden Sie [Erste](first-policy.md), [Regelreihenfolge](rule-order-policy.md) oder eine andere Policy.

Um die erste zutreffende Regel und einfach die Regel direkt darunter zu erhalten, verwenden Sie stattdessen die Policy **First & Next**.
