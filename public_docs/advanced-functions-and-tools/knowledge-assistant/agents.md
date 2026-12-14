# Agents

[12 praktijkgevallen met meerdere agenten](multi-agent-use-cases.md)

[Samenwerken met meerdere agenten](multi-agent.md)

Een agent is een specialist met vaste instructies en vaste kennisbanken. U kiest hem in **Chat**, en dezelfde agent kan in een automatisering draaien. Company Brain levert ingebouwde agents, de brancheprofielen voegen er elk drie toe, en u kunt er zelf aanmaken.

## De agentlijst

Open **Company Brain** → **Agenten**. De tabbladen **Alle**, **Met ster**, **Recent** en **Werkruimte** filteren de lijst. De kaarten zijn gegroepeerd:

* **Ingebouwd:** de agents die bij Company Brain horen: **Standard**, **Thorough**, **Wiki Questioner** en **DocBits Data Analyst**. [De juiste agent kiezen](choose-the-right-agent.md) legt uit hoe ze verschillen.
* **Gemaakt door mij:** uw eigen agents.
* **Werkruimte · Andere leden:** agents van uw collega's en van brancheprofielen.

<figure><img src="../../.gitbook/assets/cb-agents-nl.png" alt="Tabblad Agenten met de knoppen Agent aanmaken en Maak met behulp van een assistent, de filters Alle, Met ster, Recent en Werkruimte en kaarten van de ingebouwde agents"><figcaption><p>De agentlijst met de ingebouwde agents.</p></figcaption></figure>

Elke kaart toont de naam, een korte beschrijving, wie de agent mag gebruiken (bijvoorbeeld **Organisation-wide**) en pictogrammen voor wat hij kan gebruiken, zoals kennisbanken.

## Een agent in één zin beschrijven

1. Kies **Maak met behulp van een assistent**.
2. Schrijf voor wie de agent bedoeld is en wat hij moet doen. Het veld accepteert maximaal 2000 tekens. De hint op het scherm geeft een voorbeeld: een medewerker van de klantenservice die productvragen beantwoordt met behulp van onze kennisbank, bronnen vermeldt en aangeeft waar informatie ontbreekt.
3. Kies **Ga verder met de assistent**. De assistent kiest de benodigde middelen en maakt de agent vervolgens aan. Kies **Handmatig configureren** om alles zelf in te vullen.

<figure><img src="../../.gitbook/assets/cb-agent-describe-nl.png" alt="Dialoogvenster Beschrijf uw agent met het veld Taakomschrijving en de knoppen Handmatig configureren en Ga verder met de assistent"><figcaption><p>Het dialoogvenster "Beschrijf uw agent".</p></figcaption></figure>

Controleer het resultaat voordat u erop vertrouwt. Open de nieuwe agent en bekijk de kennisbanken en instructies die de assistent heeft gekozen. Wijzig wat niet past.

## Een agent met de hand aanmaken

Kies **Agent aanmaken**. De editor heeft deze onderdelen:

| Onderdeel | Wat u instelt |
| --- | --- |
| **Basic Info** | **Running Mode** (**Standard** of **Thorough**), **Agent Type** (een voorinstelling die de instructies, de toollijst en de aanbevolen kennisbanken invult), **Name**, **Description** en **Long-term Memory**. |
| **Prompts** | De instructies van de agent. |
| **Conversation** | Hoe de agent een gesprek voert. |
| **Question suggestions** | Voorgestelde vragen aan het begin van een chat. |
| **Knowledge Base** | Uit welke kennisbanken de agent leest. |
| **Tools** | Welke tools de agent mag gebruiken. |

Schrijf de instructies zo dat de agent van elke waarde de bron noemt en "niet in de documenten" antwoordt als een waarde ontbreekt. De agents van de brancheprofielen volgen deze regels en kunnen als voorbeeld dienen.

## Meerdere agents één taak laten delen

U kunt in één taak meerdere agents met hun opdrachten noemen. De DocBits-assistent geeft elk deel aan de genoemde agent, en de agents werken met hun eigen modellen en kennisbanken. Bijvoorbeeld: "Vraag de agent Clause lookup naar de opzegtermijn van contract X en de agent Contract parties naar alle partijen van het contract. Vat beide daarna samen in één antwoord met de bronnen."

Dit werkt in een chat en in een automatisering. In een automatisering kiest u een agent niet in een veld. U noemt de agents in plaats daarvan in de tekst van de taak. Zie [Automatiseringen](automations.md).

<!-- Belegstand: Delegation an benannte Agenten ist im Code und in den Oberflächentexten belegt (agent.ts: "To delegate work, name the agents and their assignments in the task", "Delegated agents use their own models", "Delegated task"). Ein Lauf mit zusammengeführter Antwort ist im Browser noch nicht abgenommen (Gate G3 der Video-Skripte). Vor dem Veröffentlichen von Beispielantworten prüfen. -->

## Wie een agent mag gebruiken

Bij **Organisation-wide** is een agent zichtbaar voor iedereen in de organisatie. In een suborganisatie ziet u de agents van die suborganisatie. Zie [Beheer](administration.md#suborganisaties).

## Tips

* Geef de agent een duidelijke naam en een beschrijving die zegt voor welke documenten hij bedoeld is. Collega's kiezen op basis van de beschrijving.
* Eén agent, één taak. Maak een tweede agent aan in plaats van een tweede taak aan de eerste toe te voegen.
* Begin met **Standard**. Schakel over naar **Thorough** wanneer antwoorden vergelijkingen over documenten heen vragen.
