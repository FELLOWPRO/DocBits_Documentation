# Company Brain

[12 praktijkgevallen met meerdere agenten](multi-agent-use-cases.md)

[Samenwerken met meerdere agenten](multi-agent.md)

**Wanneer de meest ervaren collega vertrekt**

Op vrijdag gaat het hoofd van de servicedienst met pensioen. Maandag vraagt een klant wanneer hij een antwoord over de ‘Blauwe Zeven’ kan verwachten. De nieuwe collega kent de bijnaam en de uitzondering in het servicecontract nog niet.

[Leerpad · Kennis overdragen](knowledge-transfer.md) · [Kantoor en contractcontrole](industry-templates/legal-and-contracts.md)

[Oefenpakket downloaden · twaalf fictieve pdf-bestanden in vier mappen](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/nl/public_docs/.gitbook/assets/Company-Brain-12-nl.zip)

**Vind het antwoord en laat kennis voor u werken.**

Company Brain is het deel van DocBits dat met uw eigen documenten werkt: contracten, certificaten, rapporten, handleidingen, protocollen en scans. U stelt vragen in gewone zinnen en krijgt het antwoord samen met de passage in het origineel. Elk antwoord noemt het document waaruit het komt, en met één klik opent dat document naast het antwoord. U hoeft het antwoord niet blind te vertrouwen. U opent de bron en controleert het.

Daarna gaat de kennis aan het werk. Een agent neemt een terugkerende vraag over, een automatisering levert haar elke maandag af, en de kennisgrafiek toont wat er over documenten heen bij elkaar hoort.

*Videotaal · Engels*

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/rag/overview/v2/en.mp4" %}

_Demo met verzonnen gegevens · Engels · 1:23 min · FullHD_

[Video met ondertitels](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/rag/overview/v2/en.html) · [Video downloaden](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/rag/overview/v2/en.mp4)

