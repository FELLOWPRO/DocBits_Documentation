# Module

Modules zijn optionele functies die u voor uw organisatie in- of uitschakelt. Het inschakelen van een module maakt de functie beschikbaar voor gebruikers; sommige modules vragen ook extra configuratie of een extra abonnement, zoals hieronder aangegeven.

Open ze via **Instellingen → Module** (zijbalkgroep **Documentverwerking**). De modules zijn verdeeld over drie pagina's: **Bestellen & Financiering**, **Dashboards en analyses** en **Documentintegratie**. Alleen beheerders kunnen deze pagina's openen. Waar een module een eigen handleiding heeft, is die in de tabellen gelinkt.

{% hint style="info" %}
**Wijzigingen worden direct opgeslagen.** Elke schakelaar en elke lijst op deze pagina's wordt opgeslagen zodra u hem wijzigt, en er verschijnt een korte bevestiging. Er is geen **Opslaan**-knop voor de hele pagina; de uitzonderingen staan in de tabellen. Instellingen gelden voor de hele organisatie, niet voor één documenttype. Gebruik **Zoekinstellingen** om een instelling te vinden: kaarten zonder treffer worden gedimd.
{% endhint %}

Schakelaars die een betaalde functie starten (**Workflow Builder**, **Document scannen**, **DocBits-operator**, **AI Workforce**, **Leveranciersportaal** en **BOD-verbindingsstroom**) tonen eerst een bevestigings- of abonnementsdialoog. De schakelaar blijft uit tot u bevestigt. Controleer in de dialoog het abonnement en uw contractvoorwaarden.

## Order & Finance

Deze pagina regelt alles rond inkooporders, boekhouding en klantorders. Ze heeft vier kaarten. **Inkooporder** is open zodra u de pagina opent; de andere zijn ingeklapt tot u erop klikt:

| Kaart | Waarvoor |
|------|----------------|
| **Inkooporder** (*Afstemming en validatie van inkooporders*) | Automatisch exporteren na PO-matching, de PO- en leveringsdashboards, het leveringspaneel in de PO-matching |
| **Automatische boekhouding** | Automatische rekeningtoewijzing voor facturen |
| **Vertex Belastingintegratie** | Alleen een melding: Vertex wordt geconfigureerd onder **Instellingen → Integraties met externe partijen** |
| **Orderverwerking** | Klantorders per e-mail of geplakte tekst. Alleen zichtbaar als uw organisatie AI Workforce (DocNet) heeft. Zie [Order Intake](../../../../end-user-and-partner-section/end-user-section/order-intake.md) |

<figure><img src="../../../../.gitbook/assets/modules-order-finance-overview-20261207-nl.png" alt="De pagina Bestellen &amp; Financiering van Instellingen → Module met de kaart Inkooporder geopend en de kaarten Automatische boekhouding, Vertex Belastingintegratie en Orderverwerking ingeklapt eronder."><figcaption><p>De pagina Bestellen &amp; Financiering: de kaart Inkooporder is open, de andere drie kaarten zijn ingeklapt.</p></figcaption></figure>

### Purchase Order

Met deze kaart bepaalt u hoe ver de matching van inkooporders zelfstandig mag gaan en welke inkoopordersdashboards uw gebruikers zien. Alle schakelaars staan uit tot u ze inschakelt.

| Instelling | Standaard | Wat het doet | Wie het moet wijzigen |
|---------|---------|--------------|----------------------|
| **Automatische export indien inkooporder 100% overeenkomt** | Uit | Laat DocBits een factuur zelf exporteren direct na **Auto Match** op het Purchase Order-matchingscherm. Wanneer een gebruiker het matchingscherm opent (via de knop **PO** in het validatiescherm of via het dashboard), matcht DocBits de factuur met de inkooporder en exporteert die, als de match volledig is en niets openstaat, zonder nog een klik. Het wijzigt niet hoe documenten worden geëxporteerd tijdens het importeren of in DocFlow-workflows. Facturen worden dan geëxporteerd zonder dat iemand de match bekijkt; schakel dit dus alleen in als uw matchingregels betrouwbaar zijn. Zie [Auto Export if PO matched 100%](auto-export-if-po-matched-100.md). | Een financieel beheerder die de PO-matchingregels vertrouwt |
| **PO-dashboard** | Uit | Voegt het dashboard **Purchase Order** toe aan het linkermenu. Het wijzigt geen gegevens. | Beheerders |
| **PO-datumlimiet** | Leeg | Verschijnt naast de schakelaar **PO-dashboard** zolang die aan staat. Leveranciers die hun inkooporders in het leveranciersportaal openen, zien alleen inkooporders die na deze datum zijn aangemaakt. Klik op de kalender, kies de datum en klik op **Opslaan**; klik op **Dichtbij** om te sluiten zonder op te slaan. Leeg betekent dat alle inkooporders worden getoond. Uw eigen dashboard wordt er niet door gefilterd. | Beheerders die met het leveranciersportaal werken |
| **PO-verzendingsorder** | Uit | Toont het paneel **PO Shipment Order** (verzonden, gefactureerde en openstaande hoeveelheid per artikel) op het Purchase Order-matchingscherm. Het heeft leveringsgegevens uit uw ERP nodig en heeft geen invloed op de export. Zie [PO Shipment Order](po-shipment-order-setting.md). | Beheerders van wie het ERP goederenontvangstgegevens levert |
| **Verzendorder Dashboard** | Uit | Voegt het dashboard **Shipment Order** toe aan het linkermenu. Het werkt onafhankelijk van **PO-verzendingsorder**. | Beheerders |

