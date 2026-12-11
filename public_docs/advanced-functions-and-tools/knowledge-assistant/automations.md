# Automatiseringen

Een automatisering voert een taak volgens een schema uit, als u. U beschrijft wat er moet gebeuren en wanneer, en de DocBits-assistent voert het uit. Het resultaat en een eventuele goedkeuring die nog moet worden verleend, bereiken u als melding rechtsboven.

Typische toepassingen: een wekelijks rapport over verlopende certificaten, een maandagse lijst van contracten die in de komende 90 dagen eindigen, een overzicht van nieuwe documenten in een kennisbank.

## De lijst met automatiseringen

Open **Company Brain** → **Automatiseringen**. Elke kaart toont de naam, het schema, bijvoorbeeld "Elke ma om 07:00", en de status:

| Status | Betekenis |
| --- | --- |
| **Gepauzeerd** | De automatisering draait niet vanzelf. |
| **Next** met een tijd | De volgende geplande uitvoering. |
| **Ended** | Een eenmalig schema dat heeft gedraaid. Voer het nu uit, of wijzig de uitvoertijd voordat u het hervat. |

<figure><img src="../../.gitbook/assets/cb-automations-nl.png" alt="Tabblad Automatiseringen met kaarten van wekelijkse schema's, elk Elke ma om 07:00 en gemarkeerd als Gepauzeerd, en een kaart Nieuwe automatisering"><figcaption><p>De lijst met automatiseringen. De wekelijkse schema's van brancheprofielen beginnen als Gepauzeerd.</p></figcaption></figure>

Elke kaart heeft drie pictogrammen: **nu uitvoeren** (afspelen), **bewerken** (potlood) en **verwijderen** (prullenbak). **Nu uitvoeren** vraagt om bevestiging en start één extra uitvoering zonder het schema te wijzigen.

## Een automatisering maken uit een zin

1. Kies **Nieuwe automatisering**.
2. Schrijf wat er moet gebeuren en wanneer, bijvoorbeeld: vat elke vrijdag om 17.00 uur de updates van deze week in de productkennisbank samen.
3. Kies **Ga verder met de assistent**. De assistent zet de tekst om in een automatisering. Kies **Handmatig configureren** om de velden zelf in te vullen.

<figure><img src="../../.gitbook/assets/cb-automation-describe-nl.png" alt="Dialoogvenster Maak een taak aan met behulp van de assistent met het veld Taakomschrijving en de knoppen Handmatig configureren en Ga verder met de assistent"><figcaption><p>Het dialoogvenster "Maak een taak aan met behulp van de assistent".</p></figcaption></figure>

## De velden van een automatisering

| Veld | Wat het doet |
| --- | --- |
| **Name** | Verschijnt in de lijst en in meldingen. |
| **Task** | Zeg wat er moet gebeuren, welke bronnen u gebruikt en hoe het resultaat moet worden gepresenteerd. Noem de agents die delen ervan moeten uitvoeren, met hun opdrachten. Niemand kijkt naar een uitvoering mee, dus de assistent kan u geen vragen stellen. |
| **Schedule** | **Hourly**, **Daily**, **Weekdays**, **Weekly**, **Monthly**, **Once** of een **Custom cron** met vijf velden. Uitvoeringen liggen minstens 5 minuten uit elkaar. De eerstvolgende uitvoeringen worden getoond. |
| **Timezone** | Het schema volgt de klok van deze tijdzone, inclusief zomertijd. |
| **Access** | **Read only**, **Ask first** of **Auto**. Zie [Goedkeuringen en toegangsniveaus](approvals.md). |
| **Conversation** | Elke uitvoering begint een nieuw gesprek, of alle uitvoeringen delen één gesprek zodat de assistent eerdere uitvoeringen ziet. |
| **Include the last successful result** | Begint elk nieuw gesprek met het laatste resultaat, voor stapsgewijze samenvattingen. |
| **If the last run is still going** | Wat er gebeurt als de volgende uitvoering aan de beurt is terwijl de vorige nog niet klaar is. |
| **Missed runs** | Wat er met gemiste uitvoeringen gebeurt als de dienst niet beschikbaar was. |
| **Approval wait** | Een uitvoering die langer op een goedkeuring wacht, mislukt. |
| **Max run time** | Een uitvoering die langer duurt, wordt gestopt. |
| **Enabled** | Schakelt het schema in of uit. |
| **Notify on success** | Meld ook als een uitvoering slaagt. Mislukkingen, openstaande goedkeuringen en automatische pauzes melden u altijd. |
| **Run model** | De ingebouwde DocBits-assistent voert elke automatisering uit. U kunt een ander chatmodel kiezen of de standaard behouden. |

De veldnamen staan hier zoals in de Engelse interface. In het Nederlandse scherm hebben wij de editor niet gecontroleerd.

## Automatiseringen van brancheprofielen

Elk brancheprofiel brengt één wekelijkse automatisering mee, bijvoorbeeld een deadlinerapport, met het schema "Elke ma om 07:00". Ze begint als **Gepauzeerd**. U schakelt haar in met het veld **Enabled** in de editor. Het resultaat verschijnt in de geschiedenis van de assistent. Er is geen e-mailverzending.

## Een automatisering verwijderen

De prullenbak stopt een lopende uitvoering en verwijdert de uitvoeringen, de gesprekken en de vaste goedkeuringen van de automatisering. Dit kunt u niet ongedaan maken.

## Beperkingen

* Een automatisering stelt niemand vragen terwijl ze draait. Wijzigingen die goedkeuring vereisen, pauzeren haar en melden u dat.
* De wekelijkse rapporten van de profielen zijn een automatische voorselectie, geen volledige deadlinelijst. Controleer de bronnen.
* In onze tests liep het wekelijkse overzicht bij handmatig starten succesvol in acht van de negen brancheprofielen. Wij hebben het resultaat gecontroleerd op succes en vorm, niet elke regel op juistheid.