[▶ Nederlands](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/episodes/knowledge-assistant/company-brain-xiaohei/057cdfc62477/nl.mp4) · [Ondertiteling (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/episodes/knowledge-assistant/company-brain-xiaohei/057cdfc62477/nl.vtt) · *Videotaal · Engels*

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/knowledge-assistant/company-brain-xiaohei/v1/en.mp4" %}

_Company Brain: van gedeelde kennis naar agentautomatisering · Engels · 2:22 min_

[Company Brain-video downloaden](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/knowledge-assistant/company-brain-xiaohei/v1/en.mp4)

<figure><img src="../../.gitbook/assets/cb-chat-start-nl.png" alt="Company Brain met de tabbladen Chat, Kennisbank, Agenten, Automatiseringen, Gereedschapskist, Gedeelde ruimte en Instellingen, en een lege chat met het invoerveld"><figcaption><p>Company Brain in de DocBits-client: bovenaan de tabbladen, daaronder een lege chat.</p></figcaption></figure>

<figure><img src="../../.gitbook/assets/ka-source-preview-en.png" alt="Chatantwoord over een wijzigingsopdracht met rechts het bronvoorbeeld met het gescande document en de aantekening Found on page 1"><figcaption><p><em>Afbeelding · Engels</em> — Een antwoord met zijn bron: het document opent naast de chat.</p></figcaption></figure>

{% hint style="info" %}
Alle voorbeelden in dit gedeelte gebruiken **verzonnen demogegevens**: fictieve bedrijven, documentnummers, bedragen en waarden. Ze laten alleen zien hoe de assistent werkt. Het zijn geen klantgegevens en geen belofte van resultaten met uw documenten.
{% endhint %}

## De bouwstenen

| Bouwsteen | Wat het is | Waar u het vindt |
| --- | --- | --- |
| **Kennisbank** | Een plank voor uw documenten. DocBits leest ze, ook scans en foto's, en maakt ze doorzoekbaar. | Tabblad **Kennisbank**, zie [Een kennisbank inrichten](set-up-a-knowledge-base.md) |
| **Chat** | Het gesprek. U vraagt, de agent zoekt op en toont de bron van elk antwoord. | Tabblad **Chat**, zie [Chatten met bronnen](chat-with-sources.md) |
| **Agent** | Een specialist met vaste instructies en vaste kennisbanken. Er zijn ingebouwde agents, en u kunt er zelf aanmaken, zelfs uit één zin. | Tabblad **Agenten**, zie [Agents](agents.md) |
| **Automatisering** | Een taak die vanzelf terugkomt, bijvoorbeeld een rapport elke maandag om 07:00. | Tabblad **Automatiseringen**, zie [Automatiseringen](automations.md) |
| **Goedkeuring** | De assistent vraagt het u voordat hij iets wijzigt. U kiest hoe ver hij mag gaan. | **Instellingen** → **Assistant**, zie [Goedkeuringen en toegangsniveaus](approvals.md) |
| **Kennisgrafiek** | Een kaart van de partijen, contracten en data die over documenten heen bij elkaar horen. Optioneel. | Tabblad **Graph** van een kennisbank, zie [Kennisgrafiek](knowledge-graph.md) |
| **Brancheprofiel** | Drie kant-en-klare kennisbanken en drie agents voor uw branche. Negen branches zijn beschikbaar. | **Instellingen** → **Organisation**, zie [Brancheprofielen](industry-templates/README.md) |

## Wat u ermee kunt doen

* **Vragen in gewone zinnen.** Bijvoorbeeld: "Welke betalingstermijn en opzegtermijn gelden voor leveringscontract LV-2607-9239?" U krijgt de waarde en het document waaruit die is gelezen.
* **Met de geldige versie werken.** Bestaat een document in twee versies, dan geeft de assistent de waarde van de nieuwere en vertelt hij welke versie die heeft vervangen. Spreken twee documenten elkaar tegen, dan noemt hij beide waarden met hun bronnen in plaats van er één te kiezen.
* **"Niet in de documenten" krijgen in plaats van een verzonnen getal.** Staat de informatie niet in uw geüploade documenten, dan zegt de assistent dat. Dat is een antwoord waarmee u iets kunt: het document ontbreekt.
* **Scans en foto's van documenten lezen.** Gescande PDF's worden met tekstherkenning gelezen en kunnen daarna worden doorzocht en bevraagd.
* **Vragen in uw taal.** In onze tests volgde het antwoord de taal van de vraag (Duits, Engels en Frans zijn getest), ook als het document in een andere taal was geschreven.
* **Een agent in één zin beschrijven.** Company Brain stelt de kennisbanken en de instructies voor. Zie [Agents](agents.md).
* **Een vraag volgens een schema laten draaien.** Zie [Automatiseringen](automations.md).
* **Beginnen met een brancheprofiel.** Een beheerder schakelt een profiel voor een van negen branches in en krijgt kant-en-klare kennisbanken en agents. Zie [Brancheprofielen](industry-templates/README.md).

## Hoe het werkt in vier stappen

1. **Een beheerder schakelt Company Brain in** voor uw organisatie en, indien gewenst, een brancheprofiel. Zie [Beheer](administration.md).
2. **U uploadt documenten** naar een kennisbank (PDF, gescande PDF, Word, Excel, Markdown, tekst, foto's).
3. **U stelt een vraag in Chat** en kiest een agent. Zie [Chatten met bronnen](chat-with-sources.md).
4. **U opent de bron** onder het antwoord en bevestigt de waarde in het document.

Zodra een vraag het herhalen waard is, maakt u er een agent voor aan en een automatisering die haar volgens een schema uitvoert.

## Wat het niet is

Company Brain is een **onderzoekshulpmiddel met bronnen**. Het vervangt de controle van het origineel niet en beslist niet voor u.

* Het geeft **geen juridisch advies** en neemt geen goedkeurings-, betalings- of compliancebeslissing.
* Het is **geen archief**. Uw archief of documentbeheersysteem blijft de plek voor originelen.
* Het vervangt **geen rapporten en dashboards in DocBits**. Totalen, lijsten en filters over veel documenten ("alle openstaande facturen boven EUR 10.000") komen uit het DocBits-dashboard en de geëxtraheerde velden.
* Het is **geen gevalideerd systeem**. Gebruik het in gereguleerde gebieden zoals life sciences alleen als opzoekhulp.

Lees [Wat het wel en niet kan](what-it-can-and-cannot-do.md) voordat u erop vertrouwt voor belangrijke beslissingen.

## In dit gedeelte

| Pagina | Gebruik ze om |
| --- | --- |
| [Wat is de DocBits-kennisbank?](what-is-the-knowledge-base.md) | De kennisbank te begrijpen als een plank voor uw documenten |
| [Een kennisbank inrichten](set-up-a-knowledge-base.md) | Type, indexering, beschrijving en documenttype te kiezen wanneer u een kennisbank aanmaakt |
| [Chatten met bronnen](chat-with-sources.md) | Een vraag te stellen, een agent te kiezen, de bron te openen en te lezen wat elk antwoord toont |
| [Agents](agents.md) | Een ingebouwde agent te kiezen, een nieuwe agent in één zin te beschrijven of meerdere agents een taak te laten delen |
| [Automatiseringen](automations.md) | Een vraag volgens een schema uit te voeren en het resultaat te lezen |
| [Goedkeuringen en toegangsniveaus](approvals.md) | Te bepalen hoe ver de assistent mag gaan en zijn wijzigingen goed te keuren of af te wijzen |
| [Kennisgrafiek](knowledge-graph.md) | De kaart van partijen, contracten en data in te schakelen en vragen over documenten heen te stellen |
| [Brancheprofielen](industry-templates/README.md) | Te zien wat het profiel voor uw branche biedt, met voorbeeldvragen |
| [Credits en facturering](credits-and-billing.md) | Te zien hoe het importeren van documenten credits gebruikt |
| [Beheer](administration.md) | Beheerders: Company Brain, profielen, functies en suborganisaties in te schakelen |
| [Taken en waar u ze vindt](tasks-and-where-to-find-them.md) | Te vinden waar u voor elke taak klikt |
| [De juiste agent kiezen](choose-the-right-agent.md) | De ingebouwde agents te begrijpen en de juiste voor uw vraag te kiezen |
| [Verbindingstypen beoordelen](review-connection-types.md) | De verbindingstypen die de assistent voor de kennisgrafiek voorstelt goed te keuren, te wijzigen of af te wijzen, en elke beslissing ongedaan te maken |
| [Kiezen waar een verbinding vandaan komt](set-connection-source.md) | Een verbindingstype of een soort item alleen uit bepaalde bronnen toe te staan |
| [Verschillen in maateenheden in de chat laten toelichten](uom-reconcile.md) | Te vragen waarom hoeveelheid, eenheid of prijs van een factuur afwijken van order, ontvangst en vrachtbrief |
| [Verwerkingstijden van facturen in de chat laten toelichten](invoice-processing-times.md) | Te vragen waarom een factuur te laat is betaald en het antwoord met dagen per stap te lezen |
| [Verwerkingstijden van facturen instellen](invoice-processing-times-setup.md) | Beheerders: de functie per organisatie in te schakelen en te controleren |
| [Afstemming van maateenheden instellen](uom-reconcile-setup.md) | Beheerders: de functie per organisatie in te schakelen, stamgegevens en toleranties te controleren |
| [Kennisbanken: wat wordt gelezen en hoe u vraagt](knowledge-bases-and-search.md) | Te leren wat DocBits uit een document leest en hoe u naar een exact nummer vraagt |
| [Problemen oplossen](troubleshooting.md) | Een symptoom op te zoeken en de actie die helpt |
| [Wat het wel en niet kan](what-it-can-and-cannot-do.md) | De grenzen te begrijpen en wat is getest |
| [Modellen, grenzen en verklarende woordenlijst](models-limits-glossary.md) | Te zien welke soorten modellen worden gebruikt, waar de kennisgrafiek wordt bewaard, de grenzen en de gebruikte termen |
| [Webzoekopdrachten in de assistent gebruiken](web-search-use.md) | Gebruikers: vragen te stellen waarvoor openbare informatie nodig is en de grenzen te kennen |
| [Webzoekopdrachten inschakelen en beheren](web-search-admin.md) | Beheerders: de optionele webzoekopdrachten in te schakelen en gegevensbescherming en grenzen te begrijpen |

{% hint style="warning" %}
De demodocumenten waarmee wij hebben getest, zijn kort en schoon. Hoe goed de assistent met uw documenten werkt, bijvoorbeeld lange contracten, handschrift of slechte kopieën, kan alleen een pilot met uw eigen documenten laten zien.
{% endhint %}
