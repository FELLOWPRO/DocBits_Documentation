# Taken en waar u ze vindt

Alles begint in de DocBits-client onder **Company Brain**. De tabbladen bovenaan tonen **Chat**, **Kennisbank**, **Agenten**, **Automatiseringen**, **Gereedschapskist**, **Gedeelde ruimte** en **Instellingen**. U stelt vragen in **Chat**, beheert documenten in de **Kennisbank** en een beheerder schakelt onder **Instellingen** brancheprofielen in. **Gereedschapskist** en **Gedeelde ruimte** worden in deze documentatie niet behandeld.

De schermen volgen de taal van uw DocBits-gebruiker. Sommige knoppen worden hier in het Engels vermeld en kunnen in uw versie van DocBits een andere naam hebben. De namen van de kennisbanken en agents van een brancheprofiel worden aangemaakt in de taal van de persoon die het profiel inschakelt (Duits of Engels) en blijven daarna in die taal.

<figure><img src="../../.gitbook/assets/cb-chat-start-nl.png" alt="Menu van Company Brain met Chat, Kennisbank, Agenten, Automatiseringen, Gereedschapskist, Gedeelde ruimte en Instellingen, en de lege chat met het invoerveld en de agentkeuze Standard"><figcaption><p>Het menu van Company Brain en een lege chat.</p></figcaption></figure>

Kolom Status: **Available** werkt in onze tests. **Limited** werkt met de genoemde beperking. **Not available** is bewust uitgeschakeld of wordt niet aangeboden.

## Taak en klikpad

