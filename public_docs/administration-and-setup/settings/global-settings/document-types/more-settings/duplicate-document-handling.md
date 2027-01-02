# Duplicaatdetectie

## Detecteer duplicaten en neem een weloverwogen beslissing

<figure><picture><source srcset="../../../../../.gitbook/assets/intro-process-02-dubletten-nl-dark-20261029.png" media="(prefers-color-scheme: dark)"><img src="../../../../../.gitbook/assets/intro-process-02-dubletten-nl-light-20261029.png" alt="Detecteer duplicaten en neem een weloverwogen beslissing"></picture><figcaption><p>Detecteer duplicaten en neem een weloverwogen beslissing</p></figcaption></figure>

Duplicaatdetectie behoedt u ervoor hetzelfde document twee keer te betalen of te boeken, bijvoorbeeld wanneer een leverancier een factuur per e-mail en daarna nog eens per post stuurt. DocBits vergelijkt de velden die u kiest met andere documenten van hetzelfde documenttype binnen een tijdvenster en markeert overeenkomsten. Een gemarkeerd document wordt niet automatisch gearchiveerd of geblokkeerd: een gebruiker vergelijkt de documenten en beslist. Het blokkeren van de export van duplicaten is een aparte schakelaar.

## De instellingen openen

1. Open **Instellingen → Documentverwerking → Documenttypen**.
2. Selecteer op de kaart van het documenttype dat u wilt configureren het **tandwielpictogram** om **Meer Instellingen** te openen.
3. Klap **Duplicaatdetectie** uit.

<figure><img src="../../../../../.gitbook/assets/dbdc664-duplicate-settings-off-nl-20261011.png" alt="Meer Instellingen voor Factuur met geopend onderdeel Duplicaatdetectie en uitgeschakelde detectieopties"><figcaption><p>De Factuur-instellingen tonen vier aparte schakelaars. De selectors voor velden en interval verschijnen wanneer detectie is ingeschakeld.</p></figcaption></figure>

## Kies wat als duplicaat geldt

1. Zet **Detectie van dubbele documenten** aan. De selectors **Duplicaatdetectievelden** en **Duplicaatdetectie-interval** verschijnen.
2. Selecteer de velden die moeten overeenkomen. Voor een factuur kunt u bijvoorbeeld **Factuurnummer** en **Leveranciersnaam** kiezen. Kies velden die in uw eigen proces hetzelfde document identificeren. Te weinig velden (bijvoorbeeld alleen **Leveranciers-ID**) markeren veel echte documenten als duplicaat; te veel velden (bijvoorbeeld inclusief de datum) laten echte duplicaten door wanneer één waarde anders wordt gelezen.
3. Kies een interval: **1 maand**, **3 maanden (aanbevolen)**, **6 maanden** of **1 jaar**. Een langer interval controleert een breder datumbereik en kan langer laden.

DocBits slaat elke wijziging direct op. Bij facturen blijven de keuzemenu’s voor de velden en het interval zichtbaar zolang de detectie van dubbele documenten of van dubbele facturen is ingeschakeld. De menu’s verdwijnen pas als u beide opties uitschakelt.

<figure><img src="../../../../../.gitbook/assets/dbdc664-duplicate-settings-on-nl-20261011.png" alt="Detectie van dubbele documenten ingeschakeld, met selectors voor velden en interval"><figcaption><p>Schakel de detectie in voordat u de vergelijkingvelden en het tijdsinterval kiest.</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/duplicate-comparison-fields-0102-nl.png" alt="Keuzelijst met Factuurnummer geselecteerd en onder meer Leverdatum en Besteldatum als opties" width="350"><figcaption><p>Factuurnummer is al geselecteerd. Voeg alleen een veld toe als de waarde op beide documenten gelijk moet zijn.</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/dbdc664-duplicate-interval-options-nl-20261011.png" alt="Menu Duplicaatdetectie-interval met 1 maand, 3 maanden, 6 maanden en 1 jaar"><figcaption><p>3 maanden staat in het menu gemarkeerd als aanbevolen interval.</p></figcaption></figure>

## Extra schakelaars voor facturen

Voor **Factuur** biedt het onderdeel ook drie aparte schakelaars, elk gemarkeerd als **Aanbevolen**. Ze worden voor andere documenttypen niet getoond. Schakel alleen het gedrag in dat uw factuurproces nodig heeft.

| Schakelaar | Wat er gebeurt | Wanneer te gebruiken |
| --- | --- | --- |
| **Detectie van dubbele facturen** | Voor facturen die nog in behandeling zijn (klaar voor validatie, wachtend op goedkeuring of wachtend op export) worden gerelateerde facturen van dezelfde leverancier opgezocht en beschikbaar gesteld voor vergelijking. | Wanneer gebruikers eerdere facturen van dezelfde leverancier moeten zien terwijl ze een nieuwe factuur controleren. |
| **Dubbele documentexport blokkeren** | Een document dat als duplicaat is gemarkeerd, kan niet worden geëxporteerd. Alleen het latere document wordt geblokkeerd, niet het eerdere. De export mislukt met de melding dat het document als duplicaat is gemarkeerd en dat de organisatie-instellingen het exporteren van duplicaten niet toestaan. | Wanneer een dubbele boeking in het ERP kostbaar zou zijn. Gebruikers moeten het duplicaat dan vóór de export oplossen (bijvoorbeeld door het te archiveren); een ten onrechte gemarkeerd document wordt dus tegengehouden totdat iemand beslist. |
| **Negeer de belastingvrije lijn** (standaard aan) | Belastingvrije factuurregels blijven buiten beschouwing wanneer de belastingregels voor de export worden opgebouwd. | Wanneer uw ERP alleen belastingregels verwacht voor belaste bedragen. Controleer een testexport, want een ontbrekende belastingregel verandert wat er wordt geboekt. |

## Een gemarkeerd document bekijken

Wanneer DocBits een overeenkomst vindt, toont de regel van het document op het **Dashboard** een duplicaatpictogram. Selecteer het pictogram om de overeenkomende records in het zijpaneel te vergelijken. Het pictogram verschijnt alleen wanneer er een overeenkomst is.

Wanneer u een gemarkeerd document opent, biedt de duplicaatwaarschuwing **Bekijk duplicaat**, **Toch doorgaan** en, als het document nog niet gearchiveerd is, **Archiveren**. Bekijk de overeenkomende records voordat u een actie kiest. Zie [de Dashboard-handleiding](../../dashboard/README.md) voor de documentlijst.
