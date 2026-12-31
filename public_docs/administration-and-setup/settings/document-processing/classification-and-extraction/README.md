# Classificatie en extractie

## Overzicht

**Classificatie en extractie** bepaalt hoe DocBits herkent wat voor soort document het heeft ontvangen (classificatie) en hoe het de waarden en tabellen eruit leest (extractie). Beheerders gebruiken het om splitsing, tabelextractie, bedragvergelijking en de automatische toewijzing van documenttypen voor de hele organisatie af te stellen. Wijzigingen gelden voor documenten die daarna worden verwerkt.

In deze instellingen kun je:

* Bepalen hoe geüploade documenten worden **gesplitst** en hoeveel pagina's worden verwerkt
* **Bedragopmaak** configureren voor de vergelijking van bedragen
* **Tabelextractie** instellen, inclusief het AI-model per leverancier
* De verwerking van niet-ondersteunde **ZUGFeRD**-bestanden in- of uitschakelen
* **Classificatieregels** definiëren die automatisch een documenttype toewijzen
* De **AI-modellen** en hun getrainde labels bekijken

De pagina heeft **Algemeen** en **Classificatieregels**, plus **AI-modellen** wanneer de module voor modellen en labels voor je organisatie is ingeschakeld. Aangepaste classificatiemodellen en labels in **AI-modellen** staan los van de selectie van de extractielaag onder **Algemeen → Extractie**.

| Tab | Inhoud |
|---|---|
| Algemeen | Documenten splitsen, Documentverwerking, Bedrag opmaak, Extractie, Elektronisch document |
| Classificatieregels | Regex-regels die documenten op bronnaam classificeren |
| AI-modellen | Aangepast getrainde modellen met hun labels, documenttypen en prioriteit |

## De instellingen Classificatie en extractie openen

Ga naar **Instellingen** → **Documentverwerking** → **Classificatie en extractie**.

## Welke instelling werkt bij welke processtap?

<figure><img src="../../../../.gitbook/assets/process-extraction-nl-20261028.png" alt="Proces van bestand tot herkende gegevens: invoer, documenttype, geëxtraheerde waarden en resultaat"><figcaption><p>Classificatie en extractie per processtap. Het diagram is schematisch; de actieve instellingen van je organisatie bepalen het werkelijke gedrag.</p></figcaption></figure>

Classificatie beantwoordt de vraag **“Wat voor soort document is dit?”**. Extractie beantwoordt **“Welke waarden bevat het?”**. De instellingen op deze pagina beïnvloeden verschillende punten in de verwerking en mogen niet als één enkele AI-schakelaar worden opgevat.

1. **Invoer voorbereiden:** Voor PDF's kan bestaande tekst of OCR worden gebruikt; ondersteunde elektronische documenten kunnen gestructureerde waarden leveren. Een geactiveerde splitsing kan een binnenkomend document scheiden op basis van de geconfigureerde barcode- of QR-criteria.
2. **Documenttype bepalen:** Classificatieregels en -modellen wijzen documenten toe aan een type en, indien nodig, een subtype. Deze toewijzing is te onderscheiden van de latere veld- en tabelextractie.
3. **Waarden extraheren:** Tabellen kunnen verschillende paden volgen, afhankelijk van de configuratie en de geldende opgeslagen regels. Kopvelden hebben hun eigen bronindicatoren. Het geselecteerde AI-model alleen verklaart dus niet elke rij- of veldwaarde.
4. **Het resultaat volgen:** Controleer in het validatiescherm welk tabeltabblad de rijen bevat en welke bronindicator een kopveld heeft. Ontbreekt een verwerkingsstap, lees dan de documentlogboeken voordat je instellingen wijzigt.

### Onderscheid tussen regelpad en AI-pad

Geschikte opgeslagen tabelregels kunnen de tabelextractie voor het betreffende sjabloon of de betreffende leverancier bepalen. Zonder geschikte regels kan het AI-pad worden gebruikt wanneer AI-tabelextractie is geactiveerd. Afzonderlijke kolommen kunnen eigen AI-opties hebben. Een kopveld dat door AI is ingevuld, betekent niet dat ook de tabel door AI is geëxtraheerd; kopvelden en tabellen worden afzonderlijk bepaald.

