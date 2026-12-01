# Verbindingstypen beoordelen

Wanneer de Knowledge Assistant uw documenten leest, kan hij een **kennisgrafiek** opbouwen: de dingen die hij vindt (bedrijven, facturen, bestellingen, contracten) en de **verbindingen** daartussen, bijvoorbeeld "leverancier stelt factuur uit". De soort van een verbinding, hier "stelt uit", heet **verbindingstype**.

Als **Find new connection types automatically** is ingeschakeld, stelt de assistent ook verbindingstypen voor die niemand vooraf had opgegeven. Een voorstel verandert niets totdat u beslist: de verbindingen blijven **verborgen** en worden niet gebruikt in zoekopdrachten en chat. U keurt elk type goed, past het aan of wijst het af, en u kunt uw beslissingen terugdraaien.

{% hint style="info" %}
Alle voorbeelden op deze pagina gebruiken **verzonnen demogegevens**: fictieve bedrijven, documentnummers en bestellingen. Het zijn geen klantgegevens.
{% endhint %}

## Inschakelen

1. Open de kennisbank en kies de **instellingen** (tandwielsymbool naast de tabbladen **Documents** en **Graph**).
2. Open **Knowledge Graph** en schakel **Find new connection types automatically** in.

De instelling geldt voor documenten die **vanaf nu** worden gelezen. Als hij is uitgeschakeld, worden verbindingen zonder beoordeling overgenomen, zoals voorheen. Bestaande verbindingen worden door het inschakelen niet gewijzigd.

## De beoordeling openen

U hebt het recht nodig om de kennisbank te **bewerken**. Open het tabblad **Graph**. Naast de regel "Showing all … entities" toont een knop **N suggestions to review**. Als er niets openstaat, staat er **Manage connection types**, zodat u de goedgekeurde en afgewezen typen nog steeds kunt bekijken.

<figure><img src="../../.gitbook/assets/ka-ontology-review-list-en.png" alt="Tabblad Graph van een kennisbank met rechts het paneel Review connection types: tabbladen To review, Approved en Rejected, en een lijst met voorgestelde verbindingstypen met het aantal verbindingen en elk één voorbeeld"><figcaption><p>Het paneel Review connection types naast de grafiek. Elk type toont hoeveel verbindingen het heeft en één voorbeeld. De schermafbeelding toont de Engelse interface.</p></figcaption></figure>

## Drie lijsten

| Lijst | Wat erin staat | Wat het betekent voor zoeken en chat |
| --- | --- | --- |
| **To review** | Typen die de assistent heeft gevonden en waarover nog niemand heeft beslist | Hun verbindingen blijven verborgen totdat u beslist |
| **Approved** | Typen die u hebt goedgekeurd en de typen die al in de instellingen van de kennisbank staan | Overal zichtbaar |
| **Rejected** | Typen die u hebt afgewezen | Verborgen. Ze worden niet opnieuw voorgesteld totdat u ze herstelt |

Elk tabblad toont zijn aantal. Bij veel typen verschijnt een zoekvak. Elke lijst toont maximaal de 100 meest voorkomende typen.

## Beslissen over een voorgesteld type

Klik op een type in **To review**. U ziet voorbeeldverbindingen, elk met de passage uit het document waarin ze zijn gevonden en de naam van het document. Kies een van de drie knoppen:

* **Approve.** Het type komt bij de goedgekeurde typen. De verbindingen worden zichtbaar in zoekopdrachten en chat.
* **Change …** Opent een klein formulier met twee mogelijkheden:
  * **Give it another name.** Keurt het type goed onder een naam naar keuze. Toekomstige vondsten met de oude naam komen automatisch onder de nieuwe naam terecht.
  * **It is the same as …** Geeft aan dat het type hetzelfde betekent als een al bestaand goedgekeurd type (de assistent selecteert vooraf een vergelijkbaar type als hij er een vindt). De verbindingen gaan naar dat type, en toekomstige vondsten komen daar ook terecht.
* **Reject.** De verbindingen blijven verborgen en het type wordt niet opnieuw voorgesteld.