| Taak | Klikpad | Wat er gebeurt | Status |
| --- | --- | --- | --- |
| Company Brain inschakelen | Instellingen → Module → Documentintegratie → kaart **Company Brain** (beheerder) | Het item **Company Brain** verschijnt in het linkermenu. | Available |
| Webzoekopdrachten inschakelen (optioneel) | Company Brain → Instellingen → **Organisation** → **Functions** → **Web search** (beheerder) | De assistent mag het openbare internet doorzoeken; elke zoektekst heeft standaard uw bevestiging nodig. Zie [Webzoekopdrachten inschakelen en beheren](web-search-admin.md). | Limited: best effort |
| Webzoekopdrachten in een vraag gebruiken | Company Brain → Chat → agent **Thorough** → stel een vraag waarvoor openbare informatie nodig is | De assistent stelt een zoektekst voor; u bevestigt die met **Send**, tenzij uw beheerder de bevestiging heeft uitgeschakeld. Zie [Webzoekopdrachten in de assistent gebruiken](web-search-use.md). | Limited: best effort |
| Een brancheprofiel inschakelen | Company Brain → Instellingen → **Organisation** → **Industry templates** (beheerder) | Er worden drie kennisbanken en drie assistenten aangemaakt. | Available |
| Afstemming van maateenheden inschakelen (optioneel) | Company Brain → Instellingen → **Organisation** → **Functions** → **Unit of measure reconcile** (beheerder) | De assistent kan verschillen in eenheid, verpakkingsgrootte, hoeveelheid en prijs van één factuur ten opzichte van order, goederenontvangst en vrachtbrief toelichten. Zie [Afstemming van maateenheden instellen](uom-reconcile-setup.md). | Limited: één factuur per vraag, alleen lezen |
| Verwerkingstijden van facturen inschakelen (optioneel) | Company Brain → Instellingen → **Organisation** → **Functions** → **Invoice processing times** (beheerder) | De assistent kan de verwerkingstijd van één factuur stap voor stap toelichten. Zie [Verwerkingstijden van facturen instellen](invoice-processing-times-setup.md). | Limited: één factuur per vraag |
| Vragen waarom een factuur te laat is betaald | Company Brain → Chat → agent **Thorough** → stel de vraag met het factuurnummer of de document-ID | U krijgt de dagen per stap. Zie [Verwerkingstijden van facturen in de chat laten toelichten](invoice-processing-times.md). | Limited: geen bedragen, geen analyse over veel facturen |
| Vragen waarom hoeveelheden of eenheden van een factuur niet overeenkomen | Company Brain → Chat → agent **Thorough** → stel de vraag met het factuurnummer, de bestandsnaam of de document-ID | U krijgt de documenten per regel, de omrekeningsfactor met zijn bron en de tolerantie. Zie [Verschillen in maateenheden in de chat laten toelichten](uom-reconcile.md). | Limited: één factuur per vraag, geen wijzigingen aan factoren |
| Een vraag stellen | Company Brain → Chat → kies onder het invoerveld een agent → typ de vraag | U krijgt een antwoord met een bronverwijzing. | Available |
| Een bron openen | Chat → klik op de bronverwijzing onder het antwoord | Het document opent rechts, op de pagina waar het antwoord is gevonden. | Available; beperkt voor Excel en afbeeldingen |
| Een nieuw gesprek starten | **New chat** (de knop **+** naast de chatlijst) | Een leeg gesprek zonder de eerdere geschiedenis. | Available |
| Een kennisbank aanmaken | Kennisbank → **Create Knowledge Base** | U kiest type en indexering en voert een naam in. | Available |
| Documenten uploaden | Kennisbank → open een kennisbank → **Document toevoegen** → **Document uploaden** | De bestanden worden gelezen en doorzoekbaar gemaakt. | Available; foto's niet opnieuw gecontroleerd |
| Een hele map uploaden | **Document toevoegen** → **Uploadmap** | De mapstructuur blijft behouden. | Limited: de structuur is getest, het selectievenster niet |
| Tekst direct schrijven | **Document toevoegen** → **Online bewerken** | U schrijft een Markdown-document en geeft het vrij met **Publish**. | Available |
| Documenten uit DocBits toevoegen | Open een kennisbank → **From DocBits** | U selecteert DocBits-documenten en voegt ze toe aan de kennisbank. | Limited: zie hieronder |
| De verwerkingsstatus lezen | Kennisbank → documentlijst, kolom **Status** | Completed, Failed of May be stuck; een klik op het document toont de details en de verwerkingspipeline. | Available |
| Een document opnieuw verwerken | Selecteer een document → **Herbouw het document** | Het document wordt opnieuw gelezen. | Available |
| Mappen en tags | Kennisbank → mappenboom links; **Add tags** in de documentrij | Documenten kunnen worden gesorteerd en gefilterd. | Available |
| Documenten tussen mappen verplaatsen | Selecteer documenten → **Verplaatsen naar map** | Het document wisselt van map zonder opnieuw te worden gelezen. | Available |
| Meerdere documenten downloaden | Selecteer documenten → **Geselecteerde download** | U krijgt een ZIP-bestand met de originelen. | Available |
| Tekstsecties bewerken | Open een document → **View Chunks** → potlood bij de sectie | De gewijzigde tekst wordt meteen voor antwoorden gebruikt. | Available |
| Metagegevens beheren | Open een document → **Custom metadata** → potlood | Maximaal 20 eigen velden per document. | Available |
| Wijzigingen nagaan | Kennisbank → tandwielsymbool → **Management & Audit** → **Activity** | Een lijst met aanmaken, uploaden en wijzigingen met tijd en persoon. | Available |
| Afbeeldingen uit documenten bekijken | Kennisbank → tabblad **Gallery** | Toont afbeeldingen die in documenten zijn ingebed. | Limited |
| Wekelijks overzicht | Company Brain → **Automatiseringen** | Een assistent stelt een overzicht samen van documenten die binnenkort verlopen. | Limited |
| Een kennisbank kopiëren | Functie **Copy** van de kennisbank | De kopie wordt op de achtergrond gemaakt, inclusief mappen. | Limited: het pad op het scherm is niet apart gecontroleerd |
| Documenten tussen kennisbanken verplaatsen | – | Wordt niet aangeboden in de meervoudige selectie. | Not available |
| Een document ophalen via een webadres | – | Import via een webadres is uitgeschakeld. | Not available |

## Company Brain inschakelen (beheerder)

1. Open **Instellingen** → **Module** → **Documentintegratie**.
2. Schakel **Company Brain** in. Daarna verschijnt de optie in het linkermenu.