De diagnosehandleiding [Welk extractiepad is gebruikt?](../../../../overview-and-basics/faq/document-processing/which-extraction-path-was-used.md) legt tabbladen, bronaanduidingen en protocollen uit. De pagina [AI model](ai-model.md) legt de organisatiestandaard en de sjabloongebonden afwijkingen uit.

<figure><img src="../../../../.gitbook/assets/classify-overview-nl-1231.png" alt="Het tabblad Algemeen met Documenten splitsen en Documentverwerking."><figcaption><p>Bepaal eerst waar DocBits een bestand moet splitsen. Geef daarna aan hoeveel pagina’s DocBits per document moet verwerken.</p></figcaption></figure>

## Algemeen <a href="#general" id="general"></a>

{% hint style="warning" %}
Instellingen hier gelden voor de hele organisatie en voor documenten die daarna worden verwerkt. Start een document opnieuw om het met een gewijzigde instelling opnieuw te extraheren.
{% endhint %}

Open op het tabblad **Algemeen** de gewenste sectie. Controleer eerst of je de juiste organisatie hebt geselecteerd. DocBits slaat de meeste wijzigingen direct op. Wijzig je het **Barcodepatroon** en bevat het veld een waarde? Valideer het patroon voordat je het opslaat. Als je de versie van de tabelextractie wijzigt, vraagt DocBits om bevestiging.

### Documenten splitsen <a href="#document-splitting" id="document-splitting"></a>

**Split** bepaalt of een geüpload document in meerdere documenten wordt gesplitst wanneer op een van de pagina's een barcode voorkomt. De keuzelijst biedt:

* Standaard verwerkt DocBits het bestand als één document.
* **Gesplitst op barcode/QR-code** – het document wordt bij elke gedetecteerde barcode gesplitst.

<figure><img src="../../../../.gitbook/assets/classify-split-nl-1231.png" alt="Splitsen op barcode of QR-code met CODE-128 en QR-CODE als gekozen typen."><figcaption><p>Kies de typen die DocBits moet herkennen. Met een barcodepatroon kun je de splitsing beperken tot specifieke waarden. Dit veld is hier afgeschermd.</p></figcaption></figure>

Wanneer **Gesplitst op barcode/QR-code** is geselecteerd, verschijnen er twee velden bij:

* **Barcodetype** – een of meer barcodetypen om te detecteren, bijvoorbeeld *CODE-128* of *QR-CODE*.
* **Barcodepatroon** – een regex waaraan de barcodewaarde moet voldoen voordat de splitsing wordt gestart. Laat het veld leeg om op elke barcode van de geselecteerde typen te splitsen. Het patroon wordt gevalideerd voordat het wordt opgeslagen; een ongeldige expressie wordt direct gemeld.

Na een geslaagde splitsing wordt het bovenliggende document verwijderd en gaan de pagina's verder als afzonderlijke documenten die dezelfde batch delen.

<figure><img src="../../../../.gitbook/assets/anatomy-barcode-split.svg" alt="Isometrische illustratie van acht vellen in een bak, met een scanner die een barcode op vel 6 leest. Scheidingsbladen staan voor vel 3 en vel 6 en verdelen de vellen over drie documenten; één elastiek loopt rond de hele bak."><figcaption><p>Voorbeeld met het patroon <code>^INV\d{6}$</code>: de codes op vel 3 en vel 6 komen overeen en starten elk een nieuw document, de code op vel 4 komt niet overeen en splitst niets, en het elastiek staat voor de batch die de ontstane documenten delen.</p></figcaption></figure>

### Documentverwerking <a href="#document-processing" id="document-processing"></a>

**Pagina's om te verwerken** beperkt hoeveel pagina's per document worden ge-OCR'd, geclassificeerd en geëxtraheerd.

