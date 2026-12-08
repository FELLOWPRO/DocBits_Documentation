# Meer instellingen

## Overzicht

**Meer instellingen** bevat de opties die bij één documenttype horen, bijvoorbeeld de factuur. Een instelling die je hier inschakelt, geldt alleen voor dat documenttype. De pagina bestaat uit uitklapbare kaarten, één per onderwerp. Open een kaart om de instellingen ervan te zien.

<figure><img src="../../../../../.gitbook/assets/doc-type-settings-overview-20261207-nl.png" alt="De pagina Meer instellingen van het documenttype Factuur met elf ingeklapte kaarten: Inkooporder, Lay-outs beheren, Aangepaste validatieregels, Transformatieregels, Goedkeuring en afwijzing, Vertex belastingverificatie, Validatie van elektronische facturen, Tabel extractie, Validatie van het totaalbedrag, Exportinstellingen en Duplicaatdetectie"><figcaption><p>De kaarten van de pagina Meer instellingen, allemaal ingeklapt.</p></figcaption></figure>

## Toegang

1. Navigeer naar **Instellingen** → **Documentverwerking** → **Documenttypen**.
2. Selecteer op de kaart van het documenttype het **tandwielpictogram** (**Meer instellingen**).

De broodkruimel boven aan de pagina toont het pad naar **Meer instellingen**. Welke kaarten je ziet, hangt af van het documenttype: **Vertex belastingverificatie** en **Validatie van elektronische facturen** verschijnen alleen voor de factuur, **Total Amount Validation** voor factuur, orderbevestiging, creditnota en klantorders, en de extra schakelaars van **Duplicaatdetectie** alleen voor de factuur. De koppelingen **Manage Validation Rules** en **Manage Transformation Rules** verschijnen alleen zolang de bijbehorende schakelaar aan staat. De Settings Assistant rechts op de pagina legt de instellingen van de geopende kaart uit.

| Kaart | Wat je daar instelt |
| ----- | ------------------- |
| Inkooporder | PO-matching, toleranties, export van PO-regels, leveranciersartikelnummers |
| Lay-outs beheren | Schakelaar voor het overzicht Lay-outs beheren |
| Aangepaste validatieregels | Je eigen validatieregels voor dit documenttype |
| Transformatieregels | Regels die een waarde lezen, stapsgewijs wijzigen en terugschrijven |
| Goedkeuring en afwijzing | Goedkeuringsworkflow en de formulieren voor beoordeling en afwijzing |
| [Vertex belastingverificatie](vertex-tax-verification.md) | Het formulier voor de Vertex-belastingverificatie ontwerpen |
| Validatie van elektronische facturen | Validatie van XRechnung-, ZUGFeRD- en Factur-X-facturen |
| Tabel extractie | De validatie van geëxtraheerde tabellen overslaan |
| [Validatie van het totaalbedrag](total-amount-validation.md) | Tolerantie voor de controle van het totaalbedrag |
| Exportinstellingen | Meerdere exportconfiguraties, PDF-formaat, alternatieve export |
| Duplicaatdetectie | Dubbele documenten detecteren en blokkeren |

## Inkooporder

De kaart **Inkooporder** (**Afstemming en validatie van inkooporders**) bepaalt hoe documenten van dit type worden gematcht met inkooporders.

<figure><img src="../../../../../.gitbook/assets/doc-type-settings-po-card-20261207-nl.png" alt="De geopende kaart Inkooporder met de schakelaars Inkooporder, PO-match serverzijde met PO-matchingregels configureren, PO-tabel in layout builder en de overige opties, met de toleranties eronder"><figcaption><p>De kaart Inkooporder met zijn opties.</p></figcaption></figure>

