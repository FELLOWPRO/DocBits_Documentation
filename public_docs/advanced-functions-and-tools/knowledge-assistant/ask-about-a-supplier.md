# Zu einem Lieferanten fragen und den Beleg als Nachweis erhalten

Bevor Sie eine Rechnung bezahlen, einen Preis verhandeln oder einem Lieferanten antworten, möchten Sie wissen, was vereinbart wurde. In **Company Brain** fragen Sie in einfachen Worten, zum Beispiel: „Welche Zahlungsfrist und welches Skonto gelten für Lieferant X?“ Sie erhalten den Wert **und** das Dokument und die Klausel, aus denen er gelesen wurde. Enthalten Ihre Dokumente die Antwort nicht, sagt der Assistent das, statt zu raten.

{% hint style="info" %}
Die Beispiele auf dieser Seite verwenden **erfundene Demo-Dokumente**: fiktive Lieferanten, Vertragsnummern und Werte. Das hier beschriebene Verhalten haben wir am 2. Dezember 2026 auf unserer DocBits-Local-Testinstallation gemessen. Wie sich der Assistent mit Ihren Dokumenten verhält, sagt diese Seite nicht. Siehe [Was Company Brain kann und was nicht](what-it-can-and-cannot-do.md).
{% endhint %}

## Was Sie bekommen

* **Den Wert, nach dem Sie gefragt haben**, zum Beispiel die Zahlungsfrist, das Skonto, den Mengenrabatt, den Jahresbonus, die Preisanpassungsklausel oder die Kündigungsfrist.
* **Die Fundstelle.** Die Antwort nennt die Klausel (zum Beispiel „§ 3 Zahlungsbedingungen“) und zeigt das Dokument als kleinen Chip. Klicken Sie auf den Chip: Das Dokument öffnet sich neben dem Chat, und Sie können die Stelle selbst lesen.
* **Ein ehrliches „nicht gefunden“.** Gibt es in Ihrer Wissensdatenbank keinen Vertrag zum Lieferanten, sagt die Antwort das und erfindet keine Bedingung.

<figure><img src="../../.gitbook/assets/ka-supplier-answer-en.png" alt="Chat-Antwort zur Zahlungsfrist eines Lieferanten: netto innerhalb von 30 Tagen, 3 Prozent Skonto innerhalb von 14 Tagen, mit genannter Klausel und dem Vertragsdokument als Quellenchip"><figcaption><p>Der Wert, die Klausel und der Vertrag als Quelle: Klicken Sie auf den Chip, um das Dokument zu öffnen. Die Bildschirmfotos zeigen die englische Oberfläche.</p></figcaption></figure>

## Was Sie zuerst brauchen

1. **Die Verträge sind hochgeladen.** Laden Sie Rahmenverträge, Lieferverträge, Preislisten und Nachträge in eine Wissensdatenbank hoch (PDF, gescanntes PDF, Word, Excel, Text). Scans werden per Texterkennung gelesen. Siehe [Aufgaben und wo Sie sie finden](tasks-and-where-to-find-them.md).
2. **Nennen Sie den Lieferanten und die Vertragsnummer** im Dateinamen oder in der ersten Zeile des Dokuments. Der Assistent findet dann den richtigen Vertrag schneller.
3. **Optional:** Ein Administrator kann die [Branchenvorlage für Handel](industry-templates/trade.md) einschalten. Sie legt eine Wissensdatenbank „Lieferantenverträge und Konditionen“ und den Assistenten **Konditionen-Prüfer** an, die genau auf diese Fragen eingerichtet sind.

## So fragen Sie

1. Öffnen Sie **Company Brain** → **Chat**.
2. Wählen Sie unter dem Eingabefeld einen Agenten. Für einen einzelnen Wert genügt **Quick Answer** (angezeigt als **Standard**). Für eine Frage, die mehrere Schritte braucht, wählen Sie **Smart Reasoning** (angezeigt als **Thorough**) oder den Assistenten Ihrer Branchenvorlage. Siehe [Den richtigen Agenten wählen](choose-the-right-agent.md).
3. Sagen Sie dem Assistenten, **welche Wissensdatenbank er nutzen soll**: Tippen Sie im Eingabefeld **@** und wählen Sie die Wissensdatenbank. Ein Assistent einer Branchenvorlage nutzt bereits seine eigenen Wissensdatenbanken.
4. Fragen Sie zu **einem Lieferanten** und nennen Sie ihn so, wie er im Vertrag steht.

Beispiele für Fragen:

* „Welche Zahlungsfrist und welches Skonto setzt der Rahmenvertrag mit Lieferant X? Nennen Sie die Klausel.“
* „Welchen Jahresbonus gewährt Lieferant X ab 500.000 Euro Jahresumsatz?“
* „Unter welcher Bedingung darf Lieferant X seine Preise anpassen?“
* „Wie lang ist die Kündigungsfrist des Liefervertrags mit Lieferant X?“

## Wenn die Antwort „nicht gefunden“ lautet

Enthalten Ihre Dokumente keinen Vertrag zum Lieferanten, sagt Ihnen der Assistent das. Das ist ein nützliches Ergebnis: Es zeigt, dass das Dokument fehlt, nicht dass keine Bedingung existiert.

<figure><img src="../../.gitbook/assets/ka-supplier-not-in-documents-en.png" alt="Chat-Antwort, dass in der Wissensdatenbank kein Vertrag zum Lieferanten gefunden wurde und die Zahlungsfrist deshalb nicht belegt werden kann"><figcaption><p>Kein Vertrag zu diesem Lieferanten in der Wissensdatenbank: Der Assistent sagt das und nennt keine Bedingung.</p></figcaption></figure>

Prüfen Sie dann:

* Ist der Vertrag hochgeladen, und zwar in der Wissensdatenbank, die Sie mit **@** gewählt haben?
* Nennen der Dateiname oder die erste Zeile den Lieferanten so, wie Sie ihn geschrieben haben?
* Ist das Dokument ein Scan? Warten Sie, bis sein Status **Abgeschlossen** ist.

## So lesen Sie die Antwort

* **Wert und Klausel.** Lesen Sie die Zahl zusammen mit der Klausel. Ein Skonto „von 3 %“ ohne die Bedingung „innerhalb von 14 Tagen“ ist nicht die ganze Bedingung.
* **Mehrere Fassungen.** Gibt es ein Dokument in zwei Fassungen, nennt der Assistent den Wert der neueren Fassung und sagt, welche er ersetzt hat. Widersprechen sich zwei Dokumente, nennt er beide Werte mit ihren Quellen.
* **Quellenchip.** Öffnen Sie immer die Quelle, bevor Sie nach einer Zahl handeln, vor allem bei Scans.

## Grenzen

* Der Assistent kennt nur, **was Sie hochgeladen haben**. Ihre ERP-Stammdaten und Verträge, die nicht in der Wissensdatenbank liegen, kennt er nicht.
* Er **schlägt nach und vergleicht**. Er gibt nichts frei, zahlt nichts, kündigt nichts und gibt keine Rechtsberatung.
* Bei schlechten Scans, Handschrift oder Stempeln kann die Texterkennung eine Zahl falsch lesen. Öffnen Sie die Quelle und prüfen Sie.

## Verwandte Seiten

* [Eine Rechnung gegen den Vertrag prüfen](check-invoice-against-contract.md)
* [Company Brain für Handel](industry-templates/trade.md)
* [Den richtigen Agenten wählen](choose-the-right-agent.md)