<figure><img src="../../.gitbook/assets/ka-module-card-nl-1231.png" alt="De schakelaar voor Company Brain staat uit"><figcaption><p>Schakel Company Brain in met de schakelaar rechts.</p></figcaption></figure>

{% hint style="info" %}
Ontbreekt het item **Company Brain** in het linkermenu, dan is de module niet ingeschakeld voor uw organisatie. Vraag het uw beheerder.
{% endhint %}

## Een brancheprofiel inschakelen (beheerder)

Open **Company Brain** → **Instellingen** → **Organisation** → **Industry templates**. Er zijn profielen voor Construction, Chemicals, Electrical, Trade, Food, Life sciences, Mechanical engineering, Legal and contracts en Transport. Zie [Brancheprofielen](industry-templates/README.md) voor wat elk profiel biedt.

<figure><img src="../../.gitbook/assets/cb-templates-nl.png" alt="Company Brain Instellingen, sectie Industriële sjablonen: negen kaarten, elk met 3 agenten en 3 kennisbanken en een knop Inschakelen"><figcaption><p>De sectie Industriële sjablonen met de negen profielen.</p></figcaption></figure>

1. Zoek de kaart van uw branche en kies **Inschakelen**. De kaart toont dan "On" en "3 agents · 3 knowledge bases".
2. Upload documenten naar de kennisbanken.
3. Kies **Switch off** om het profiel uit te schakelen. De assistenten verdwijnen; kennisbanken en documenten blijven. Opnieuw inschakelen maakt geen dubbelen aan.

Alleen beheerders zien het tabblad **Organisation** met **Industry templates**. Leden zonder beheerdersrechten gebruiken Chat en de bestaande assistenten. **Instellingen** bevat ook de tabbladen **Assistant**, **Chat history**, **Memory** en **Models**; die worden hier niet behandeld.

## Een vraag stellen en de bron openen

Open **Chat**. Onder het invoerveld toont de knop de gekozen agent; **Standard** is de standaard. Kies onder **Custom Agents** een agent om een assistent van een brancheprofiel te gebruiken. De kennisbanken van die assistent verschijnen dan als chips boven het invoerveld. Typ uw vraag en verstuur die. [De juiste agent kiezen](choose-the-right-agent.md) legt uit hoe de ingebouwde agents verschillen.

<figure><img src="../../.gitbook/assets/cb-agent-picker-nl.png" alt="De agentkeuze onder de chatinvoer met de kop Selecteer agent, de ingebouwde agenten en de eigen agents van de profielen"><figcaption><p>Kies een agent: eerst de ingebouwde agents, daarna de eigen agents van uw profielen.</p></figcaption></figure>

Elk antwoord met een herkomstplaats toont onder de tekst een bronverwijzing. Een klik opent het voorbeeld rechts. Dat toont het document, de bijbehorende kennisbank en de pagina waar het antwoord is gevonden. PDF, gescande PDF, Word, Markdown en tekst toonden in onze tests de plaats waar het antwoord is gevonden.

<figure><img src="../../.gitbook/assets/cb-chat-answer-nl.png" alt="Chatantwoord op een vraag over een wijzigingsopdracht met de extra hoeveelheid en de eenheidsprijs, en een bronverwijzing onder de tekst"><figcaption><p>Een antwoord met zijn bronverwijzing.</p></figcaption></figure>

* **Excel:** Het bestand opent, maar de rij wordt niet gemarkeerd. Het voorbeeld meldt "Could not pinpoint the cited passage; the original is open".
* **Afbeeldingen en foto's:** Het voorbeeld toont de afbeelding. De tekst erin is niet bevestigd ("exact text not confirmed").
* Bronverwijzingen kunnen ook naast "niet in de documenten" verschijnen. Ze vermelden documenten die de assistent heeft gecontroleerd; ze zijn geen bewijs van een waarde.
* **Wees precies**, bijvoorbeeld door het documentnummer te gebruiken. Vraagt u naar een nummer dat niet bestaat, dan antwoordt de assistent "niet in de documenten" in plaats van de waarde van een vergelijkbaar nummer te geven.