* [**Inkooporder**](purchase-order/purchase-order.md): Schakelt in of het document wordt verwerkt in het scherm Inkoopordermatching. Je kunt ook specificeren op welke hoeveelheid de matching wordt gebaseerd.
* [**PO-match serverzijde**](purchase-order/purchase-order-matching-rules.md): Matcht met de configureerbare regelset. **PO-matchingregels configureren** opent de [pagina met regels](purchase-order/purchase-order-matching-rules.md).
* [**PO-tabel in layout builder**](purchase-order/po-table-in-layout-builder.md): Maakt het mogelijk om inkoopordertabellen op te nemen in de layout builder voor aangepaste documentlay-outs.
* [**Automatische controle op PO-updates**](purchase-order/auto-check-for-po-updates.md): Toont een visuele indicator in het scherm Inkoopordermatching wanneer een inkooporder is bijgewerkt, zodat gebruikers worden aangespoord te verversen.
* **Automatische update van PO-gegevens**: Werkt de PO-gegevens automatisch bij wanneer nieuwe gegevens beschikbaar zijn. Deze schakelaar hoort bij **Automatische controle op PO-updates**.
* [**Status van verbruikte PO-regel**](purchase-order/consumed-po-line-status.md): Past kleurcodering toe op inkooporderregels in het matchingscherm.
* [**Bereken PO-eenheidsprijs**](purchase-order/calculate-po-unit-price.md): Berekent de PO-eenheidsprijs met behulp van het nettobedrag en de hoeveelheid, in plaats van deze te extraheren.
* [**Exporteer niet-overeenkomende inkooporderregels**](purchase-order/export-not-matched-po-lines.md): Wanneer uitgeschakeld, worden alleen gematchte regels geëxporteerd. Wanneer ingeschakeld, worden alle inkooporderregels geëxporteerd, zelfs als ze niet zijn gematcht.
* **Negeer reeds overeenkomende regels**: Slaat regels over die al zijn gematcht tijdens een nieuw matchingproces.
* [**Status van documentinkooporder bijwerken**](purchase-order/update-document-purchase-order-status.md): Werkt de kolom **PO-status** op het dashboard bij wanneer de status van de inkooporder verandert.
* [**Automatische export toestaan voor niet-overeenkomende inkooporderregels**, **Automatische matching en export zichtbaar voor** en **Gebruik de regels 'Nettobedrag' voor het overeenkomende totaal dat zichtbaar is voor**](purchase-order/auto-match-and-export-options.md): Bepalen wie de snelkoppelingen Auto Match & Export ziet en welke documenten automatisch mogen exporteren.

