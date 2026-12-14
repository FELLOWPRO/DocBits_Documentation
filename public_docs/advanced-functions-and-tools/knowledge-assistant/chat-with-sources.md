# Chatten met bronnen

[Welke agent past bij mijn vraag?](choose-the-right-agent.md)

In **Chat** stelt u een vraag in uw eigen woorden en Company Brain antwoordt uit de documenten van uw kennisbanken. Elk antwoord dat uit een document komt, toont een bronverwijzing. Eén klik opent het document naast het antwoord.

{% hint style="info" %}
Alle voorbeelden op deze pagina gebruiken **verzonnen demogegevens**: fictieve bedrijven, documentnummers en waarden.
{% endhint %}

## Een vraag stellen

1. Open **Company Brain** → **Chat**.
2. Kies met de knop onder het invoerveld een agent. **Standard** is de standaard.
3. Typ de vraag in **Stel een vraag of beschrijf een taak...** en verstuur haar.

<figure><img src="../../.gitbook/assets/cb-agent-picker-nl.png" alt="Chatinvoer met de geopende agentkeuze Selecteer agent: de ingebouwde agenten Standard, Thorough, Wiki-vragen en DocBits-data-analist, daarna de eigen agents"><figcaption><p>De agentkeuze onder het invoerveld. Eerst de ingebouwde agents, daarna uw eigen agents.</p></figcaption></figure>

Onder het invoerveld vindt u ook:

* **Paperclip:** voeg een bestand aan de vraag toe.
* **@:** kies voor deze vraag een of meer kennisbanken. Ze verschijnen als chips boven het invoerveld. Zonder keuze gelden de instellingen van de gekozen agent.
* **Model:** toont het model dat de agent gebruikt, bijvoorbeeld **DocBits Fast**.

Wees precies. Gebruik het documentnummer als u het hebt. Vraagt u naar een nummer dat niet bestaat, dan antwoordt de assistent "niet in de documenten" in plaats van de waarde van een vergelijkbaar nummer te geven.

## Standard of Thorough

| Modus | Wat het doet | Gebruik voor |
| --- | --- | --- |
| **Standard** | Een snel antwoord uit uw documenten. | Losse waarden en duidelijke vragen. |
| **Thorough** | Zoekt in meerdere stappen en controleert de bronnen. | Vergelijkingen, tegenstrijdigheden en vragen waarvoor meerdere documenten nodig zijn. |

De andere ingebouwde agents en de agents van uw brancheprofielen staan beschreven in [De juiste agent kiezen](choose-the-right-agent.md) en [Agents](agents.md).

## Het antwoord lezen en de bron openen

Een antwoord toont hoeveel toolaanroepen de agent nodig had en hoe lang het duurde, bijvoorbeeld "2 tool call(s) · 5s". De tekst noemt het document en de plaats waar de waarde staat. Eronder draagt een bronchip de bestandsnaam.

<figure><img src="../../.gitbook/assets/cb-chat-answer-nl.png" alt="Chatantwoord over het brutogewicht van een zending met een bronchip onder de tekst en de gekozen kennisbank boven de vraag"><figcaption><p>Een antwoord met zijn bronchip. De kennisbank van de vraag staat erboven.</p></figcaption></figure>

Klik op de bronchip. Het voorbeeld opent rechts en toont het document met de pagina waar het antwoord is gevonden. Zie [Taken en waar u ze vindt](tasks-and-where-to-find-them.md#een-vraag-stellen-en-de-bron-openen) voor hoe elk bestandstype zich in het voorbeeld gedraagt.

* Ontbreekt een waarde in uw documenten, dan zegt het antwoord "niet in de documenten". De bronverwijzingen ernaast noemen documenten die de agent heeft nagekeken. Ze zijn geen bewijs van een waarde.
* Bestaat een document in twee versies, dan geeft het antwoord de nieuwere waarde en noemt het de versie die is vervangen.
* Spreken twee documenten elkaar tegen, dan noemt het antwoord beide waarden met hun bronnen.

## Chatgeschiedenis

De lijst links bewaart uw gesprekken. Gebruik **Nieuwe chat** voor een leeg gesprek en **Chats doorzoeken** om een eerder gesprek te vinden. Open een gesprek om de antwoorden en bronnen opnieuw te lezen. De instellingen **Chat history** en **Memory** onder **Instellingen** bepalen wat wordt bewaard.

## De assistent iets laten wijzigen

De assistent kan ook dingen doen en niet alleen antwoorden: een agent aanmaken, een automatisering instellen, een formulier invullen. Voordat hij iets wijzigt, vraagt hij het u, tenzij u een ander toegangsniveau hebt gekozen. Zie [Goedkeuringen en toegangsniveaus](approvals.md).

## Beperkingen

* Het antwoord is een onderzoekshulpmiddel. Open de bron voordat u op een waarde handelt.
* Een agent antwoordt alleen uit de kennisbanken die hij mag gebruiken. Een vraag over een onderwerp dat daar niet in staat, krijgt "niet in de documenten".
* Totalen en filters over veel documenten ("alle openstaande facturen boven EUR 10.000") komen uit het DocBits-dashboard, niet uit Chat.

Zie [Wat het wel en niet kan](what-it-can-and-cannot-do.md) en [Problemen oplossen](troubleshooting.md).
