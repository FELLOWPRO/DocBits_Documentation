# Webzoekopdrachten in de assistent gebruiken

> Onder Instellingen, Organisatie, Functies ziet u de status. Aan betekent dat de organisatie de functie toestaat. Bij Uit controleert u de vereisten. Nog niet beschikbaar betekent dat u de functie hier momenteel niet kunt inschakelen. In onze testomgeving waren eigen modellen en MCP-diensten geactiveerd. Websuche, externe gegevensbronnen, code-omgeving en kanalen waren nog niet beschikbaar. De weergave van een schakelaar alleen bewijst geen bruikbare verbinding. [Administratie](administration.md)

Met webzoekopdrachten kan Company Brain naast uw eigen documenten ook **openbare informatie op internet** opzoeken, bijvoorbeeld het actuele adres van een bedrijf of de actuele basisrente. Een beheerder schakelt de functie per organisatie in. Ze staat **standaard uit**. Deze pagina is bedoeld voor **gebruikers**; beheerders vinden de instellingen onder [Webzoekopdrachten inschakelen en beheren](web-search-admin.md).

{% hint style="warning" %}
Webzoekopdrachten zijn een **best-effort**-functie. Resultaten zijn koppelingen met een korte tekstfragment van openbare websites. Ze zijn niet geverifieerd en vervangen geen opzoeking in een officieel register. Controleer elke waarde op de pagina waarnaar het resultaat verwijst.
{% endhint %}

{% hint style="info" %}
De voorbeelden op deze pagina zijn algemeen. Het hier beschreven gedrag hebben wij op 28 november 2026 gemeten op onze DocBits Local-testinstallatie. Hoe betrouwbaar webzoekopdrachten met uw vragen en in uw omgeving werken, valt buiten deze pagina.
{% endhint %}

## Hoe een zoekopdracht eruitziet

1. U stelt in **Chat** een vraag waarvoor openbare informatie nodig is, bijvoorbeeld: "Wat is het geregistreerde adres van deze leverancier?"
2. De assistent stelt een zoektekst voor. Tenzij uw beheerder **Web search without confirmation** heeft ingeschakeld, ziet u de tekst met de vraag "This search text will be sent to the web search:" en kiest u **Send** of **Don't send**. Er verlaat niets DocBits totdat u bevestigt.
3. De assistent ontvangt de resultaten en antwoordt met de bronnen die hij heeft gebruikt. Webresultaten zijn koppelingen naar openbare pagina's.

Het scherm vermeldt dat webzoekopdrachten in de modus Smart Reasoning werken en in Quick Answer uit staan. Zie [De juiste agent kiezen](choose-the-right-agent.md).

Heeft uw beheerder **Web search without confirmation** ingeschakeld, dan wordt een zoektekst die uit uw vraag komt zonder te vragen verzonden. Volgens de melding op het scherm worden zoektermen die de assistent zelf heeft geformuleerd nog steeds altijd bevestigd.

## Wat u kunt vragen

* **Een leverancier controleren:** bedrijfsnaam en adres van een leverancier die u wilt vergelijken met de gegevens op een factuur.
* **Actuele referentiepercentages:** bijvoorbeeld de actuele basisrente wanneer u een clausule over vertragingsrente in uw contract controleert.

In beide gevallen is het webresultaat een **aanwijzing**. Vergelijk het met de oorspronkelijke bron voordat u het gebruikt.

## Bronnen

Een resultaat bestaat uit een **koppeling en een kort tekstfragment**, niet uit de tekst van de pagina. De assistent noemt de bron die hij heeft gebruikt. Waarden zoals een rentepercentage of een wisselkoers maken daarom niet altijd deel uit van het fragment. Ontbreekt een waarde, dan zegt de assistent dat; open de gekoppelde pagina en lees de waarde daar.

Webresultaten zijn **ongeverifieerde webinhoud**. Of u een bron vertrouwt, is uw beslissing.

## Best-effort-beperkingen

* De zoekopdracht loopt **zonder sleutel** via DocBits en is gemarkeerd als **Best effort**: bij geautomatiseerde zoekopdrachten kan ze worden geblokkeerd of onnauwkeurig zijn, en dan levert een zoekopdracht geen of een slecht resultaat.
* Een zoekopdracht kan geen, een oud of een onjuist resultaat opleveren. Pagina's kunnen geautomatiseerde zoekopdrachten blokkeren.
* **Maximaal 3 zoekopdrachten per vraag.** Geweigerde zoekopdrachten (**Don't send**) tellen niet mee voor de 3, tot 10 weigeringen.

## Wat niet werkt

* Webzoekopdrachten zijn **geen registeropzoeking**. Gebruik voor controles van het handelsregister, belastingnummer of btw-nummer het officiële register.
* Webzoekopdrachten geven **geen juridisch advies** en nemen geen goedkeurings- of betalingsbeslissing.
* De assistent leest geen hele websites; hij werkt met koppelingen en korte fragmenten.
* **Geen lange getallen in de zoektekst.** De assistent mag geen langere getalreeksen, zoals factuurnummers, rekeningnummers of IBAN's, in een zoektekst schrijven. Vraag zonder het nummer, bijvoorbeeld alleen met de bedrijfsnaam.

## Meldingen die u kunt zien

| Melding | Wat het betekent | Wat u doet |
| --- | --- | --- |
| Web search is not switched on for your organisation. An administrator can switch it on under Functions. | De schakelaar staat uit. | Vraag het uw beheerder. |
| The search text contains characters or numbers that are not sent for data protection reasons. | De zoektekst bevatte een lange getalreeks of andere tekens. | Vraag zonder het nummer, bijvoorbeeld alleen met de bedrijfsnaam. |
| The web search was not sent because it was not confirmed. | U koos **Don't send** of bevestigde niet. | Stel de vraag opnieuw en bevestig de zoektekst. |
| Web search is not available right now. / The web search did not deliver a result. Please try again later. | De zoekdienst antwoordde niet of leverde niets. Dit kan bij best-effort-zoekopdrachten gebeuren. | Probeer het later opnieuw of zoek de waarde direct op de website op. |
| Too many web searches in a short time. | Het aantal zoekopdrachten is beperkt. | Wacht even. |
| Web search is not allowed for this account. | Uw account mag de functie niet gebruiken. | Vraag het uw beheerder. |

Zie ook: [Webzoekopdrachten inschakelen en beheren](web-search-admin.md), [Taken en waar u ze vindt](tasks-and-where-to-find-them.md), [De juiste agent kiezen](choose-the-right-agent.md) en [Wat het wel en niet kan](what-it-can-and-cannot-do.md).