## Documenten uploaden en de status lezen

De kennisbank toont zijn documenten in een lijst met naam, tags en status. **Document toevoegen** opent een menu met **Document uploaden**, **Uploadmap** en **Online bewerken**.

<figure><img src="../../.gitbook/assets/cb-knowledge-bases-nl.png" alt="Lijst met kennisbanken met op elke kaart een beschrijving en het aantal documenten"><figcaption><p>De kennisbanken van uw organisatie.</p></figcaption></figure>

Werkt u in **CROSS**? Klik op **Document toevoegen** en schakel over naar de suborganisatie van de kennisbank. Klik opnieuw op **Document toevoegen** om het menu te openen. Kies **Uploadmap** om een map vanaf uw computer te uploaden.

<figure><img src="../../.gitbook/assets/ka-add-document-menu-nl-1231.png" alt="Menu voor het uploaden van een bestand of map en het online schrijven van tekst"><figcaption><p>Kies een bestand of map of schrijf een document online.</p></figcaption></figure>

1. Kennisbank → open een kennisbank → **Document toevoegen** → **Document uploaden**.
2. Kies bestanden. Op de bevestigingspagina kunt u tags en opties instellen, bijvoorbeeld of er een samenvatting wordt gemaakt. Kies daarna **Upload and parse**.
3. Het uploadpaneel toont tellers ("Parsing 0 of 7") en tussenstatussen ("Waiting to parse", "Generating summary...", "Searchable, still optimizing", "Done"). U kunt de pagina verlaten; de verwerking gaat door.

Opmerkingen over bestanden:

* Het scherm vermeldt een maximum van **50 MB per bestand** voor PDF, kantoorformaten, tekst en Markdown. Bestanden van die omvang hebben wij niet getest.
* In onze tests werden PDF, gescande PDF, Word, Excel, Markdown, tekst en foto's gelezen. E-mailbestanden (.eml) en XML-bestanden worden geweigerd, net als lege bestanden.
* Hetzelfde bestand opnieuw uploaden wordt geweigerd; het bestaande blijft ongewijzigd.
* **Foto's:** een foto als tekst lezen werkte in onze tests. Een foto op het scherm uploaden was in eerdere testversies geblokkeerd totdat de beeldverwerking ("Multimodal") was ingeschakeld en een model was gekozen. Wij hebben dit in de huidige versie niet opnieuw gecontroleerd.

### Status

| Weergave | Betekenis | Wat u doet |
| --- | --- | --- |
| Voltooid | Gelezen en doorzoekbaar. | Niets. |
| Failed | De verwerking is mislukt; de melding staat op de kaart. | Selecteer het document → **Herbouw het document**. Mislukt het opnieuw, zie dan [Problemen oplossen](troubleshooting.md). |
| May be stuck | Al een tijd geen voortgang. | Open de verwerkingspipeline, kies **Stop parsing** en daarna **Herbouw het document**. Zonder actie wordt het document na een tijdje automatisch op Failed gezet. |

Klik op een document om de details te zien: **Basic info**, **Custom metadata**, **Summary** en **File Content** met **Preview** en **View Chunks**. Klik bovenaan de documentgegevens op het grafiekpictogram (**Weergavetrace**). De tijdlijn toont hoelang elke stap duurde. Beweeg de aanwijzer over het informatiepictogram om de gebruikte instellingen te bekijken.

<figure><img src="../../.gitbook/assets/ka-processing-pipeline-nl-1231.png" alt="Tijdlijn en instellingen voor de verwerking van het document"><figcaption><p>In dit voorbeeld staat het maken van een samenvatting aan.</p></figcaption></figure>

Wordt een stilstand gedetecteerd, dan verschijnt een melding: "No progress for N minutes; this may be stuck". Eindigt een stilstand automatisch, dan luidt de foutmelding "task stuck in processing…". Gebruik **Herbouw het document** om het opnieuw te proberen. Deze meldingen zagen wij in eerdere testversies.

## Documenten uit DocBits toevoegen