Naast **Automatische export indien inkooporder 100% overeenkomt** heeft elk documenttype een eigen recht **Auto Match and Export permission** (documenttype **More settings → Purchase Order**). Controleer beide als de automatische export zich niet gedraagt zoals verwacht.

<figure><img src="../../../../.gitbook/assets/modules-po-date-limit-20261207-nl.png" alt="De kaart Inkooporder met de geopende kalenderpopup van het veld PO-datumlimiet; de popup heeft de knoppen Opslaan en Dichtbij."><figcaption><p>Een klik op de kalender van <strong>PO-datumlimiet</strong> opent een datumkiezer; <strong>Opslaan</strong> bewaart de datum, <strong>Dichtbij</strong> sluit zonder op te slaan.</p></figcaption></figure>

### Auto accounting

Auto accounting stelt rekening- en dimensietoewijzingen voor facturen voor. Schakel het alleen in als de stamgegevens voor uw ERP beschikbaar zijn. Het info-pictogram naast de schakelaar herinnert eraan dat het alleen voor **facturen** werkt.

| Instelling | Standaard | Wat het doet |
|---------|---------|--------------|
| **Automatische boekhouding** | Uit | Maakt de actie **Auto Accounting** beschikbaar voor facturen. |
| **Type** | LN | Uw boekhoudmodel, **LN** of **M3**. Het bepaalt welke velden hieronder verschijnen. Als het type nooit is opgeslagen, wordt **LN** getoond; controleer het type dus voordat u Auto accounting inschakelt, want een verkeerd type verstoort de rekeningtoewijzing. |
| **Rekeningen** | Leeg | De stamgegevenslijst met uw rekeningen, bijvoorbeeld *chartofaccounts*. Verschijnt als Auto accounting aan staat. |
| **Keuzelijst Dimensiebereik** | Leeg | De stamgegevenslijst met de dimensiebereiken. Wordt voor beide typen getoond; kan met de x worden gewist. |
| **Dimension List Name** (alleen LN) | Leeg | De stamgegevenslijst met de dimensies. |
| **Algemene dropdown** (alleen M3) | Leeg | De stamgegevenslijst met de algemene dimensies. Kan worden gewist. |
| **Naam van de PO-accountlijst** (alleen M3) | Leeg | De stamgegevenslijst met de rekeningen voor boekingen op basis van inkooporders. |
| **Maak de boekhoudkundige regels duidelijk wanneer belastinggegevens worden bewerkt.** | Uit | Aan: heeft een factuur al boekingsregels en wijzigt een gebruiker nettobedrag, belastingcode of belastingland van een belastingregel, dan vraagt DocBits om bevestiging en verwijdert daarna de boekingsregels, zodat er geen verouderde regels worden geëxporteerd. **Annuleren** behoudt de oorspronkelijke waarde. Uit: dergelijke wijzigingen laten de regels ongemoeid. Het wijzigen van het factuursubtype wist de regels altijd. Gebruikers verliezen handmatig boekingswerk als ze bevestigen. |

De lijsten waaruit u kunt kiezen komen uit de stamgegevens die u importeert onder **Instellingen → Stamgegevens opzoeken**. Zie de handleidingen voor [LN](../../../../infor-integration-and-configuration/importing-customer-master-data/ln/auto-accounting.md) en [M3](../../../../infor-integration-and-configuration/importing-customer-master-data/m3/auto-accounting.md), en de [testhandleiding](../../../setup/testing/auto-accounting/README.md).

<figure><img src="../../../../.gitbook/assets/modules-auto-accounting-m3-20261207-nl.png" alt="De geopende kaart Automatische boekhouding met de schakelaar Automatische boekhouding aan, Type M3, de lijsten Rekeningen, Keuzelijst Dimensiebereik, Algemene dropdown en Naam van de PO-accountlijst en de schakelaar Maak de boekhoudkundige regels duidelijk wanneer belastinggegevens worden bewerkt."><figcaption><p>De kaart Automatische boekhouding met type <strong>M3</strong>: de stamgegevenslijsten en de schakelaar om boekhoudregels te wissen.</p></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/modules-auto-accounting-tooltip-20261207-nl.png" alt="De infotip van de schakelaar Maak de boekhoudkundige regels duidelijk wanneer belastinggegevens worden bewerkt, met uitleg wat er gebeurt als hij aan of uit staat."><figcaption><p>Het info-pictogram naast <strong>Maak de boekhoudkundige regels duidelijk wanneer belastinggegevens worden bewerkt.</strong> legt beide standen uit.</p></figcaption></figure>

### Vertex Tax Integration