<figure><img src="../../../../.gitbook/assets/classify-process-nl-1231.png" alt="De waarde bij Pagina’s om te verwerken is 10."><figcaption><p>In dit voorbeeld verwerkt DocBits de eerste tien pagina’s en bewaart het hele document. Laat het veld leeg of vul 0 in om alle pagina’s te verwerken.</p></figcaption></figure>

* Leeg of **0** betekent dat alle pagina's worden verwerkt.
* Een getal *N* beperkt OCR, classificatie en extractie tot de eerste *N* pagina's. Het volledige document wordt nog steeds opgeslagen, weergegeven en geëxporteerd; pagina's boven de limiet worden alleen-lezen getoond.

### Bedrag opmaak <a href="#amount-formatting" id="amount-formatting"></a>

Twee schakelaars bepalen hoe bedragen worden vergeleken met stamgegevens en inkooporders.

<figure><img src="../../../../.gitbook/assets/classify-amount-nl-1231.png" alt="Beide opties voor het vergelijken van bedragen staan uit."><figcaption><p>Als je afronding en exacte overeenkomst allebei uit laat, geldt de standaardtolerantie.</p></figcaption></figure>

| Afronding toestaan | Exacte overeenkomst vereist | Toegestaan verschil bij het vergelijken van bedragen |
| --- | --- | --- |
| uit | uit | ±0,05 (standaardgedrag) |
| aan | uit | ±0,5 |
| uit | aan | geen, bedragen moeten exact overeenkomen |

Slechts één van de twee schakelaars kan tegelijk actief zijn; het inschakelen van de ene schakelt de andere uit. Kies de exacte overeenkomst alleen als uw stamgegevens en inkooporders dezelfde bedragen tot op de cent bevatten.

### Tabelextractie <a href="#table-extraction" id="table-extraction"></a>

{% hint style="info" %}
**Voorwaarden voor een werkende tabelextractie**

* Het documenttype heeft **tabelkolommen** (Instellingen → Documentverwerking → Documenttypen → [Tabelkolommen](../../global-settings/document-types/table-columns/README.md)). Zonder kolommen is er niets om in te extraheren.
* **Tabel extractie** of **AI-tabel extractie** is hieronder ingeschakeld, voor de hele organisatie.
* Het document heeft leesbare tekst: OCR is uitgevoerd, of E-Text wordt gebruikt voor digitaal aangemaakte PDF's ([OCR-instellingen](../ocr-settings.md)).
* Training en afwijkende AI-modellen gelden **per lay-out**, niet per leveranciersnaam. Een getrainde tabel geldt voor alle documenten die DocBits aan deze lay-out toewijst. Meestal komen die van één leverancier, maar ze kunnen ook van een andere leverancier met een sterk gelijkende lay-out komen.
{% endhint %}

Je kunt tabellen uit documenten extraheren door **Tabel extractie** of **AI-tabel extractie** in te schakelen. Een getrainde tabel (of die nu AI-gebaseerd of handmatig is) is altijd gekoppeld aan een herkende lay-out.

<figure><img src="../../../../.gitbook/assets/classify-table-nl-1231.png" alt="Onder Extractie staan beide opties voor tabelextractie aan."><figcaption><p>De eerste optie past opgeslagen regels toe. Met de tweede optie kan DocBits tabellen met AI uitlezen.</p></figcaption></figure>

**Tabel extractie** – Activeert regelgebaseerde tabelextractie. Tabellen worden per lay-out getraind op het validatiescherm (weergave voor tabelextractie).\
Meer informatie over trainen vind je [hier](../../../setup/document-training/training-line-fields-table-training/defining-tables-and-columns.md).

**AI-tabel extractie** – Gebruikt AI om tabellen van elke leverancier zonder training te extraheren. Zijn de resultaten voor één lay-out niet nauwkeurig genoeg, train de tabel dan met een document met deze lay-out; de opgeslagen regels krijgen voor deze lay-out dan voorrang op de AI.