* [**Matchable PO lines only**](purchase-order/purchase-order.md): Laadt alleen de inkooporderregels die nog kunnen worden gematcht. Gebruikers kunnen alle regels op het scherm voor PO-matching tonen. De schakelaar verschijnt wanneer **Inkooporder** en **PO-match serverzijde** aan staan, en heeft geen effect zolang **Exporteer niet-overeenkomende inkooporderregels** of **Allow pre-payment before goods receipt** aan staat, omdat die elke inkooporderregel nodig hebben.
* [**Allow pre-payment before goods receipt**](purchase-order/purchase-order.md#vooruitbetaling-vóór-goederenontvangst): Matcht een factuur met de bestelde hoeveelheid in plaats van de ontvangen hoeveelheid. Verschijnt alleen voor de factuur, met **Inkooporder** aan en als gematchte hoeveelheid **Ontvangen hoeveelheid**.
* [**Export quantity in base unit of measure**](purchase-order/export-quantity-in-base-unit-of-measure.md): Rekent de geëxporteerde hoeveelheid en eenheidsprijs van gematchte regels om naar de basiseenheid van de inkooporderregel.

### De matchingregels als diagram bekijken

DocBits kan de actieve regelset voor PO-matching als stroomdiagram tekenen, zodat je ziet in welke volgorde de regels worden geprobeerd en waar de matching stopt. Schakel **PO-match serverzijde** in, klik op **PO-matchingregels configureren** en daarna op **Regels weergegeven als diagram**. Het diagram, de fasen ervan en een uitgewerkt voorbeeld worden beschreven op de pagina [Regels voor het matchen van inkooporders](purchase-order/purchase-order-matching-rules.md#regelset-als-diagram). Voor het pad dat een enkel document heeft afgelegd, zie [Touchless Intelligence: PO-matchingdiagnose](../../../../analytics-dashboard/touchless-intelligence/touchless-po-matching-diagnosis.md).

### PO-tolerantie-instelling

<figure><img src="../../../../../.gitbook/assets/doc-type-settings-po-tolerance-nl.png" alt="Het blok PO-tolerantie-instelling met tolerantie voor hoeveelheid en eenheidsprijs"><figcaption><p>Tolerantie voor hoeveelheid en eenheidsprijs.</p></figcaption></figure>

De [**PO-tolerantie-instelling**](purchase-order/purchase-order-tolerance-settings-additional-purchase-order-tolerance.md) is een schakelaar. Wanneer die aan staat, kun je tolerantieniveaus instellen voor hoeveelheid en eenheidsprijs, zodat kleine afwijkingen niet als mismatches worden gemarkeerd. Voor elke waarde kies je de hoeveelheid en de eenheid, een absolute **Waarde** of een percentage (**%**). Een percentage moet tussen 1 en 100 liggen. Het blok bevat ook de [**Extra PO-tolerantie-instelling**](purchase-order/purchase-order-tolerance-settings-additional-purchase-order-tolerance.md#instelling-om-extra-aankooporder-tolerantie-instellingen-te-configureren) voor vracht, kosten en belastingen, en de [**PO-uitschakelstatussen**](purchase-order/purchase-order-disable-statuses.md).

{% hint style="info" %}
Wanneer de schakelaar **PO-tolerantie-instelling** aan staat, komen de toleranties voor eenheidsprijs en hoeveelheid uit deze instellingen van het documenttype en niet uit de regelset. Het regeldiagram op de [pagina met PO-matchregels](purchase-order/purchase-order-matching-rules.md) toont in dat geval een opmerking.
{% endhint %}

### Leveranciersartikelnummerkaart

<figure><img src="../../../../../.gitbook/assets/doc-type-settings-po-supplier-item-map-nl.png" alt="De tabel Leveranciersartikelnummerkaart"><figcaption><p>De Leveranciersartikelnummerkaart.</p></figcaption></figure>

De [**Leveranciersartikelnummerkaart**](purchase-order/supplier-item-number-map-admin-documentation.md) koppelt artikelnummers van leveranciers aan je interne artikelnummers, zodat regels ook matchen wanneer de leverancier zijn eigen nummers gebruikt. Zoek per kolom om een invoer te vinden.

## Lay-outs beheren, aangepaste validatieregels en transformatieregels

Drie kaarten staan direct onder de kaart Inkooporder:

* **Lay-outs beheren** schakelt het overzicht Lay-outs beheren in voor dit documenttype. Zie de [Layout Manager](../layout-manager/README.md).
* **Aangepaste validatieregels** schakelt je eigen validatieregels in. **Validatieregels beheren** opent ze. Zie [Aangepaste validatieregels](../custom-validation-rules.md).
* **Transformatieregels** schakelt de transformatieregels in. **Transformatieregels beheren** opent ze. Zie [Transformatieregels](../transformation-rules/).

<figure><img src="../../../../../.gitbook/assets/doc-type-settings-rule-toggles-nl.png" alt="De kaarten Lay-outs beheren, Aangepaste validatieregels en Transformatieregels"><figcaption><p>De drie kaarten met hun schakelaars.</p></figcaption></figure>

## Goedkeuring en afwijzing

De kaart **Goedkeuring en afwijzing** bevat de goedkeuringsworkflow en de formulieren die gebruikers zien terwijl ze een document beoordelen of afwijzen.

<figure><img src="../../../../../.gitbook/assets/doc-type-settings-approval-20261207-nl.png" alt="De geopende kaart Goedkeuring en afwijzing met Goedkeuren vóór export ingeschakeld en de opties Goedkeuren voor export V2, Tweede goedkeuring, Goedkeuringsstempel, Goedkeuringsgeschiedenis, Ontwerp in beoordelingsformulier en Ontwerp afwijzingsformulier"><figcaption><p>De kaart Goedkeuring en afwijzing.</p></figcaption></figure>

* **Goedkeuren vóór export**: Documenten moeten worden goedgekeurd voordat ze kunnen worden geëxporteerd; tot dan wachten ze op een beoordelaar. **Ontwerpgoedkeuringsformulier** opent de **Lay-outbouwer** voor het goedkeuringsscherm. Zorg dat beoordelaars en rechten bestaan voordat je de schakelaar inschakelt.
* **Goedkeuren voor export V2**: Activeert Goedkeuring V2, die dynamische velden ondersteunt in plaats van statische. Verschijnt alleen zolang **Goedkeuren vóór export** aan staat.
* **Tweede goedkeuring**: Voegt een extra laag van goedkeuring toe.
* [**Goedkeuringsstempel**](approval/approval-stamp.md): Voegt een stempel toe aan het document wanneer het is goedgekeurd.
* [**Goedkeuringsgeschiedenis**](approval/approval-history.md): Toont de goedkeuringsgeschiedenis in het goedkeuringsscherm en in de veldvalidatie.
* **Ontwerp in beoordelingsformulier**: Configureert de lay-out van het beoordelingsformulier met de **Lay-outbouwer**.
* **Ontwerp afwijzingsformulier**: Configureert de lay-out van het afwijzingsformulier met de **Lay-outbouwer**.

Voor de **Lay-outbouwer** zie de [Layout Manager](../layout-manager/README.md).

## Vertex belastingverificatie

De kaart **Vertex belastingverificatie** bevat **Ontwerp Vertex Belastingverificatie**. Deze opent de Lay-outbouwer voor het formulier dat gebruikers zien wanneer DocBits de belasting van de verkoper vergelijkt met de belasting die Vertex heeft berekend.

<figure><img src="../../../../../.gitbook/assets/doc-type-settings-vertex-tax-verification-nl.png" alt="De kaart Vertex belastingverificatie voor het documenttype Factuur met de koppeling Ontwerp Vertex Belastingverificatie"><figcaption><p>De kaart Meer instellingen van de factuur met Ontwerp Vertex Belastingverificatie.</p></figcaption></figure>

De schakelaar **Vertex Tax Integration** staat onder **Settings → Third-party integrations → Vertex Tax** (de kaart **Vertex Tax Integration** onder **Instellingen → Module → Bestellen & Financiering** verwijst er alleen naar). Zie [Vertex belastingverificatie](vertex-tax-verification.md) voor de installatie van de integratie, de trigger **Before Export** of **Before Approval**, de toleranties en het resultaatscherm.

## Validatie van elektronische facturen

De kaart **Validatie van elektronische facturen** schakelt de validatie van binnenkomende e-facturen in en laat je bepalen of de leverancier een bericht krijgt wanneer een factuur wordt afgewezen. Gebruik de kaart wanneer je e-facturen ontvangt en ongeldige facturen bij binnenkomst wilt afvangen; de leverancier informeren is optioneel, dus controleer of je leveranciers zulke berichten moeten ontvangen voordat je de schakelaar inschakelt. Zie [Validatie van elektronische facturen](../../../document-processing/e-documents/validation-rules/README.md).

## Tabel extractie

<figure><img src="../../../../../.gitbook/assets/doc-type-settings-table-extraction-nl.png" alt="De kaart Tabel extractie"><figcaption><p>De kaart Tabel extractie.</p></figcaption></figure>

* **Tabelvalidatie overslaan**: Omzeilt de standaardvalidatie van tabelgegevens. Met de schakelaar aan wordt de tabel nog steeds gecontroleerd, maar het resultaat wordt altijd als geldig behandeld, zodat geëxtraheerde tabelregels nooit als ongeldig worden gemeld. DocBits wordt er niet sneller door. Validatie overslaan verlaagt de bescherming tegen verkeerd geëxtraheerde regels, dus gebruik het alleen voor documenttypen waarvan de tabelinhoud elders wordt gecontroleerd.

## Controle van het totaalbedrag

<figure><img src="../../../../../.gitbook/assets/doc-type-settings-total-amount-20261207-nl.png" alt="De geopende kaart Validatie van het totaalbedrag met de ingeschakelde schakelaar Houd rekening met een tolerantie voor het totale bedrag en de velden Maximale verschil en Eenheid"><figcaption><p>De kaart Validatie van het totaalbedrag met ingeschakelde tolerantie.</p></figcaption></figure>

De kaart **Validatie van het totaalbedrag** bepaalt hoe strikt het berekende totaalbedrag van een document wordt vergeleken met het geëxtraheerde: een exacte overeenkomst, of een tolerantie als bedrag of percentage. De kaart wordt getoond voor factuur, orderbevestiging, creditnota en klantorders. Zie [Validatie van het totaalbedrag](total-amount-validation.md).

## Exportinstellingen

<figure><img src="../../../../../.gitbook/assets/doc-type-settings-export-20261207-nl.png" alt="De kaart Exportinstellingen"><figcaption><p>De kaart Exportinstellingen.</p></figcaption></figure>

* **Meerdere exporten**: Staat meer dan één exportconfiguratie voor het documenttype toe. Standaard staat de schakelaar uit; zonder wordt een tweede exportconfiguratie voor hetzelfde documenttype geweigerd. Gebruik hem bewust: meerdere configuraties die naar hetzelfde ERP exporteren, kunnen dubbele boekingen veroorzaken.
* **Exporteer naar PDF-formaat**: **Exportbestandsformaat** stelt het PDF-formaat in dat wordt gebruikt bij het exporteren van documenten, bijvoorbeeld **Origineel document**.
* [**Alternatieve export**](purchase-order/alternate-export.md): Stelt een alternatieve export in voor een gekozen documentstatus. Kies de **Status** en de **Exportconfiguratie** die ervoor wordt uitgevoerd en schakel de instelling daarna in.

## Duplicaatdetectie

<figure><img src="../../../../../.gitbook/assets/doc-type-settings-duplicate-detection-nl.png" alt="De kaart Duplicaatdetectie"><figcaption><p>De kaart Duplicaatdetectie.</p></figcaption></figure>

De kaart bevat **Detectie van dubbele documenten** met de velden die bepalen wat als duplicaat telt en het interval waarin documenten worden vergeleken, plus de opties **Detectie van dubbele facturen**, **Dubbele documentexport blokkeren** en **Negeer de belastingvrije lijn**. Alle drie dragen het label **Aanbevolen**. **Negeer de belastingvrije lijn** staat standaard aan. Zie [Duplicaatdetectie](duplicate-document-handling.md) voor hoe een gemarkeerd document wordt afgehandeld.
