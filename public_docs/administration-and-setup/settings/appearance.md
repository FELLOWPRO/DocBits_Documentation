# Verschijning

Met **Verschijning** kan een beheerder de DocBits-omgeving van de organisatie een eigen uiterlijk geven: de primaire app-kleur, een kleurthema voor lichte en donkere modus, hoekradius, dichtheid, schaduwen en lettertype. Iedereen in de organisatie ziet het resultaat na de volgende paginalading. De lay-out en wat een functie doet veranderen nooit, alleen hoe het wordt weergegeven.

> **Toegang:** Verschijning is een pagina die alleen voor beheerders is. Open **Instellingen → Organisatie & toegang → Verschijning**.

## Wie het kan wijzigen

Alleen organisatiebeheerders kunnen de pagina openen en een thema opslaan of resetten. Alle anderen in de organisatie zien alleen het resultaat.

## Opbouw van de pagina

In de koptekst staan vier knoppen die voor de hele pagina gelden:

| Knop | Wat hij doet |
|---|---|
| **JSON importeren** | Laadt een themabestand (`.json`) in de editor. Er wordt niets opgeslagen totdat u op **Opslaan** klikt. |
| **Exporteren** | Downloadt het thema dat nu in de editor wordt getoond als `.json`-bestand. Uitgeschakeld zolang het thema een fout bevat (bijvoorbeeld een ongeldige override-regel). |
| **Thema opnieuw instellen** | Verwijdert na een bevestiging het opgeslagen organisatiethema. Uitgeschakeld zolang er voor de organisatie geen thema is opgeslagen. |
| **Opslaan** | Slaat de pagina op: de App-kleur en het thema in één stap. Uitgeschakeld totdat er iets is gewijzigd. |

<figure><img src="../../.gitbook/assets/instellingen-editor-11643-nl.png" alt="De pagina Verschijning met de vier actieknoppen en drie beschikbare sjablonen."><figcaption><p>Met Toepassen laadt u een sjabloon in de editor. Pas na Opslaan geldt het thema voor uw organisatie.</p></figcaption></figure>

Onder de koptekst toont de pagina de volgende kaarten, van boven naar beneden. Op brede schermen (1280 px en meer) staan ze in een kolom links en blijft de **Voorvertoning** rechts zichtbaar; op smallere schermen verschuift het voorbeeld naar onder de kaarten.

| Kaart | Wat ze bevat |
|---|---|
| **Sjablonen** | Drie kant-en-klare startthema's (DocBits Default, Christmas, Purple Glossy). Met **Toepassen** laadt u er een in de editor (nog niet opgeslagen); met **Download** slaat u het `.json`-bestand op. |
| **App-kleur** | De primaire kleur van de interface, bijvoorbeeld om test-, sandbox- en productieomgevingen van elkaar te onderscheiden. Zie [App-kleur definiëren](global-settings/company-information/defining-app-color-in-company-settings.md). |
| **Algemeen** | Themanaam (maximaal 64 tekens), **Lettertype**, **Hoekradius**, **Dikte** en **Schaduw**. Hier kiest u ook de standaardlettergrootte en de instelling voor kleurenzicht. |
| **Kleuren** | Tabbladen **Licht** en **Donker** met per kleur één kleurveld, gegroepeerd in Oppervlakken, Merk, Neutrale, Status, Grafieken en, waar aanwezig, Other. Een ingeklapte, alleen-lezen lijst **Afgeleide kleuren** toont kleuren die DocBits berekent op basis van de kleuren hierboven (hover-toestanden, focusringen en dergelijke). |
| **Geavanceerde overrides** | Eén regel `--token: waarde` per item, voor het zeldzame geval dat de bedieningselementen hierboven niet toereikend zijn. |

Eén **Opslaan** geldt voor alle kaarten. Er is geen aparte opslagknop voor de App-kleur.