**Gebruik tabelextractie via visie (AI)** – Kies de invoer voor AI-tabelextractie uit een keuzelijst met vier modi. Dit is een moduskeuze en geen aparte aan/uit-schakelaar. Het wijzigen van de geselecteerde modus slaat de instelling direct op:

* **Uit (alleen tekst)** – Alleen OCR-tekst wordt gebruikt.
* **Alleen afbeeldingen** – Alleen de pagina-afbeelding wordt gelezen.
* **Hybride (tekst en afbeeldingen)** – Tekstlaag en pagina-afbeelding worden in dezelfde aanvraag gecombineerd.
* **Automatisch (per document bepaald)** – DocBits kiest per document voor alleen tekst of voor hybride invoer.

<figure><img src="../../../../.gitbook/assets/classify-vision-nl-1231.png" alt="Keuzelijst met vier standen voor tabelextractie, met Uit (alleen tekst) geselecteerd."><figcaption><p>Gebruik tekst, afbeeldingen of beide. In de automatische stand kiest DocBits per document welke invoer het gebruikt.</p></figcaption></figure>

**Gebruik gestructureerde extractie (AI)** – De schakelaar bepaalt de standaard voor gestructureerde uitvoer van de organisatie. De gevraagde kolommen hangen af van de keuze in drie standen onder Use AI; sjabloonafwijkingen en leverancierstraining spelen ook mee. Lees de volledige [handleiding voor configuratie, voorvertoning en praktijkvoorbeeld](../../../../end-user-and-partner-section/end-user-section/ai-table/structured-output.md) voor Structured Output for Tables.

<figure><img src="../../../../.gitbook/assets/structured-output-settings-nl-20261104.png" alt="Huidige extractie-instellingen. Structured Output staat uit in deze bestaande configuratie; daarom wordt geen schemavoorbeeld getoond."><figcaption><p>Huidige extractie-instellingen. Structured Output staat uit in deze bestaande configuratie; daarom wordt geen schemavoorbeeld getoond.</p></figcaption></figure>

**Tabelextractie voor kostenelement** – Indien ingeschakeld kan DocBits kostenelementen op regelniveau uit tabellen extraheren en deze dienovereenkomstig classificeren.\
Een gedetailleerde uitleg vind je [hier](table-extraction-for-costing-element.md).

**Automatisch belastingcode ophalen** – Indien ingeschakeld vult het systeem automatisch het veld **Belastingcode** op het validatiescherm, mits er een belastingcodeveld is geconfigureerd.\
Meer informatie over deze instelling vind je [hier](auto-extract-tax-code.md).

**Extractieregels opslaan (alleen beheerders)** – Alleen beheerders kunnen in de tabeltraining op *Regels opslaan* klikken. Schakel dit in wanneer gebruikers steeds regels opslaan die de extractie van een leverancier verstoren.

**Verborgen velden extraheren** – Velden die in de veldinstellingen als verborgen zijn gemarkeerd, worden ook geëxtraheerd. Gebruik dit wanneer een waarde nodig is voor een regel of een export, maar niet op het validatiescherm mag verschijnen.

**AI-model** – Stelt het organisatiemodel in voor veld- en tabelextractie. Het menu biedt Full, Fast, Nexus, Nexus Flash, Auto en Auto Nexus. Controleer beschikbaarheid, kwaliteit, looptijd en kosten met representatieve documenten. Een laag is niet voor elk document de meest nauwkeurige of de snelste. Sjabloonafwijkingen kunnen de organisatie-instelling vervangen. De tabel onder de selector toont:

* Welke **leveranciers** welk AI-model gebruiken
* Of ze gestructureerde extractie (AI) en E-Text gebruiken
* Opties om een regel te verwijderen en de leverancier zo naar de standaard terug te zetten

Deze instelling wordt in detail uitgelegd [hier](ai-model.md).

#### Waarom ziet de tabel er per leverancier anders uit?

Tabelverwerking hangt af van de opgeslagen regels en instellingen in de context van de betreffende leverancier of het betreffende sjabloon:

