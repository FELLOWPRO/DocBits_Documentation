# Scripts testen

Een script wijzigt documentgegevens automatisch. Een foutief script kan verkeerde waarden schrijven in elk document van een documenttype, dus test elk script voordat het op echte documenten draait. Dit is vooral belangrijk in klantomgevingen zoals sandbox, demo en productie.

De scripteditor heeft geen knop **Test**. U test een script door echte of testdocumenten te verwerken, zoals hieronder beschreven.

## Een script testen

1. **Werk eerst in een testorganisatie of ontwikkelomgeving.** Probeer een nieuw script niet uit in productie.
2. **Houd het script inactief terwijl u test.** Maak het script of een concept van de gewijzigde versie aan en laat het inactief, of schakel het uit. Zie [Scripts activeren en beheren](script-activation-and-management.md): een gepubliceerde versie is alleen-lezen, dus wijzigingen worden in een concept gemaakt en pas actief gemaakt wanneer ze klaar zijn.
3. **Kies representatieve documenten.** Neem een normaal document, documenten met ontbrekende waarden en een document met ongebruikelijke waarden zoals andere valuta of datums.
4. **Schakel het script in en verwerk de documenten.** Upload ze of start bestaande testdocumenten opnieuw, zodat het script op zijn trigger draait.
5. **Controleer het resultaat.** Vergelijk de veldwaarden met wat u verwacht. Op het validatiescherm van een document toont het scriptlogboek de scripts die zijn gedraaid (naam, trigger, status, laatste uitvoering en bestede tijd), zodat u kunt zien of uw script heeft gedraaid en of het is mislukt.
6. **Herstel en herhaal.** Bewerk het concept, sla het op en verwerk dezelfde documenten opnieuw totdat het resultaat klopt.
7. **Uitrollen.** Maak de geteste versie actief in de doelomgeving en controleer de eerste echte documenten.

## Typische fouten

* Een verkeerde **Trigger On** of **Execution order**: het script draait te vroeg of te laat, of na een ander script dat het resultaat overschrijft. De uitvoeringsvolgorde sorteert alleen scripts met dezelfde trigger.
* Een verkeerd gespelde veldnaam: `get_field_value` geeft dan de standaardwaarde terug en `set_field_value` maakt een nieuw veld aan in plaats van het bestaande te vullen. Controleer de technische veldnamen op de pagina [Velden](../fields/README.md).
* Een script dat op één document werkt maar mislukt bij documenten met een lege waarde: test altijd met lege waarden.

Mislukt het script of heeft het geen effect, controleer dan eerst de status in het scriptlogboek en daarna de code. De [AI-assistent](script-ai-assistant.md) kan helpen een fout uit te leggen.