Gebruik **From DocBits** naast **Document toevoegen** om documenten toe te voegen die DocBits al bevat, zoals facturen, zonder ze opnieuw te uploaden. Het paneel "Add documents from DocBits" toont uw DocBits-documenten met een zoekveld, een teller ("0 of 20 selected") en de knop **Add N documents**. Daaronder toont "Copies from DocBits in this knowledge base" wat u eerder hebt toegevoegd.

{% hint style="warning" %}
Iedereen die deze kennisbank kan openen, kan de inhoud lezen van de documenten die u toevoegt, ook als die personen ze in DocBits niet kunnen openen. Voeg alleen documenten toe die alle lezers van de kennisbank mogen zien.
{% endhint %}

Status: wij hebben de overdracht van DocBits-documenten via de interface voor ontwikkelaars (API) geverifieerd en het selectiepaneel op het scherm gezien. Via het paneel hebben wij in onze controles geen documenten toegevoegd.

## Een kennisbank aanmaken

Kennisbank → **Create Knowledge Base**. U kiest:

* **Content type:** Documents of FAQ.
* **Indexering (Indexing Strategy):** "RAG Search" om documenten te doorzoeken, "Wiki" voor gekoppelde wikipagina's. De kennisgrafiek is een aparte instelling (**Knowledge Graph**).
* **Afbeeldingen:** **Image Processing** bepaalt hoe afbeeldingen in documenten worden verwerkt.

Om de instellingen van een bestaande kennisbank te openen, gebruikt u het tandwielsymbool naast de tabbladen **Documents** en **Gallery**. De instellingen zijn gegroepeerd als **Basic Information**, **Indexing & Parsing** (Parser Engine, Chunking Settings, Image Processing, Knowledge Graph, Advanced Settings), **Publishing** (Sharing) en **Management & Audit** (Activity).

De modellen voor embedding, samenvatting en beeldverwerking zijn vooraf ingesteld; u kiest geen embeddingmodel. U kunt de indexering wijzigen zolang de kennisbank leeg is, maar niet daarna ("The indexing strategy cannot be changed once the knowledge base contains content").

{% hint style="warning" %}
**De sectiegrootte opslaan:** In onze tests werkte het opslaan van de sectiegrootte (**Chunking Settings**) met **Save and Close** niet betrouwbaar: de wijziging werd niet doorgevoerd en bestaande instellingen konden worden teruggezet. Wij hebben dit in de huidige versie niet opnieuw gecontroleerd. Controleer de waarden na het opslaan en wijzig ze niet zonder noodzaak.
{% endhint %}

## Mappen en tags

* De **mappenboom** staat links in de kennisbank. Verplaats documenten met **Verplaatsen naar map**; ze worden niet opnieuw gelezen.
* Een map naar een eigen submap verplaatsen wordt geweigerd. Wij hebben het hernoemen, verplaatsen en samenvoegen van mappen via de interface voor ontwikkelaars (API) getest, niet apart op het scherm.
* **Tags:** gebruik **Add tags** in de documentrij, of selecteer meerdere documenten en kies **Batchtag**. Let op: **Batch Tag vervangt de bestaande tags** van de geselecteerde documenten.
* Filteren op meerdere tags toont documenten die minstens één van de tags hebben (OF).
* Automatische tags (Auto-Tag, maximaal 3 per document) zijn optioneel, standaard uitgeschakeld en gelden alleen voor documenten die worden verwerkt nadat u ze hebt ingeschakeld.

## Meerdere documenten selecteren

Selecteer documenten met de selectievakjes. Een balk onderaan toont hoeveel documenten zijn geselecteerd en de acties **Geselecteerde download**, **Herbouw het document**, **Batchtag**, **Verplaatsen naar map** en **Verwijder geselecteerde**.

<figure><img src="../../.gitbook/assets/ka-multi-select-nl-1231.png" alt="Actiebalk met twee geselecteerde documenten"><figcaption><p>Controleer het aantal geselecteerde documenten voordat u een actie op de hele selectie toepast.</p></figcaption></figure>

