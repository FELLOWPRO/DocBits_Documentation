# Company Brain

[Company Brain installeren op macOS en Windows](install-company-brain.md)

[12 praktijkgevallen met meerdere agenten](multi-agent-use-cases.md)

[Samenwerken met meerdere agenten](multi-agent.md)

**Wanneer de meest ervaren collega vertrekt**

Op vrijdag gaat het hoofd van de servicedienst met pensioen. Maandag vraagt een klant wanneer hij een antwoord over de ‘Blauwe Zeven’ kan verwachten. De nieuwe collega kent de bijnaam en de uitzondering in het servicecontract nog niet.

[Leerpad · Kennis overdragen](knowledge-transfer.md) · [Kantoor en contractcontrole](industry-templates/legal-and-contracts.md)

{% file src="../../.gitbook/assets/Company-Brain-12-nl.zip" %}
Oefenpakket downloaden · twaalf fictieve pdf-bestanden in vier mappen
{% endfile %}

**Krijgen we in mei beide certificaten voor pomp 7?**

Inkoop vindt een certificaat dat op 30 april verloopt. Alleen op vervaldata zoeken zou een tweede eis missen. Het productblad noemt ook een materiaalcertificaat, en dat certificaat heeft geen einddatum. De inkoper moet **één verlenging aanvragen en één ontbrekende datum verduidelijken**.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/episodes/knowledge-assistant/certificate-review/f106d99fe0fd/nl.mp4" %}