* **Opgeslagen regels** (tabeltraining): positie van de tabel en de koppeling van de kolommen op de lay-out van die leverancier.
* **AI-tabeltags en opmaakregels**: aanwijzingen die de gebruiker voor de AI-tabel van die lay-out heeft opgeslagen.
* **Sjabloonspecifiek AI-model:** De keuze op het validatiescherm wordt per organisatie en per huidig extractiesjabloon opgeslagen. Die wijzigt niet automatisch elk sjabloon van dezelfde leverancier. Zonder afwijking geldt de toepasselijke organisatie-instelling.

Leverancier A met opgeslagen regels toont dus een deterministische tabel in het tabblad *Extracted table* van het validatiescherm, terwijl leverancier B zonder regels de *AI Extracted table* krijgt. Om leverancier B zich als A te laten gedragen, train je de tabel van B één keer. Om een leverancier te resetten, verwijder je de regels op het validatiescherm of reset je de trainingsgegevens in de tabel van AI-model. Dit veronderstelt dat DocBits A en B aan verschillende lay-outs toewijst: delen beide een lay-out, dan delen ze ook de opgeslagen regels en geldt het verwijderen van de regels voor allebei.

#### Voorkeurssleutels

Elke schakelaar in deze sectie wordt opgeslagen als organisatievoorkeur. Gebruik de sleutel wanneer je de waarde instelt via de API (`/preferences/set_preference`), een script of de DocBits MCP (`set_preference`).

| Instelling | Voorkeurssleutel | Waarden | Standaard | Bereik |
|---|---|---|---|---|
| Split | `SPLIT_DOCUMENT_ON_BARCODE` | `true` / `false` | `false` | Organisatie |
| Barcodetype | `SPLIT_DOCUMENT_BARCODE_TYPE` | lijst met namen van barcodetypen | leeg | Organisatie |
| Barcodepatroon | `SPLIT_DOCUMENT_BARCODE_PATTERN` | regex-string | leeg | Organisatie |
| Pagina's om te verwerken | `RESTRICT_TO_PAGES` | getal; leeg of `0` = alle pagina's | `150` (zie opmerkingen) | Organisatie |
| Afronding toestaan tijdens het vergelijken van bedragen | `AMOUNTS_ROUNDING` | `true` / `false` | `false` | Organisatie |
| Vereist exacte overeenkomst voor bedragvergelijking | `AMOUNTS_NO_ROUNDING` | `true` / `false` | `false` | Organisatie |
| Tabel extractie | `TABLE_EXTRACTION_SETTING` | `true` / `false` | `false` | Organisatie |
| AI-tabel extractie | `USE_AI_TABLE_EXTRACTION` | `true` / `false` | `false` | Organisatie |
| Gebruik tabelextractie via visie (AI) | `TABLE_EXTRACTION_VISION_MODE` | `off`, `vision`, `hybrid`, `auto`; zonder waarde bepaalt de oude voorkeur de modus | leeg, wordt `off` (zie opmerkingen) | Organisatie |
| Visuele tabelextractie (oude schakelaar) | `TABLE_EXTRACTION_USE_VISION` | `true` / `false`; betekent in de praktijk `vision` | `false` | Organisatie |
| Gebruik gestructureerde extractie (AI) | `USE_STRUCTURED_EXTRACTION` | `true` / `false` | standaard van de omgeving (zie opmerkingen) | Organisatie; afwijking per lay-out mogelijk |
| Tabelextractie voor kostenelement | `CHARGES_TABLE_EXTRACTION` | `true` / `false` | `false` | Organisatie |
| Automatisch belastingcode ophalen | `AUTO_EXTRACT_TAX_CODE` | `true` / `false` | `false` | Organisatie |
| Extractieregels opslaan (alleen beheerders) | `ONLY_ADMIN_CAN_SAVE_RULES` | `true` / `false` | `false` | Organisatie |
| Verborgen velden extraheren | `EXTRACT_HIDDEN_FIELDS` | `true` / `false` | `true` | Organisatie |
| AI-model | `AI_MODEL` | niveaunaam: Full, Fast, Nexus, Nexus Flash, Auto, Auto Nexus (ingesteld via de selector AI-model; de opgeslagen technische waarden worden door DocBits beheerd) | standaard van de omgeving (zie opmerkingen) | Organisatie; afwijking per lay-out mogelijk |
| Versie van tabelextractie (bevestiging) | `TBL_EXT_VERSION` | versiestring | – | Organisatie |
| OCR-instellingen → AI-gegevens voor tabellen gebruiken indien beschikbaar | `USE_AI_DATA_FOR_TABLE` | `true` / `false` | `true` | Organisatie |
| OCR-instellingen → Elektronische tekst gebruiken indien beschikbaar | `USE_ETEXT_IF_AVAILABLE` | `true` / `false` | `true` | Organisatie; afwijking per lay-out mogelijk |