Na een beslissing gaat de beoordeling door naar het volgende type, zodat u de lijst met één klik per type kunt doorlopen.

Als veel typen openstaan, keurt **Approve all found more than once** in één keer elk type goed dat minstens twee verbindingen heeft. De knop toont hoeveel typen hij omvat voordat u klikt.

## Ongedaan maken

Na een beslissing noemt een groene regel wat er is gebeurd en biedt **Undo** aan. U kunt ook later van gedachten veranderen vanuit een andere lijst:

* Kies in **Approved** voor **Change …** om een type te hernoemen of samen te voegen met een ander goedgekeurd type, of kies **Take approval back**. Het type gaat terug naar **To review** en de verbindingen worden weer verborgen.
* Kies in **Rejected** voor **Restore**. Het type gaat terug naar **To review**.

<figure><img src="../../.gitbook/assets/ka-ontology-approve-undo-en.png" alt="Paneel Review connection types met de melding dat een type is goedgekeurd en nu zichtbaar is in zoekopdrachten en chat, met de link Undo"><figcaption><p>Na een beslissing noemt het paneel wat er is veranderd en biedt Undo aan. De schermafbeelding toont de Engelse interface.</p></figcaption></figure>

{% hint style="warning" %}
**Een samenvoeging maakt u niet met één klik ongedaan.** Na **It is the same as …** worden de verbindingen naar het andere type verplaatst. Twijfelt u, gebruik dan **Give it another name** of **Reject**; beide kunnen worden teruggedraaid.
{% endhint %}

## Definitief verwijderen

Een afgewezen type behoudt zijn verborgen verbindingen, zodat u het kunt herstellen. **Delete for good** in de lijst **Rejected** verwijdert deze verbindingen definitief, na een bevestiging die noemt hoeveel verbindingen worden verwijderd. Het type blijft afgewezen totdat u het herstelt. Dit is de enige stap die niet ongedaan kan worden gemaakt.

<figure><img src="../../.gitbook/assets/ka-ontology-rejected-en.png" alt="Het tabblad Rejected met één afgewezen type, zijn voorbeeldverbinding en de knoppen Restore en Delete for good"><figcaption><p>Een afgewezen type met Restore en Delete for good. De schermafbeelding toont de Engelse interface.</p></figcaption></figure>

## Wat "verborgen" betekent

Verborgen verbindingen worden niet gebruikt wanneer de assistent in de kennisgrafiek zoekt, en ze maken geen deel uit van de antwoorden op uw vragen. In het beeld van de grafiek worden de verbindingen van het type dat u bekijkt als **stippellijnen** getekend, zodat u kunt zien waar ze lopen. Verborgen verbindingen blijven bewaard; ze worden alleen weggelaten totdat u ze goedkeurt.

## Veelgestelde vragen

| Vraag | Antwoord |
| --- | --- |
| Ik heb het ingeschakeld, maar zie geen suggesties. | De instelling geldt voor documenten die vanaf nu worden gelezen. Upload nieuwe documenten of verwerk bestaande opnieuw. Suggesties verschijnen wanneer de assistent een verbindingstype vindt dat nog niet in uw lijst staat. |
| Twee typen betekenen hetzelfde ("stelt uit" en "heeft uitgesteld"). | Open er een, kies **Change …** en daarna **It is the same as …**. |
| Ik heb per ongeluk een type goedgekeurd. | Kies **Undo** in de groene regel, of **Take approval back** in de lijst **Approved**. |
| Kan iemand zonder bewerkrecht de beoordeling zien? | Nee. De beoordeling is voor mensen die de kennisbank mogen bewerken. |
| Wat gebeurt er met een afgewezen type wanneer nieuwe documenten binnenkomen? | Nieuwe verbindingen van dat type worden niet opgeslagen en het type wordt niet opnieuw voorgesteld totdat u het herstelt. |

Zie ook [Kiezen waar een verbinding vandaan komt](set-connection-source.md) om een verbindingstype alleen uit bepaalde bronnen toe te staan, en [Modellen, grenzen en verklarende woordenlijst](models-limits-glossary.md).
