# Negatief teken instellen voor creditnota's

### Overzicht

De instelling **Negatief teken instellen voor creditnota's** (Set Negative Sign for Credit Notes) zorgt ervoor dat **creditnota's** met **negatieve bedragen** worden opgeslagen. Een creditnota draait een deel van een factuur terug of betaalt het terug, dus in de boekhouding moeten de waarden de totalen verlagen — oftewel negatief zijn. Wanneer deze instelling aan staat, past DocBits dat negatieve teken automatisch toe.

Als de instelling voor uw organisatie nooit is opgeslagen, behandelt de verwerking van DocBits haar als **aan**. De schakelaar op de pagina kan toch als uit worden getoond tot u hem zelf instelt. Als de tekenverwerking voor uw boekhouding van belang is, zet de schakelaar dan expliciet.

### Wat doet het?

Wanneer een document wordt herkend als een **creditnota**, zet DocBits de bedragen tijdens de verwerking automatisch om in negatieve waarden. Dit betreft de geldvelden, waaronder de nettobedragen, btw-bedragen en totalen (bijvoorbeeld nettobedrag, btw-bedrag, totaal btw-bedrag, totaal nettobedrag en totaalbedrag).

* **Ingeschakeld** — Wanneer het factuurtype van een document **credit note** is, worden de bedragen negatief gemaakt (bijvoorbeeld `150,00` wordt `-150,00`). Wordt het factuurtype teruggezet naar **invoice**, dan herstelt DocBits de positieve bedragen, zodat een verkeerd geclassificeerd document geen verouderde minstekens behoudt.
* **Uitgeschakeld** — De bedragen blijven precies zoals ze uit het document zijn gelezen, zonder tekenwijziging.

{% hint style="info" %}
De regel geldt voor documenten van het documenttype Invoice en hangt af van de waarde van het veld factuurtype (waarde **credit note** of **invoice**). Documenten zonder herkend factuurtype blijven ongewijzigd.
{% endhint %}

### Voordelen

* **Correcte boekhouding**: Creditnota's verlagen saldi, dus negatieve waarden zijn wat uw boekhoud- en ERP-systemen verwachten.
* **Geen handmatig bewerken**: Uw team hoeft het teken niet bij elke creditnota met de hand om te draaien.
* **Consistentie**: Elke creditnota wordt in uw hele organisatie op dezelfde manier behandeld.

### Hoe te gebruiken

1. Ga naar **Instellingen**.
2. Selecteer **Documentverwerking**.
3. Selecteer **Module** en open **Document Integration**.
4. Open de sectie **Documenttype**.
5. Zoek **Negatief teken instellen voor creditnota's** en zet de schakelaar aan of uit.

### Wanneer deze functie gebruiken

* **Laat ingeschakeld** als uw boekhoud- of ERP-systeem verwacht dat creditnota's met negatieve bedragen binnenkomen. Risico: de instelling wijzigt de geboekte bedragen; controleer dus het factuurtype van uw documenten voordat u haar wijzigt.
* **Schakel uit** alleen als uw downstream-systeem het teken al zelf afhandelt of verwacht dat bedragen van creditnota's positief blijven.

## Verkeerd documenttype?

Deze instelling is afhankelijk van een correcte classificatie van creditnota's. Als een eDoc als Invoice wordt opgeslagen, controleer dan eerst de transformatie, Extraction Paths en latere scripts. Volg de [handleiding voor het oplossen van classificatieproblemen](../../global-settings/document-types/edi/credit-note-recognized-as-invoice.md) voordat u tekens van bedragen wijzigt of bestaande documenten opnieuw start.
