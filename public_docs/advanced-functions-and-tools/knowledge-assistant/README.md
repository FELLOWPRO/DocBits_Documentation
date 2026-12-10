# DocBits Company Brain

DocBits Company Brain beantwoordt vragen uit **uw eigen documenten**, binnen de DocBits-client. Elk antwoord noemt het document waaruit het komt, en met één klik opent dat document naast het antwoord op de plek waar de informatie is gevonden. U hoeft het antwoord niet blind te vertrouwen: u opent de bron en controleert het.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/rag/overview/v2/en.mp4" %}

_Demo met verzonnen gegevens · Engels · 1:23 min · FullHD_

[Video met ondertitels](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/rag/overview/v2/en.html) · [Video downloaden](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/rag/overview/v2/en.mp4)

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/knowledge-assistant/company-brain-xiaohei/v1/en.mp4" %}

_Company Brain: van gedeelde kennis naar agentautomatisering · Engels · 2:22 min_

[Company Brain-video downloaden](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/knowledge-assistant/company-brain-xiaohei/v1/en.mp4)

<figure><img src="../../.gitbook/assets/ka-source-preview-en.png" alt="Chatantwoord over een wijzigingsopdracht met rechts het bronvoorbeeld met het gescande document en de aantekening Found on page 1"><figcaption><p>Een antwoord met zijn bron: het document opent naast de chat.</p></figcaption></figure>

{% hint style="info" %}
Alle voorbeelden in dit gedeelte gebruiken **verzonnen demogegevens**: fictieve bedrijven, documentnummers, bedragen en waarden. Ze laten alleen zien hoe de assistent werkt. Het zijn geen klantgegevens en geen belofte van resultaten met uw documenten.
{% endhint %}

## Wat u ermee kunt doen

* **Vragen in gewone zinnen.** Bijvoorbeeld: "Welke betalingstermijn en opzegtermijn gelden voor leveringscontract LV-2607-9239?" U krijgt de waarde en het document waaruit die is gelezen.
* **Met de geldige versie werken.** Bestaat een document in twee versies, dan geeft de assistent de waarde van de nieuwere en vertelt hij welke versie die heeft vervangen. Spreken twee documenten elkaar tegen, dan noemt hij beide waarden met hun bronnen in plaats van er één te kiezen.
* **"Niet in de documenten" krijgen in plaats van een verzonnen getal.** Staat de informatie niet in uw geüploade documenten, dan zegt de assistent dat. Dat is een antwoord waarmee u iets kunt: het document ontbreekt.
* **Scans en foto's van documenten lezen.** Gescande PDF's worden met tekstherkenning gelezen en kunnen daarna worden doorzocht en bevraagd.
* **Vragen in uw taal.** In onze tests volgde het antwoord de taal van de vraag (Duits, Engels en Frans zijn getest), ook als het document in een andere taal was geschreven.
* **Beginnen met een brancheprofiel.** Een beheerder schakelt een profiel voor acht branches in en krijgt kant-en-klare kennisbanken en assistenten. Zie [Brancheprofielen](industry-templates/README.md).

## Hoe het werkt in vier stappen

1. **Een beheerder schakelt Company Brain in** voor uw organisatie en, indien gewenst, een brancheprofiel. Zie [Taken en waar u ze vindt](tasks-and-where-to-find-them.md#company-brain-inschakelen-beheerder).
2. **U uploadt documenten** naar een kennisbank (PDF, gescande PDF, Word, Excel, Markdown, tekst, foto's).
3. **U stelt een vraag in Chat** en kiest een agent. Zie [De juiste agent kiezen](choose-the-right-agent.md).
4. **U opent de bron** onder het antwoord en bevestigt de waarde in het document.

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
| [Taken en waar u ze vindt](tasks-and-where-to-find-them.md) | Te vinden waar u voor elke taak klikt: instellen, uploaden, vragen stellen, bronnen controleren, kennisbanken beheren |
| [De juiste agent kiezen](choose-the-right-agent.md) | De ingebouwde agents te begrijpen en de juiste voor uw vraag te kiezen |
| [Kennisgrafiek](knowledge-graph.md) | Te begrijpen wat de schakelaar **Entiteit-relatie-extractie inschakelen** doet, wat hij kost en hoe u het resultaat gebruikt |
| [Verbindingstypen beoordelen](review-connection-types.md) | De verbindingstypen die de assistent voor de kennisgrafiek voorstelt goed te keuren, te wijzigen of af te wijzen, en elke beslissing ongedaan te maken |
| [Kiezen waar een verbinding vandaan komt](set-connection-source.md) | Een verbindingstype of een soort item alleen uit bepaalde bronnen toe te staan, bijvoorbeeld orders alleen uit de tabel |
| [Verschillen in maateenheden in de chat laten toelichten](uom-reconcile.md) | Te vragen waarom hoeveelheid, eenheid of prijs van een factuur afwijken van order, ontvangst en vrachtbrief, en het antwoord te lezen |
| [Verwerkingstijden van facturen in de chat laten toelichten](invoice-processing-times.md) | Te vragen waarom een factuur te laat is betaald en het antwoord met dagen per stap te lezen |
| [Verwerkingstijden van facturen instellen](invoice-processing-times-setup.md) | Beheerders: de functie per organisatie in te schakelen en te controleren |
| [Afstemming van maateenheden instellen](uom-reconcile-setup.md) | Beheerders: de functie per organisatie in te schakelen, stamgegevens en toleranties te controleren |
| [Problemen oplossen](troubleshooting.md) | Een symptoom op te zoeken en de actie die helpt |
| [Wat het wel en niet kan](what-it-can-and-cannot-do.md) | De grenzen te begrijpen en wat is getest |
| [Modellen, grenzen en verklarende woordenlijst](models-limits-glossary.md) | Te zien welke soorten modellen worden gebruikt, waar de kennisgrafiek wordt bewaard, de grenzen en de gebruikte termen |
| [Webzoekopdrachten in de assistent gebruiken](web-search-use.md) | Gebruikers: vragen te stellen waarvoor openbare informatie nodig is, de bronnen te lezen en de grenzen te kennen |
| [Webzoekopdrachten inschakelen en beheren](web-search-admin.md) | Beheerders: de optionele webzoekopdrachten in te schakelen, de bevestiging in te stellen en gegevensbescherming en grenzen te begrijpen |
| [Brancheprofielen](industry-templates/README.md) | Te zien wat het profiel voor uw branche biedt, met voorbeeldvragen |

{% hint style="warning" %}
De demodocumenten waarmee wij hebben getest, zijn kort en schoon. Hoe goed de assistent met uw documenten werkt, bijvoorbeeld lange contracten, handschrift of slechte kopieën, kan alleen een pilot met uw eigen documenten laten zien.
{% endhint %}