Opmerkingen:

* Booleaanse voorkeuren worden als de strings `true` / `false` opgeslagen. Een sleutel die niet is ingesteld, gebruikt de standaard van die instelling; de UI toont **Verborgen velden extraheren** als aan zolang de sleutel niet is ingesteld. Ga er niet van uit dat elke ontbrekende sleutel false betekent. Bij de meeste van deze sleutels zet DocBits `1` of `0` om in `true` / `false`. Dat gebeurt niet bij elke sleutel: `USE_STRUCTURED_EXTRACTION`, `EXTRACT_HIDDEN_FIELDS` en `CHARGES_TABLE_EXTRACTION` bijvoorbeeld worden precies opgeslagen zoals je ze verstuurt. Stuur altijd `true` of `false`.
* `RESTRICT_TO_PAGES`: zolang je organisatie geen eigen waarde heeft opgeslagen, geldt de standaard van `150` pagina's. Een opgeslagen lege waarde of `0` betekent alle pagina's.
* `AI_MODEL` en `USE_STRUCTURED_EXTRACTION` hebben geen vaste standaard: zolang je organisatie geen eigen waarde heeft opgeslagen, geldt de standaard van je DocBits-omgeving. De instellingenpagina toont de waarde die geldt. Bij een nieuwe lay-out zonder opgeslagen tabelregels kan DocBits gestructureerde extractie automatisch inschakelen en dat voor de lay-out opslaan, zie [Structured Output voor tabellen](../../../../end-user-and-partner-section/end-user-section/ai-table/structured-output.md).
* Een niet-ingestelde `TABLE_EXTRACTION_VISION_MODE` wordt afgeleid van de oude schakelaar `TABLE_EXTRACTION_USE_VISION`: `true` wordt `vision`, al het andere `off`.
* Een gewijzigde sleutel geldt voor documenten die daarna worden verwerkt. Start een document opnieuw om het met de nieuwe instelling opnieuw te extraheren.
* `AI_MODEL`, `USE_STRUCTURED_EXTRACTION` en `USE_ETEXT_IF_AVAILABLE` kun je voor één lay-out laten afwijken: een beheerder opent een document met deze lay-out op het validatiescherm en wijzigt de instelling onder **More options**. De afwijking krijgt dan voorrang op de organisatievoorkeur en het document start opnieuw. Zie [Leveranciersspecifiek AI-model](../../../../end-user-and-partner-section/end-user-section/validation-screen/supplier-specific-ai-model-for-field-and-table-extraction.md) en [Structured Output voor tabellen](../../../../end-user-and-partner-section/end-user-section/ai-table/structured-output.md).
* Via de [DocBits MCP](../../../../advanced-functions-and-tools/docbits-mcp/README.md) leest `get_preference` een sleutel en schrijft `set_preference` die. Voor schrijven zijn beheerdersrechten van de organisatie nodig.

### Elektronisch document <a href="#electronic-document" id="electronic-document"></a>

**Proces Niet-ondersteund ZUGFeRD PDF** – Indien ingeschakeld worden niet-ondersteunde **ZUGFeRD**-versies als standaard-PDF's verwerkt en wordt de ingebedde XML genegeerd.

De lijst met ondersteunde **ZUGFeRD**-versies vind je [hier](../../global-settings/document-types/edi/zugferd/README.md).