{% hint style="warning" %}
**Verwijder geselecteerde** verwijdert de geselecteerde documenten. Controleer de selectie voordat u bevestigt.
{% endhint %}

## Tekstsecties bewerken

In een document toont **View Chunks** de tekstsecties. Elke sectie heeft een potlood, de geschiedenis en een schakelaar. Na het opslaan wordt de sectie opnieuw geïndexeerd en gebruiken antwoorden de nieuwe tekst. Eerdere versies blijven in de geschiedenis en kunnen worden hersteld. Bewerken twee personen tegelijk dezelfde sectie, dan krijgt de tweede een conflictmelding ("Chunk was modified by another user") en moet die opnieuw laden. Na een wijziging kunt u de samenvatting van het document opnieuw laten genereren of handmatig invoeren.

## Metagegevens

Elk document kan maximaal 20 eigen velden hebben (weergegeven als "20/20"). Een 21e veld wordt geweigerd.

## Kopiëren, verplaatsen en downloaden

* **Een kennisbank kopiëren** gebeurt op de achtergrond en neemt documenten en mappen over. De kopie heeft dezelfde naam als het origineel; hernoem haar zodat u ze kunt onderscheiden.
* **Bulkdownload:** alleen rollen met bewerkingsrechten (Contributor en hoger) mogen downloaden; Viewers niet. Het ZIP-bestand behoudt de oorspronkelijke bestandsnamen.
* Wij hebben het downloaden van meer dan 200 documenten of zeer grote volumes niet getest.

## Wiki, kennisgrafiek en galerij

* **Gallery** (tabblad naast **Documents**): toont afbeeldingen die **in documenten zijn ingebed** (bijvoorbeeld in PDF of Word), mits de beeldverwerking aan staat. Foto's die apart worden geüpload, verschijnen daar niet; ze worden met tekstherkenning gelezen en zijn beschikbaar voor vragen. De beschrijvingen van de afbeeldingen waren in onze tests leeg ("No caption").
* **Wiki en kennisgrafiek:** de agent **Kennisgrafiek-expert** noemt de gerelateerde documenten met bronnen, bijvoorbeeld welke rapporten naar een vrachtbrief verwijzen. Het brancheprofiel Legal and contracts bouwt een grafiek voor zijn kennisbank **Contracts and amendments**. Zie [Kennisgrafiek](knowledge-graph.md).

## Wekelijks overzicht (Automations)

**Automatiseringen** toont per brancheprofiel één wekelijks schema ("Every Mon at 07:00"). Elk schema begint als **Paused**. De assistent erachter stelt samen wat volgens uw documenten binnenkort verloopt, met de herkomstplaats en een opmerking als een datum ontbreekt. In onze tests liep het overzicht bij handmatig starten in acht van de negen branches succesvol.

<figure><img src="../../.gitbook/assets/cb-automations-nl.png" alt="Lijst Automatiseringen met wekelijkse schema's, elk Elke ma om 07:00 en gemarkeerd als Gepauzeerd"><figcaption><p>De wekelijkse schema's van de brancheprofielen, allemaal gepauzeerd.</p></figcaption></figure>

Beperkingen: het resultaat verschijnt in de geschiedenis van de assistent; er is geen e-mailverzending. Starten vanuit het scherm **Automatiseringen** hebben wij niet apart getest. Wij hebben het resultaat gecontroleerd op succes en vorm, niet elke regel op juistheid.

## Rollen

* **Administrator:** schakelt de module en de brancheprofielen in en uit.
* **Contributor (standaardrol voor leden):** uploadt, bewerkt en verwijdert eigen kennisbanken en maakt nieuwe aan.
* **Viewer:** leest en stelt vragen. Uploaden, bewerken, verwijderen, aanmaken en downloaden zijn voor Viewers geblokkeerd en worden op het scherm niet aangeboden.

Deze rolregels komen uit onze tests op een aparte testinstallatie; wij hebben ze niet opnieuw getest op de huidige ontwikkelomgeving.

Zie ook: [Problemen oplossen](troubleshooting.md) en [Wat het wel en niet kan](what-it-can-and-cannot-do.md).