{% hint style="warning" %}
Als DocBits meldt dat organisatiethema’s voor uw organisatie niet beschikbaar zijn, antwoordt de themadienst niet voor uw organisatie. Dat gebeurt wanneer de organisatie niet op het Nova-[releasekanaal](global-settings/company-information/README.md#releasekanaal) zit. Sjablonen toepassen, opslaan en het thema resetten zijn dan uitgeschakeld en het DocBits-standaardthema blijft actief. De kaart App-kleur blijft werken en kan nog steeds worden opgeslagen.
{% endhint %}

### Kleuren wijzigen

<figure><img src="../../.gitbook/assets/instellingen-donker-11643-nl.png" alt="Het tabblad Donker met kleurvelden voor oppervlakken en merkkleuren."><figcaption><p>Kies eerst Licht of Donker. De waarden gelden voor de geselecteerde modus.</p></figcaption></figure>

Elke kleur heeft een kleurvak (klik erop om de kleurkiezer van uw browser te openen) en daarnaast een hex-veld waarin u kunt typen of plakken. Laat een kleur leeg om de DocBits-standaard voor die kleur te behouden: het veld toont de standaardwaarde als plaatsaanduiding en het kleurvak heeft een gestippelde rand zolang het leeg is. Met de wisknop naast een veld maakt u het weer leeg. Schakel tussen de tabbladen **Licht** / **Donker** om de andere modus in te stellen; een kleur die u voor de donkere modus niet instelt, behoudt zijn eigen DocBits-standaard voor donker en neemt de lichte waarde niet over.

{% hint style="info" %}
Kleuren worden als hex ingevoerd: `#rrggbb` of `#rrggbbaa` (met alpha). Namen en `rgb()`-waarden worden niet geaccepteerd, ook al noemt de foutmelding van het veld `rgb()`.
{% endhint %}

### Hoekradius, dichtheid, schaduw en lettertype

* **Hoekradius**: `Vierkant`, `Klein`, `Gemiddeld (standaard)`, `Groot` of `Extra groot`. Bepaalt hoe rond kaarten, buttons, invoervelden en dialoogvensters in de hele app zijn.
* **Dikte**: `Compact`, `Comfortabel` (standaard) of `Ruim`. Bepaalt de hoogte van buttons, invoervelden en tabelrijen en de basistekstgrootte.
* **Schaduw**: `Geen`, `Subtiel`, `Standaard` of `Sterk`. Bepaalt hoe uitgesproken de schaduwen van verhoogde elementen zijn.
* **Lettertype**: een korte lijst meegeleverde lettertypen (Geist is de DocBits-standaard; ook Inter, Roboto, IBM Plex Sans, Source Sans 3, Nunito Sans, Manrope, Kanit of **System**, het systeemlettertype van de bezoeker). Elk lettertype is al meegeleverd, er hoeft niets te worden geüpload.

### Geavanceerde overrides <a href="#advanced-overrides" id="advanced-overrides"></a>

Voor een design token dat de bedieningselementen hierboven niet rechtstreeks aanbieden (bijvoorbeeld een specifieke rijhoogte in een tabel) voegt u een regel toe onder **Geavanceerde overrides**:

```
--table-row-h: 30px
```

Eén override per regel, `--token: waarde`, maximaal 100 regels, elke waarde maximaal 64 tekens. Een ongeldige regel (verkeerde syntaxis, een dubbel token, een onbekend token, een token dat niet kan worden aangepast, een niet toegestane of te lange waarde, of een waarde die niet past bij wat het token verwacht) wordt onder het vak als fout gemeld. **Zolang een regel ongeldig is, kan het thema niet worden opgeslagen of geëxporteerd**: corrigeer of verwijder de regel eerst. Een gewijzigde App-kleur kunt u ondertussen wel opslaan.

<figure><img src="../../.gitbook/assets/instellingen-regel-11643-nl.png" alt="Het veld Overrides met een ongeldige regel en de foutmelding onder het veld."><figcaption><p>Bij de eerste regel ontbreken de twee streepjes voor de naam en de dubbele punt voor de waarde. Corrigeer de regel of verwijder hem.</p></figcaption></figure>

## Voorbeeld

Wijzigingen aan het thema werken het paneel **Voorvertoning** meteen bij, zonder te beïnvloeden wat anderen zien. Het voorbeeld heeft eigen tabbladen (Overzicht, Knoppen, Formulieren, Oppervlakken, Indicatoren), zodat u contrast en leesbaarheid kunt controleren in de delen van de interface die het gevoeligst zijn voor kleur. Maakt een wijziging het thema ongeldig, dan blijft het voorbeeld de laatst geldige versie tonen.

De enige uitzondering is de **App-kleur**: terwijl u een kleur typt of kiest, past DocBits die live toe op de echte applicatie in uw eigen browsersessie (koptekst, buttons, tabbladen), niet alleen op het voorbeeld. Andere gebruikers zien niets totdat u op **Opslaan** klikt. Verlaat u de pagina zonder op te slaan, dan wordt de vorige kleur hersteld.

## Opslaan en resetten

* **Opslaan** schrijft de App-kleur en het thema voor de hele organisatie. De knop is grijs totdat er iets is gewijzigd. Het themagedeelte wordt alleen opgeslagen wanneer het geldig is en organisatiethema's beschikbaar zijn. Na een geslaagde opslag ziet iedereen de wijziging na de volgende paginalading.
* **Thema opnieuw instellen** vraagt om bevestiging ("Het organisatiethema verwijderen en terugkeren naar de standaardweergave?") en verwijdert daarna het opgeslagen organisatiethema; iedereen keert terug naar het DocBits-standaardthema. Het wijzigt de App-kleur **niet**; gebruik daarvoor de knop **Reset** van de kaart App-kleur. Een reset kan op de pagina niet ongedaan worden gemaakt: de kleuren moeten opnieuw worden ingevoerd of opnieuw worden geïmporteerd.
* Een mislukte opslag of reset toont het probleem boven de editor en laat de pagina zoals die was.

<figure><img src="../../.gitbook/assets/instellingen-herstel-11643-nl.png" alt="Het bevestigingsvenster met Annuleren en Thema opnieuw instellen."><figcaption><p>Met Annuleren behoudt u het huidige thema. Een bevestiging verwijdert het opgeslagen organisatiethema.</p></figcaption></figure>

Er zijn geen contrastcontroles vóór het opslaan; zie [Tips](#tips).

## Exporteren en importeren

* **Exporteren** downloadt het thema dat nu in de editor wordt getoond (opgeslagen of niet) als `.json`-bestand, vernoemd naar het thema. Het bestand bevat alleen de kleuren die u hebt ingesteld plus radius, dichtheid, lettertype en, indien gewijzigd, schaduw en overrides. Het is **geen** volledig palet. Pas eerst het sjabloon **DocBits Default** toe als u een bestand of editorstatus met het volledige palet wilt.
* **JSON importeren** leest een `.json`-themabestand en laadt het in de editor. Het moet nog steeds worden beoordeeld en opgeslagen om effect te hebben. Een ongeldig bestand, of een bestand groter dan 32 KB, wordt met een fout geweigerd en er verandert niets. De App-kleur maakt geen deel uit van het themabestand.

Exporteren is een handige manier om een thema te bewaren voordat u gaat experimenteren, of om het uiterlijk van de ene organisatie naar de andere te kopiëren.

## Wat gebruikers zien

Na het opslaan geldt het thema voor de hele applicatie, elke pagina in lichte en donkere modus, voor elk lid van de organisatie na de volgende paginalading (niet meteen voor sessies die al open staan). Suborganisaties en leveranciersaccounts nemen het thema van hun bovenliggende organisatie over. Resetten brengt iedereen bij de volgende paginalading terug naar het DocBits-standaarduiterlijk, precies alsof er nooit een organisatiethema is ingesteld.

## Tips

* **Controleer het contrast in beide modi.** De editor waarschuwt niet voor combinaties met weinig contrast (bijvoorbeeld een lichte merkkleur met lichte tekst). Gebruik de tabbladen Licht en Donker van het voorbeeld om te controleren of tekst leesbaar blijft voordat u opslaat.
* **Laat statuskleuren met rust, tenzij u een reden hebt ze te wijzigen.** Fout-, succes-, waarschuwings- en infokleuren behouden hun betekenis in de hele applicatie; ze wijzigen kan ervoor zorgen dat een fout op het eerste gezicht op een succes lijkt.
* **Begin met een volledig palet.** Pas het sjabloon **DocBits Default** toe om voor elke basiskleur een waarde te hebben om van te bewerken, in plaats van te raden welke kleuren bestaan.
* **Een themawijziging geldt voor elke gebruiker in de organisatie na de volgende paginalading.** Er is geen voorbeeld voor een deel van de gebruikers; test het resultaat zelf in lichte en donkere modus voordat u het team zegt dat het klaar is.