<figure><img src="../../../../.gitbook/assets/classify-edoc-nl-1231.png" alt="De verwerking van niet-ondersteunde ZUGFeRD-pdf’s staat aan."><figcaption><p>Ondersteunt DocBits de ZUGFeRD-versie niet? Met deze optie verwerkt DocBits de pdf en negeert het ingesloten XML-bestand.</p></figcaption></figure>

## Classificatieregels <a href="#classification-rules" id="classification-rules"></a>

Het tabblad **Classificatieregels** toont de regels die tijdens de verwerking automatisch een documenttype toewijzen. Elke regel vergelijkt een **regex-patroon** met de bronnaam van het document en stelt bij een treffer het documenttype en optioneel een subdocumenttype in.

Schakel naar het tabblad door boven aan de pagina op **Classificatieregels** te klikken.

<figure><img src="../../../../.gitbook/assets/classify-rules-nl-1231.png" alt="Zoeken op kolom, de knop Toevoegen en de kolommen van de classificatieregels."><figcaption><p>Zoek eerst naar een bestaande regel. Kies Toevoegen om een nieuwe regel te maken.</p></figcaption></figure>

De tabel heeft één rij per regel, met deze kolommen:

* **Type** – waar het patroon wordt toegepast. Er zijn twee typen: **Barcode** en **E-Mail**.
* **Patroon** – de regex die voor de regel is opgeslagen.
* **Documenttype** – het documenttype dat wordt toegewezen wanneer het patroon overeenkomt.
* **Subdocumenttype** – het subdocumenttype dat wordt toegewezen wanneer het patroon overeenkomt.
* **Suborganisatie** – de suborganisatie waartoe de regel beperkt is. Leeg betekent dat de regel voor alle suborganisaties geldt.
* **Acties** – het rijenmenu met *Bewerken* en *Verwijderen*.

Het zoekveld boven de tabel filtert alle kolommen, inclusief de weergegeven labels van de keuzelijstkolommen.

### Een nieuwe classificatieregel toevoegen

1.  Klik boven de tabel op **Toevoegen**.

    <figure><img src="../../../../.gitbook/assets/classify-rule-nl-1231.png" alt="Leeg venster Classificatieregel configureren met het veld Patroon en de optie Toon hulp."><figcaption><p>Type bepaalt welke bronnaam DocBits met het patroon vergelijkt. Documenttype bepaalt welke categorie het document bij een overeenkomst krijgt.</p></figcaption></figure>
2. Vul de velden in:
   * **Patroon** (verplicht) – de regex waarnaar de regel zoekt.
   * **Type** (verplicht) – **Barcode** of **E-Mail**. Dit bepaalt tegen welke bronnaam het patroon wordt vergeleken.
   * **Suborganisatie** *(optioneel)* – beperkt de regel tot één suborganisatie.
   * **Documenttype** – het documenttype dat wordt toegewezen wanneer het patroon overeenkomt.
   * **Subdocumenttype** *(optioneel)* – een specifieker type; de lijst hangt af van het geselecteerde documenttype. Het wijzigen van het documenttype wist het subdocumenttype.
3.  Klik op **Opslaan**.

Het dialoogvenster valideert het patroon voordat het opslaat. Een patroon dat al door een andere regel wordt gebruikt, wordt geweigerd met een melding dat het patroon al bestaat; een leeg patroon wordt geweigerd met de melding over het verplichte veld.

#### Patroonhulp

De schakelaar **Toon hulp** onder het patroonveld opent een inline naslagwerk met de indelingen van de bronnaam waartegen het patroon wordt vergeleken:

* **O365** – `Gedeelde e-mail + map › Gedeelde e-mail › Map › E-mail › ID`
* **Gmail** – `E-mail + Map › Map › E-mail › ID`

<figure><img src="../../../../.gitbook/assets/classify-help-nl-1231.png" alt="Veldvolgorde bij O365 en Gmail en voorbeelden van reguliere expressies."><figcaption><p>Controleer de veldvolgorde voor je e-maildienst. In de bronnaam scheidt een dubbele punt de velden.</p></figcaption></figure>