[Bekijken met Nederlandse ondertitels](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/v3/nl/0f55dedddf61bf6c/index.html?v=company-brain-certificate-review) · [Negen branchevideo's ontdekken](industry-templates/README.md)

## Uitproberen met drie documenten

Gebruik **1 april 2027** als testdatum. Download deze fictieve documenten en zet ze alle drie in dezelfde kennisbank.

* [Productblad P7](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/knowledge-assistant/certificate-review/v1/en/P7.pdf) noemt Demo Nord als leverancier en vermeldt beide vereiste certificaten.
* [Inspectiecertificaat Z17](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/knowledge-assistant/certificate-review/v1/en/Z17.pdf) bevat een vervaldatum.
* [Materiaalcertificaat Z18](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/knowledge-assistant/certificate-review/v1/en/Z18.pdf) vermeldt het materiaal en geeft geen vervaldatum.

### Hoe de kennisbank u helpt de vraag te beantwoorden

Onder **Knowledge Base** [maakt u een kennisbank op basis van documenten](set-up-a-knowledge-base.md) met de naam “Leveranciers”. Onder **Advanced** kiest u **RAG Search** en **Wiki** samen terwijl de kennisbank nog leeg is. Voor dit voorbeeld schakelt u ook de [knowledge graph](knowledge-graph.md) voor uw organisatie in en relatie-extractie voor deze kennisbank. Upload de bestanden en wacht tot ze zijn verwerkt.

| Vraag van het team | Hoe Company Brain helpt | Wat u controleert |
| --- | --- | --- |
| “Wanneer verloopt Z17?” | **RAG** staat voor *retrieval-augmented generation*. Het zoeken haalt relevante passages op en geeft ze aan het taalmodel om uw vraag in de [chat](chat-with-sources.md) te beantwoorden. | Open Z17 op pagina 1 en lees “Valid through”. |
| “Wat levert Demo Nord?” | De **wiki** maakt onderling gelinkte onderwerppagina's. Een nieuwe collega kan over de leverancier en het product leren en links naar de documenten volgen. | Controleer de gegevens in de originele bronnen. |
| “Wat hebben we nog meer nodig voor deze pomp?” | De **graph** kan Demo Nord aan P7 koppelen en P7 aan Z17 en Z18. Zo ontdekt u het tweede certificaat, ook als u alleen van Z17 wist. | Vergelijk de verbanden met het productblad. De graph kan een link missen. |

### Bewaar de controle zodat het hele team die kan herhalen

Chat behandelt één vraag. Om ervoor te zorgen dat iedereen bij de volgende pomp op ontbrekende data controleert, kiest u **Agents → Create Agent**. Noem de [agent](agents.md) “Certificaatcontroleur”, kies de kennisbank Leveranciers en sla deze instructie op onder **Prompts**.

> Gebruik alleen de kennisbank Leveranciers. Zoek elk certificaat dat het productblad voor het gevraagde product vereist. Controleer elk certificaat op de opgegeven datum. Zet vervaldata in de komende 30 dagen apart van ontbrekende data. Vermeld product, certificaat-ID, bevinding, bronbestand en pagina. Markeer ontbrekende documenten. Verzin nooit een datum.

Kies **Certificaatcontroleur** in de chat en vraag “Controleer P7 op 1 april 2027.” Vergelijk het antwoord met deze **verwachte checklist**.

| Bevinding | Bewijs | Volgende stap |
| --- | --- | --- |
| Z17 verloopt binnen 30 dagen | Z17.pdf, pagina 1, geldig tot 30 april 2027 | Vraag een verlenging voor mei aan |
| Z18 heeft geen einddatum | Z18.pdf, pagina 1, geen geldigheidsperiode | Bevestig de geldigheid bij de leverancier. Een ontbrekende datum stelt geen verval vast. |

### Voer dezelfde controle elke maandag uit

Kies **Automations → New automation**. Voer in: “Vraag elke maandag om 7 uur aan de Certificaatcontroleur om P7 op de datum van de run te controleren. Toon openstaande kwesties met bronnen.” Kies de tijdzone van het team en **Read only**. Gebruik **Run now** om te testen en bekijk het resultaat in de geschiedenis voordat u de [planning](automations.md) inschakelt.

Inkoop kan elke week beginnen met de openstaande kwesties. Komt er een nieuw certificaat binnen, dan werkt het team de kennisbank bij. De agent houdt dezelfde controleregels. Het team bepaalt wie contact opneemt met de leverancier en of de pomp kan worden goedgekeurd.

## Meer inleidende video's

**Hoe maakt u van één vraag een wekelijkse controle?**

Stel uw vraag in de chat en controleer de bron in de kennisbank. Gebruik de wiki om de context te lezen en de kennisgraaf om verbanden te volgen. Laat een eigen agent dezelfde controle uitvoeren en plan die pas in nadat u de uitkomst hebt getest.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/episodes/knowledge-assistant/company-brain-xiaohei/057cdfc62477/nl.mp4" %}

_Company Brain · Nederlands · 2:07_

[Bekijken met Nederlandse ondertitels](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/v3/nl/0f55dedddf61bf6c/index.html?v=company-brain-overview) · [Company Brain-video downloaden](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/episodes/knowledge-assistant/company-brain-xiaohei/057cdfc62477/nl.mp4)

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/rag/overview/v2/en.mp4" %}

_Demo met verzonnen gegevens · Engels · 1:23 min · FullHD_

[Video met ondertitels](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/rag/overview/v2/en.html) · [Video downloaden](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/rag/overview/v2/en.mp4)

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/knowledge-assistant/company-brain-swiss/v1/en.mp4" %}

_DocBits Company Brain in 78 seconden: van verspreide documenten naar antwoorden met bronnen · Demo met verzonnen gegevens · Engels · 1:18 min · FullHD_

[Video downloaden](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/knowledge-assistant/company-brain-swiss/v1/en.mp4)

<figure><img src="../../.gitbook/assets/cb-chat-start-nl.png" alt="Company Brain with the tabs Chat, Knowledge Base, Agents, Automations, Toolbox, Shared Space and Settings, and an empty chat with the input field"><figcaption><p>Company Brain in de DocBits-client: bovenaan de tabbladen, daaronder een lege chat.</p></figcaption></figure>

<figure><img src="../../.gitbook/assets/ka-source-preview-en.png" alt="Chat answer about a change order with the source preview on the right showing the scanned document and the note Found on page 1"><figcaption><p><em>Afbeelding · Engels</em> — Een antwoord met zijn bron: het document opent naast de chat.</p></figcaption></figure>

{% hint style="info" %}
Alle voorbeelden in dit gedeelte gebruiken **verzonnen demogegevens**: fictieve bedrijven, documentnummers, bedragen en waarden. Ze laten alleen zien hoe de assistent werkt. Het zijn geen klantgegevens en geen belofte van resultaten met uw documenten.
{% endhint %}

## De bouwstenen

| Bouwsteen | Wat het is | Waar u het vindt |
| --- | --- | --- |
| **Knowledge base** | Een plank voor uw documenten. DocBits leest ze, ook scans en foto's, en maakt ze doorzoekbaar. | Tabblad **Knowledge Base**, zie [Een kennisbank inrichten](set-up-a-knowledge-base.md) |
| **Chat** | Het gesprek. U vraagt, de agent zoekt op en toont de bron van elk antwoord. | Tabblad **Chat**, zie [Chatten met bronnen](chat-with-sources.md) |
| **Agent** | Een specialist met vaste instructies en vaste kennisbanken. Er zijn ingebouwde agents, en u kunt er zelf aanmaken, zelfs uit één zin. | Tabblad **Agents**, zie [Agents](agents.md) |
| **Automation** | Een taak die vanzelf terugkomt, bijvoorbeeld een rapport elke maandag om 07:00. | Tabblad **Automations**, zie [Automatiseringen](automations.md) |
| **Approval** | De assistent vraagt het u voordat hij iets wijzigt. U kiest hoe ver hij mag gaan. | **Settings** → **Assistant**, zie [Goedkeuringen en toegangsniveaus](approvals.md) |
| **Knowledge graph** | Een kaart van de partijen, contracten en data die over documenten heen bij elkaar horen. Optioneel. | Tabblad **Graph** van een kennisbank, zie [Kennisgrafiek](knowledge-graph.md) |
| **Industry template** | Drie kant-en-klare kennisbanken en drie agents voor uw branche. Negen branches zijn beschikbaar. | **Settings** → **Organisation**, zie [Brancheprofielen](industry-templates/README.md) |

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