De kaart **Vertex Belastingintegratie** op deze pagina bevat geen velden meer. Ze toont de melding *Vertex Tax is nu geconfigureerd onder Integraties met derden.* en de knop **Open Vertex-belasting**, die u naar **Instellingen → Integraties met externe partijen → Vertex-belasting** brengt (zijbalkgroep **Systeem & Beheer**). Verbindingsgegevens, tolerantie en trigger worden beschreven in [Vertex Tax Verification](../../global-settings/document-types/more-settings/vertex-tax-verification.md).

<figure><img src="../../../../.gitbook/assets/modules-vertex-notice-20261207-nl.png" alt="De geopende kaart Vertex Belastingintegratie met de melding dat Vertex Tax nu onder Integraties met derden wordt geconfigureerd en de knop Open Vertex-belasting."><figcaption><p>De kaart Vertex Belastingintegratie verwijst alleen door naar Integraties met externe partijen.</p></figcaption></figure>

### Order Intake

De kaart **Orderverwerking** stuurt de agent die klantorders omzet in gecontroleerde verkooporders: activering, over welke afwijkingen de agent de klant mag benaderen, wat hij zelfstandig mag verzenden of exporteren, vereiste ordergegevens, matchingdrempels, de prijscontrole en de ERP-export. Elk onderdeel wordt uitgelegd in [Order Intake](../../../../end-user-and-partner-section/end-user-section/order-intake.md#activeren).

<figure><img src="../../../../.gitbook/assets/modules-order-intake-card-20261207-nl.png" alt="De geopende kaart Orderverwerking met de schakelaar Activeer het dashboard voor orderverwerking, de schakelaars onder Automatisering, Bestelvereisten, Koppelingsdrempels met Opslaan en Annuleren en het onderdeel ERP-export."><figcaption><p>De kaart Orderverwerking van de activeringsschakelaar tot en met de ERP-export. De naam van de ERP-export in deze schermafbeelding is een neutrale aanduiding.</p></figcaption></figure>

## Dashboards

De pagina **Dashboards en analyses** heeft vier kaarten in deze volgorde: **Dashboards**, **AI-dashboard**, **Analyse** en **Databasetoegang**. Alleen **Dashboards** is open zodra u de pagina opent; klik op een kaartkop om de andere te openen (de kaarten sluiten weer de volgende keer dat u de pagina opent). Gebruik **Zoekinstellingen** om een instelling te vinden; kaarten zonder treffer worden gedimd. Elke schakelaar op deze pagina wordt opgeslagen zodra u erop klikt; er is geen **Opslaan**-knop. De onderstaande paragrafen volgen de kaarten. Een instelling wordt door een beheerder gewijzigd en geldt voor de hele organisatie.

De kaart **Dashboards** schakelt de dashboards en zoekfuncties in die gebruikers in de toepassing zien.

<figure><img src="../../../../.gitbook/assets/modules-dashboards-card-20261207-nl.png" alt="De geopende kaart Dashboards met de schakelaars Dashboard voor geavanceerde verzending, Factuur Dashboard met het veld Factuurdatumlimiet, Informatieblad PDF, Factuurdocument, Volledige tekst zoeken, Analyse-dashboard, Wijzigingslogboek en Contactloze intelligentie, en daaronder de vier velden van het Contactloos rapport."><figcaption><p>De kaart Dashboards. <strong>Analyse-dashboard</strong> en <strong>Wijzigingslogboek</strong> zijn grijs met een oranje info-pictogram zolang het AI Document Warehouse uit staat.</p></figcaption></figure>

| Instelling | Standaard | Wat het doet | Goed om te weten |
|---------|---------|--------------|--------------|
| **Dashboard voor geavanceerde verzending** | Uit | Toont het Advance Shipment-dashboard (ASN) en het bijbehorende menu-item. | Schakel het in als u vooraankondigingen van zendingen ontvangt en wilt monitoren. Dezelfde instelling staat ook in de instellingen voor Shipping & Supplier; een wijziging op de ene plek geldt dus op beide. |
| **Factuur Dashboard** | Uit | Geeft uw leveranciers en gebruikers het factuurdashboard. Zolang het aan staat, verschijnen drie extra onderdelen: **Factuurdatumlimiet**, **Informatieblad PDF** en **Factuurdocument**. | Uitschakelen verbergt het dashboard en de drie onderdelen. Schakel het alleen in als factuurgegevens zichtbaar moeten zijn voor de mensen die het dashboard gebruiken. |
| **Factuurdatumlimiet** | Leeg (getoond als "-") | Beperkt het dashboard tot facturen die na de gekozen datum zijn aangemaakt. | Klik op het kalenderpictogram, kies een datum en klik in de popup op **Opslaan**. **Dichtbij** laat de opgeslagen waarde ongewijzigd. De datum wordt getoond in uw eigen datumnotatie. Het (i)-pictogram naast het veld zegt: "If date is set, suppliers will be shown invoices created after this date." Een te late datum verbergt facturen voor uw leveranciers. |
| **Informatieblad PDF** | Uit | Toont elke factuur als gegenereerde fact-sheet-PDF als factuurvoorbeeld. | Slechts één van **Informatieblad PDF** en **Factuurdocument** kan aan staan. Als u de ene inschakelt, gaat de andere uit en wordt het opgeslagen factuurvoorbeeld gereset. |
| **Factuurdocument** | Uit | Toont het originele factuurdocument als factuurvoorbeeld. | Zie **Informatieblad PDF**. Kies dit als leveranciers het document moeten zien zoals het is binnengekomen. |
| **Volledige tekst zoeken** | Uit | Schakelt zoeken in de inhoud van uw documenten in. | Inschakelen opent een abonnementsdialoog; de zoekindex wordt aangemaakt nadat u bevestigt. Uitschakelen wordt direct opgeslagen, **verwijdert de zoekindex** en schakelt ook de vectorzoekopties van de Fulltext Search-instellingen uit. Opnieuw inschakelen zet de vectoropties niet weer aan en de index moet opnieuw worden opgebouwd. Plan het uitschakelen samen met uw beheerders. Zie [Fulltext Search](fulltext-search.md). |
| **Analyse-dashboard** | Uit | Schakelt het analysegebied en het Touchless Intelligence-rapport in. | Vereist het **AI Document Warehouse** van de kaart **AI-dashboard**. Zolang dat uit staat, is de schakelaar grijs en zegt het oranje informatiepictogram "Requires AI Document Warehouse subscription". Gebruikers kunnen de analyses alleen openen als ze beheerder zijn of hun rol het recht Analytics Dashboard heeft gekregen. |
| **Wijzigingslogboek** | Uit | Schakelt het Change Log in, de geschiedenis van wijzigingen aan uw objecten. | Vereist eveneens het **AI Document Warehouse** en is op dezelfde manier grijs. Wordt het warehouse later uitgeschakeld, dan behouden **Analyse-dashboard** en **Wijzigingslogboek** hun laatste waarde maar kunnen ze niet worden gewijzigd tot het warehouse weer aan staat. |
| **Contactloze intelligentie** | Uit | Toont de Touchless Intelligence-pagina's in de toepassing. | Werkt samen met **Analyse-dashboard**: het rapport opent alleen als **Analyse-dashboard** aan staat en de gebruiker toegang heeft. Anders dan de twee schakelaars hierboven is deze schakelaar niet grijs terwijl het warehouse uit staat. |

### Instellingen van het Touchless-rapport

Het Touchless-rapport toont hoeveel documenten zonder verwerkingsingreep zijn doorgekomen en wat een ingreep kost. Het heeft twee groepen waarden nodig: het doel waartegen wordt gemeten en de kostenweergave. Beide zijn organisatie-instellingen.

De vier velden onder de schakelaar **Contactloze intelligentie** worden getoond zolang **Analyse-dashboard** aan staat. Onder de schakelaars herinnert een hint eraan dat een leeg veld de standaardwaarde gebruikt (70 %, 6 min, 40 per uur, EUR). DocBits slaat een veld op zodra u het verlaat en slaat geen waarde op die het niet kan gebruiken: een rode melding onder het veld betekent dat de waarde niet is opgeslagen. Een decimale komma of punt wordt geaccepteerd.

<figure><img src="../../../../.gitbook/assets/module-touchless-report-settings-en-20261109.png" alt="De schakelaar Touchless Intelligence van de kaart Dashboards met de hint “Leave a field empty to use the default (70 %, 6 min, 40 per hour, EUR)” en de velden Touchless target (pure rate) met een procentteken, Minutes per AP intervention met het achtervoegsel min, Cost per AP hour en Currency (ISO code)."><figcaption><p><em>Afbeelding · Engels</em> — De velden van het Touchless-rapport staan onder de schakelaar Touchless Intelligence.</p></figcaption></figure>

| Instelling | Standaard | Toegestane waarden | Wat het regelt |
|---------|-----------|----------------|------------------|
| **Contactloos doel (zuivere snelheid)** | 70 % | Meer dan 0 en maximaal 100 | Het aandeel documenten dat zonder verwerkingsingreep moet doorkomen. Het rapport gebruikt het als streefmarkering in de grafiek van het percentage. Stel het in op het doel dat uw organisatie voor automatisering heeft afgesproken. |
| **Minuten per AP-interventie** | 6 min | Meer dan 0 en maximaal 480 | De tijd die een AP-medewerker nodig heeft om één document te corrigeren en vrij te geven. Gebruikt voor de kostenweergave; gebruik uw eigen gemeten gemiddelde. |
| **Kosten per AP-uur** | 40 | 0 tot 10.000 | De kosten van één uur AP-werk, in de hieronder genoemde valuta. De waarde 0 is toegestaan. |
| **Valuta (ISO-code)** | EUR | Een ISO 4217-code van drie letters, zoals `EUR`, `CHF` of `USD` | De valuta van de kostenweergave. DocBits slaat de code in hoofdletters op en weigert een waarde die geen valutacode is. |

Het wijzigen van deze waarden verandert de streefmarkering en de kostencijfers van het rapport, niet de verwerking van documenten. De API controleert de opgeslagen waarden opnieuw en gebruikt de standaardwaarde voor een waarde waarmee ze niet kan werken. Het rapport en de berekening ervan worden beschreven in de [handleiding Touchless Intelligence](../../../analytics-dashboard/touchless-intelligence/README.md).

## AI Dashboard

De kaart **AI-dashboard** bevat het analytics-warehouse. Ze is gesloten zodra u de pagina opent.

| Instelling | Standaard | Wat het doet | Goed om te weten |
|---------|---------|--------------|--------------|
| **AI Document Warehouse** | Uit | Kopieert uw documentgegevens naar een Clickhouse-warehouse voor analyses. | Vereist een Clickhouse-abonnement: een dialoog vraagt om bevestiging voordat de schakelaar aangaat; tot u bevestigt, blijft hij uit. Het ontgrendelt **Analyse-dashboard** en **Wijzigingslogboek** op de kaart Dashboards en de twee instellingen hieronder. Uitschakelen schakelt ook de reporting engine uit en wist de bijbehorende toegangsgegevens. |
| **Reporting Engine** (alleen zichtbaar zolang het warehouse aan staat; oudere schermafbeeldingen noemen het **Clickhouse Direct Access**) | Uit | Maakt leestoegangsgegevens aan, zodat BI-tools het warehouse rechtstreeks kunnen lezen. | Toont **Username**, **Password**, **Database**, **Host**, **Port** en de lijst **Available tables for report**; klik op het kopieerpictogram naast een waarde om die te kopiëren. Het wachtwoord wordt in leesbare tekst getoond: deel geen schermafbeeldingen van deze kaart en geef de gegevens alleen aan mensen die de analysegegevens van uw organisatie mogen lezen. Uitschakelen wist de toegangsgegevens. |
| **Supplier Statistics** (alleen zichtbaar zolang het warehouse aan staat) | Uit | Schakelt leveranciersstatistieken in. | DocBits schakelt ook de groepering van inkooporders in die de statistieken gebruiken. Zie de gebruikershandleiding [Supplier Statistics](../../../../end-user-and-partner-section/end-user-section/supplier-statistics.md). |

## Database Access

De kaart **Databasetoegang** is gesloten zodra u de pagina opent.

<figure><img src="../../../../.gitbook/assets/modules-database-access-20261207-nl.png" alt="De geopende kaart Databasetoegang met de schakelaar DB-toegang aan en de alleen-lezen gegevens Gebruikersnaam, Wachtwoord, Database, Gastheer en Port met kopieerpictogrammen, gevolgd door de lijst Beschikbare tabellen voor rapport. De getoonde waarden zijn plaatsvervangers."><figcaption><p>De kaart Databasetoegang met <strong>DB-toegang</strong> aan. De toegangsgegevens in deze schermafbeelding zijn plaatsvervangers.</p></figcaption></figure>

| Instelling | Standaard | Wat het doet | Goed om te weten |
|---------|---------|--------------|--------------|
| **DB-toegang** | Uit | Geeft uw organisatie een database-gebruiker met alleen leesrechten voor SQL- en BI-tools. | Inschakelen opent een abonnementsdialoog. Nadat u bevestigt, verschijnen **Gebruikersnaam**, **Wachtwoord**, **Database**, **Gastheer**, **Port** en de lijst **Beschikbare tabellen voor rapport**, elk met een kopieerpictogram. Uitschakelen verwijdert de toegangsgegevens. Zie [Directe databasetoegang](how-to-create-database-access-for-a-specific-organization-user/README.md). |

**Reporting Engine** (kaart AI Dashboard) en **DB-toegang** zijn twee verschillende toegangen: de eerste leest het analytics-warehouse, de tweede de database van de toepassing. Behandel de toegangsgegevens van beide als gevoelig.

## Shipping & Supplier

De kaart **Verzending & Leverancier** staat op de pagina **Documentintegratie**. Ze is standaard gesloten; open haar om de schakelaar te zien.

| Instelling | Beschrijving |
|---------|-------------|
| **Leveranciersportaal** | Schakelt het leveranciersportaal in voor samenwerking met leveranciers. **Effect:** de schakelaar maakt het portaal alleen beschikbaar voor uw organisatie; er wordt geen leverancier uitgenodigd of geregistreerd. **Afhankelijkheden:** inschakelen opent een abonnementsdialoog en de instelling wordt pas opgeslagen nadat u bevestigt; uitschakelen wordt direct opgeslagen. **Standaard:** uit. Zie de [handleiding Supplier Portal](../../../setup/supplier-portal/README.md) voor de inrichting van het portaal en de uitnodigingen. |

## Document Type

De kaart **Documenttype** staat op de pagina **Documentintegratie** en is standaard open. De instellingen staan in de volgorde van de tabel. Tenzij een rij anders zegt, staat een schakelaar **uit** tot een beheerder hem inschakelt, en wordt hij direct opgeslagen.

<figure><img src="../../../../.gitbook/assets/modules-document-type-top-20261207-nl.png" alt="Het bovenste deel van de kaart Documenttype op de pagina Documentintegratie met de schakelaars Workflow Builder, Annotatiemodus, Rapport weergeven, Inkomende e-mails, Modellen en labels, Documentscript, Document scannen, Barcode-/QR-code-extractie met het veld Selecteer, en Aangepaste stamgegevens."><figcaption><p>De eerste rijen van de kaart Documenttype, van <strong>Workflow Builder</strong> tot <strong>Aangepaste stamgegevens</strong>.</p></figcaption></figure>

| Instelling | Wat het doet en wanneer u het wijzigt | Afhankelijkheden, effect en risico |
|---------|------------------------------------|-------------------------------|
| **Workflow Builder** | De hoofdschakelaar voor DocFlow, de workflow-engine voor routering, goedkeuringsstappen, voorwaarden en vervolgacties. Schakel hem in als documenten gedefinieerde stappen moeten doorlopen. Een dialoog vraagt om het abonnement (DocFlow Standard, optioneel DocFlow Advanced). | Inschakelen start een abonnement; de instelling wordt pas geactiveerd nadat u bevestigt. **Uitschakelen zegt het abonnement op en stopt alle workflows van de organisatie.** Stem dit eerst af met de eigenaren van de workflows en met het contract. Zie [Workflow Builder](workflow-builder.md). |
| **Annotatiemodus** | Gebruikers kunnen notities op een document plaatsen tijdens validatie en goedkeuring. Annotaties worden meegestuurd wanneer het document naar Infor IDM wordt geëxporteerd. Schakel het in als beoordelaars rechtstreeks op het document commentaar moeten geven. | Geen afhankelijkheid. Laag risico. Zie [Annotation Mode](annotation-mode.md). |
| **Rapport weergeven** | Voegt **Report** toe aan het hoofdmenu, zodat gebruikers de rapportagepagina kunnen openen. Schakel uit om het menu-item te verwijderen. | Geen afhankelijkheid. Laag risico. Zie [Show Report](show-report.md). |
| **Inkomende e-mails** | Toont de sectie **Inbound Emails** onder **Instellingen → Documentverwerking → Importeren** met het importadres, de lijst met toegestane afzenders en het antwoord bij mislukking. Schakel het in voordat u documenten naar het importadres doorstuurt. | De schakelaar zelf toont alleen de sectie; het importadres en de toegestane afzenders worden daar geconfigureerd. Gemiddeld risico: het opent een postbus waarlangs documenten uw organisatie binnenkomen; houd de lijst met toegestane afzenders dus actueel. Zie [Inbound Emails](inbound-emails.md). |
| **Modellen en labels** | Toont het tabblad **AI Models** op **Settings → Document Processing → Classify & Extract**, waar eigen modellen worden beheerd. Schakel het alleen in als uw organisatie eigen modellen traint of onderhoudt. | Geen afhankelijkheid. Uitschakelen verbergt het tabblad. Zie [Models & Labels](models-and-labels.md). |
| **Documentscript** | Staat aangepaste documentscripts toe. Als het aan staat, biedt de lijst met documenttypen per documenttype een link **Scripts**, en tonen de validatie- en goedkeuringsschermen een scriptlogknop met het aantal scriptfouten. Schakel het alleen in als uw organisatie documentscripts gebruikt. | Alleen voor beheerders die het effect van een script kennen. Uitschakelen verwijdert deze toegangspunten. |
| **Document scannen** | Voegt de knop **Scan Document** toe aan het dashboard, zodat gebruikers documenten met een lokale scanner kunnen aanmaken. | Inschakelen opent een abonnementsdialoog; de instelling wordt opgeslagen nadat u bevestigt. De scannersoftware moet op de pc van de gebruiker zijn geïnstalleerd. Zie [Doc Scan](doc-scan.md). |
| **Barcode-/QR-code-extractie** | Leest barcodes en QR-codes tijdens de verwerking van een document. Nadat u het inschakelt, verschijnt het veld **Selecteer**; kies de codetypen die DocBits moet lezen (QR-CODE, EAN-2, EAN-5, EAN-8, EAN-13, UPC-A, UPC-E, ISBN-10, ISBN-13, COMPOSITE, I25, DATABAR, DATABAR-EXP, CODABAR, CODE-39, CODE-93, CODE-128, PDF-417 en SQ-CODE). | Kies alleen de codetypen die uw documenten echt bevatten. De uitgelezen waarden vormen de basis voor [Barcode Assignment](barcode-assignment.md). Zie [Bar-Code/QR Code Extraction](bar-code-qr-code-extraction/README.md). |
| **Aangepaste stamgegevens** | Laat u uw eigen API als bron voor stamgegevens koppelen: het ontgrendelt de dialoog voor aangepaste stamgegevens onder Lookup Master Data (**ERP API Data**). Schakel het in als uw stamgegevens niet via een van de standaardverbindingen worden geleverd. | Vereist een API-endpoint van uw eigen systeem. Zie [Custom Master Data](../../../../infor-integration-and-configuration/importing-customer-master-data/custom-master-data.md). |
| **Taken en meldingen** | Schakelt taakbeheer in: gebruikers wijzen documenten aan elkaar toe en ontvangen notificaties. Zolang de schakelaar aan staat, verschijnen er vier rijen bij: **Aantal taken op het dashboard**, **Schakel het filter "Alles" in voor niet-beheerders**, **Taken verwijderen door niet-beheerders** en **Taken voltooien door niet-beheerders**. | Uitschakelen schakelt ook **Aantal taken op het dashboard** uit. De opties voor verwijderen en afronden bepalen wat gebruikers zonder beheerdersrechten met taken mogen doen; beheerders worden nooit beperkt. **Taken voltooien door niet-beheerders** beïnvloedt ook de goedkeuringsstroom: bij een beperking worden openstaande taken automatisch afgewezen als een document in goedkeuring terug naar validatie wordt gestuurd. Alle opties en hun standaardwaarden worden uitgelegd in [Tasks & Notifications](tasks-and-notifications.md). |
| **DocBits-operator** | Schakelt de DocBits Operator in, de browserautomatisering die taken uitvoert op basis van instructies. Daarna verschijnt hij in de hoofdnavigatie. | Inschakelen opent een abonnementsdialoog; de instelling wordt opgeslagen nadat u bevestigt. Zie [DocBits Operator](../../../../advanced-functions-and-tools/docbits-operator/README.md). |
| **AI Workforce** | Schakelt de AI Workforce-app in (de eerdere naam was DocNet): een AI-team dat de gevallen afhandelt die uw regels missen. | Inschakelen opent een abonnementsdialoog; de instelling wordt opgeslagen nadat u bevestigt. Zolang het uit staat, kunnen de AI Workforce-pagina's niet worden geopend. Zie [AI Workforce](../../../../advanced-functions-and-tools/ai_workforce/README.md). |
| **Company Brain** | Schakelt Company Brain in: chat met uw eigen documenten, met kennisbanken, agents en automatiseringen. Nadat u het inschakelt, verschijnt Company Brain in het linkermenu en verschijnt het blok **Functions** onder de schakelaar. | Wordt direct opgeslagen, zonder dialoog. Alleen beheerders zien het blok **Functions**. Company Brain verwerkt uw documenten met AI; betrek daarom uw verantwoordelijke voor gegevensbescherming voordat u het inschakelt. Zie [Company Brain](../../../../advanced-functions-and-tools/knowledge-assistant/README.md) en de functies hieronder. |
| **IDM ACL-updater** | Wijst de ACL-status toe aan documenten die naar Infor IDM worden geëxporteerd. Nadat u het inschakelt, kunt u een **ION-Mapping-bestand** uploaden en de tabel met de kolommen Infor-Doctype, Old-ACL, New-ACL en Acties onderhouden. **Toevoegen** opent de dialoog **Add IDM ACL Mapping** (IDM Document Type, Current IDM ACL status, New IDM ACL status). | Alleen voor de Infor IDM-export. Hoog risico: een verkeerde koppeling geeft geëxporteerde documenten de verkeerde toegangsrechten; laat de Infor-beheerder haar dus controleren. Zie [IDM ACL Updater](idm-acl-updater.md). |
| **Barcodetoewijzing** | Voegt een barcodeknop toe aan de validatiewerkbalk, zodat validators een barcodewaarde aan een veld kunnen toewijzen. | Werkt het best samen met **Barcode-/QR-code-extractie**. Laag risico. Zie [Barcode Assignment](barcode-assignment.md). |
| **Stel een negatief teken in voor creditnota's** | Bij facturen met factuurtype **credit note** worden bedragen negatief gemaakt; wordt het type teruggezet naar **invoice**, dan zijn ze weer positief. Schakel het alleen uit als uw volgende systeem het teken zelf afhandelt. | Hangt af van een juist factuurtype. Gemiddeld risico: het wijzigt de bedragen die worden geboekt. Als de instelling nooit is opgeslagen, behandelt de verwerking haar als aan, ook al kan de schakelaar als uit worden getoond. Zie [Set Negative Sign For Credit Notes](set-negative-sign-for-credit-notes.md). |
| **Hybride PDF XML-extractie overslaan** | Verwerkt ZUGFeRD/Factur-X-PDF's via OCR en negeert de ingebedde XML-factuur. De originele PDF met zijn XML blijft opgeslagen. Bedoeld voor organisaties zonder verplichte e-facturering, zoals Amerikaanse organisaties. | Laat het **uit** in de EU en in Duitsland, waar de gestructureerde e-factuur de juridisch relevante factuur is. Zie [Skip Hybrid PDF XML Extraction](skip-hybrid-pdf-xml-extraction.md). |

<figure><img src="../../../../.gitbook/assets/modules-document-type-tasks-ai-20261207-nl.png" alt="De kaart Documenttype met Taken en meldingen aan en de vier onderliggende rijen Aantal taken op het dashboard, Schakel het filter "Alles" in voor niet-beheerders, Taken verwijderen door niet-beheerders en Taken voltooien door niet-beheerders, gevolgd door DocBits-operator, AI Workforce en Company Brain."><figcaption><p><strong>Taken en meldingen</strong> met de vier onderliggende rijen, daarna <strong>DocBits-operator</strong>, <strong>AI Workforce</strong> en <strong>Company Brain</strong>.</p></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/modules-document-type-idm-barcode-20261207-nl.png" alt="Het onderste deel van de kaart Documenttype met IDM ACL-updater (veld ION-Mapping-bestand en de tabel Infor-Doctype, Old-ACL, New-ACL, Acties), Barcodetoewijzing, Stel een negatief teken in voor creditnota's en Hybride PDF XML-extractie overslaan."><figcaption><p><strong>IDM ACL-updater</strong>, <strong>Barcodetoewijzing</strong>, <strong>Stel een negatief teken in voor creditnota's</strong> en <strong>Hybride PDF XML-extractie overslaan</strong>.</p></figcaption></figure>

### Company Brain-functies

Onder **Company Brain** laat het blok **Functions** (zichtbaar voor beheerders zolang Company Brain aan staat) u kiezen welke functies van Company Brain uw organisatie gebruikt. Een wijziging geldt nadat u Company Brain opnieuw opent; een melding onder de lijst herinnert u eraan. Een rij met **Not available in this version.** kan niet worden ingeschakeld. Een rij met **Switch on "..." first.** vereist eerst een andere functie (**Skills** vereist **Code sandbox**). Kan de lijst niet worden geladen, dan toont het blok een fout met de knop **Try again**.

| Functie | Wat ze doet |
|----------|--------------|
| **Web search** | Antwoorden kunnen een webzoekopdracht gebruiken als de vraag actuele informatie vereist. |
| **Import from web addresses** | Voeg webpagina's via hun adres toe aan een kennisbank. |
| **Data sources** | Koppel externe bronnen en houd kennisbanken gesynchroniseerd. |
| **Code sandbox** | Agents kunnen code uitvoeren in een geïsoleerde omgeving. |
| **Skills** | Agents kunnen herbruikbare skills gebruiken. Vereist de code sandbox. |
| **Local browser** | Agents kunnen pagina's in een browser openen en lezen. |
| **Memory** | De assistent onthoudt feiten uit eerdere chats. Controleer uw regels voor gegevensbescherming voordat u het inschakelt. |
| **Speech input** | Stel vragen met uw stem. |
| **Own models** | Gebruik taalmodellen die uw organisatie zelf koppelt. Controleer waar de gegevens naartoe gaan voordat u het inschakelt. |
| **Channels** | Gebruik de assistent vanuit gekoppelde chatkanalen. |
| **MCP services** | Koppel externe toolservices voor agents. Controleer uw beveiligingsregels voordat u het inschakelt. |
| **Images and multimodal** | Begrijp afbeeldingen in documenten en chats. |

## BOD Connection Stream

De kaart **BOD-verbindingsstroom** staat op de pagina **Documentintegratie** en is standaard gesloten. Het info-pictogram naast de schakelaar zegt **Cloud only feature**: de stream is het doel van de gegevensstroom voor Infor-cloudklanten.

| Instelling | Beschrijving |
|---------|-------------|
| **BOD-verbindingsstroom** | Schakelt de BOD-integratie (Business Object Document) in. **Effect:** inschakelen opent een bevestigingsdialoog; nadat u bevestigt, wordt de verbinding als abonnement aangemaakt en genereert DocBits de **Streamnaam**. Uitschakelen zegt het streamabonnement op. **Standaard:** uit. |
| **Streamnaam** | Verschijnt zolang de schakelaar aan staat. Het veld is alleen-lezen; kopieer de naam met het kopieerpictogram en voer hem in Infor OS in onder **ION → Data Flows**. Zie [Stream for Cloud Customers](../../../../infor-integration-and-configuration/exporting-to-infor/stream-for-cloud-customers.md). |

<figure><img src="../../../../.gitbook/assets/modules-shipping-bod-20261207-nl.png" alt="De pagina Documentintegratie met de kaart Verzending &amp; Leverancier met de schakelaar Leveranciersportaal en de kaart BOD-verbindingsstroom met de schakelaar en het alleen-lezen veld Streamnaam met een kopieerpictogram. De streamnaam is een plaatsvervanger."><figcaption><p>De kaarten <strong>Verzending &amp; Leverancier</strong> en <strong>BOD-verbindingsstroom</strong> (de streamnaam is een plaatsvervanger).</p></figcaption></figure>

## Analytics

De kaart **Analyse** heeft één schakelaar, **Use PostgreSQL for Quality Analytics**. Daarmee kiest u waar de kwaliteitsanalyses hun gegevens lezen. De wijziging wordt direct opgeslagen en er verschijnt geen bevestigingsmelding. De teksten op deze kaart worden in elke interfacetaal in het Engels getoond.

<figure><img src="../../../../.gitbook/assets/modules-analytics-card-20261207-nl.png" alt="De geopende kaart Analyse met de schakelaar Use PostgreSQL for Quality Analytics en de tabel Feature Comparison van Prometheus en PostgreSQL."><figcaption><p>De kaart Analyse met de schakelaar en de functievergelijking (deze teksten worden in elke interfacetaal in het Engels getoond).</p></figcaption></figure>

| | Prometheus (schakelaar uit) | PostgreSQL (schakelaar aan) |
|---|---|---|
| Bewaring van gegevens | Wordt bij elke deployment gereset | 90 dagen bewaard |
| Trendanalyse | Nee | Ja |
| Lijst met slechtst presterende velden | Nee | Ja |
| Indicator voor actualiteit van gegevens | Nee | Ja |
| Realtime updates | Direct | Elke 15 minuten ververst |

De standaardwaarde is uit. Schakel hem in als u trends en de lijst met slechtst presterende velden wilt. Laat hem uit als u alleen de live-weergave nodig hebt.

## Videotutorial: Instellingenoverzicht en modules

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/settings-hub-modules-admin/v1/nl.mp4" %}
Instellingenoverzicht en modules in DocBits
{% endembed %}

De video toont de vijf groepen van het Instellingenoverzicht, de zoekfunctie en snelkoppelingen en wat de drie modulepagina's regelen.