Voorbeelden uit het paneel:

* `.*@acme\.de.*` – elke bron uit die mailbox
* `^ap@acme\.de:.*` – een specifieke mailbox, elke map

Tip: veranker met `^` / `$` voor exacte overeenkomsten, escape punten als `\.`, en gebruik `:` als scheidingsteken tussen velden. De eerste set velden die in de bronnaam voorkomt, wint.

Gebruik je het type **E-Mail**, dan wordt het patroon vergeleken met de mailbox- en mapnamen van de geïmporteerde mail, niet met de inhoud van het document.

### Een classificatieregel bewerken

1.  Klik op de drie puntjes in de kolom **Acties** van de regel die je wilt wijzigen.
2.  Selecteer **Bewerken**. Het dialoogvenster opent met de huidige waarden van de regel.
3. Breng je wijzigingen aan in het patroon, het type, de suborganisatie, het documenttype of het subdocumenttype.
4.  Klik op **Opslaan**.

Dezelfde validatie geldt als bij het toevoegen van een regel: het patroon mag niet leeg zijn en mag niet het patroon van een andere regel dupliceren.

### Een classificatieregel verwijderen

1. Klik op de drie puntjes in de kolom **Acties**.
2. Selecteer **Verwijderen**.

De regel wordt direct uit de lijst verwijderd. Het verwijderen van een regel verandert niets aan documenten die er al mee zijn geclassificeerd.

## AI-modellen <a href="#ai-models" id="ai-models"></a>

Het tabblad **AI-modellen** toont de aangepast getrainde modellen die beschikbaar zijn voor documentclassificatie en hun labels. Het verschijnt alleen wanneer de module voor modellen en labels voor je organisatie is ingeschakeld.

<figure><img src="../../../../.gitbook/assets/classify-models-nl-1231.png" alt="Het tabblad AI-modellen toont de melding Geen gegevens gevonden!"><figcaption><p>De lijst is leeg als je organisatie nog geen eigen modellen voor documentclassificatie heeft.</p></figcaption></figure>

Is er geen aangepast model voor de organisatie beschikbaar, dan toont het tabblad *Geen gegevens gevonden!*.

### Models

Elk model is een uitklapbare regel met:

* De **modelnaam** en een badge **Standaard** bij het model dat wordt gebruikt wanneer niets anders van toepassing is.
* Het aantal **labels** dat voor dat model is getraind.
* Per model, na uitklappen: **Type**, **Alleen eerste pagina** en **Versie**.

Onder die informatie staan de labels van het model.

### Labels

Labels zijn wat het model leert. Elk label koppelt een patroon dat het model herkent aan een documenttype.

* **Naam** – de naam van het label.
* **Volgend model** – een model dat de uitvoer van dit label verder verwerkt.
* **Documenttype** – het documenttype dat het label toewijst.
* **Subdocumenttype** – een specifieker type voor het label.
* **Prioriteit** – de volgorde waarin de labels worden beoordeeld; lagere nummers eerst.

Het zoekveld boven de labeltabel filtert de labels van het geselecteerde model.

### Een label bewerken

Klik op het penpictogram in een labelrij om het bewerkingsvenster te openen. Het biedt **Volgend model** en **Documenttype**; stel een van beide in, want het venster vereist of een volgend model of een documenttype. Klik op **Opslaan** om de wijziging toe te passen.

## Gerelateerde pagina's

* [AI Table](../../../../end-user-and-partner-section/end-user-section/ai-table/README.md)
* [Structured Output voor tabellen](../../../../end-user-and-partner-section/end-user-section/ai-table/structured-output.md)
* [AI-model](ai-model.md) – de zes extractielagen en hoe een leverancier een eigen model krijgt
* [Automatisch belastingcode ophalen](auto-extract-tax-code.md)
* [Tabelextractie voor kostenelement](table-extraction-for-costing-element.md)
* [OCR-instellingen](../ocr-settings.md)
