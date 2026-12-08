# Documenttypen

Een documenttype vertelt DocBits welk soort document wordt verwerkt (bijvoorbeeld een factuur of een orderbevestiging) en hoe: welke velden en tabelkolommen worden geëxtraheerd, hoe waarden worden gecorrigeerd en gecontroleerd, welke indeling de beoordelaar ziet en welke scripts worden uitgevoerd. Elk documenttype wordt afzonderlijk geconfigureerd.

**Waar:** Instellingen → Documentverwerking → Documenttypen (zijbalkgroep **Documentverwerking**). U hebt beheerderstoegang nodig.

{% embed url="https://youtu.be/pFz_6tvNlU4" %}
DocBits Document Types Explained: Create, Configure & Assign Processing Settings
{% endembed %}

<figure><img src="../../../../.gitbook/assets/doctypes-activation-20261207-nl.png" alt="De pagina Documenttypen in de DocBits-instellingen: standaarddocumenttypen en aangepaste documenttypen, elke kaart met de schakelaars Activeren en Extraction, een instellingentandwiel en koppelingen naar Indelingen, Velden, Tabellen, Validatieregels, Transformatieregels, Scripts, Modeltraining, E-Doc, Document-subtypen en Logboeken"><figcaption><p>De pagina Documenttypen. Elke kaart heeft de schakelaars Activeren en Extraction, het instellingentandwiel en de hieronder beschreven configuratiekoppelingen.</p></figcaption></figure>

## Overzicht

De pagina Documenttypen toont alle documenttypen die DocBits herkent en verwerkt. De pagina is opgedeeld in twee secties:

* **Standaarddocumenttypen**: Vooraf geconfigureerde typen van DocBits (bijvoorbeeld factuur, creditnota, leveringsbon, orderbevestiging, inkooporder en contract; de exacte lijst hangt af van uw organisatie). Elke kaart draagt de badge **Standaard**. Deze typen kunnen niet worden verwijderd. Typen die niet beschikbaar zijn voor uw gebruikersgroep worden niet getoond.
* **Aangepaste documenttypen**: Typen die u voor uw specifieke zakelijke behoeften aanmaakt. Een aangepaste kaart toont bovendien een prullenbakpictogram om het type te verwijderen. Een aangepast type kan na het aanmaken niet meer worden hernoemd.

## Bedieningselementen per documenttype

Elke kaart van een documenttype toont:

| Bedieningselement | Beschrijving |
|---------|-------------|
| **Activeren** | Schakelaar die dit documenttype voor verwerking in- of uitschakelt. Zie [Een documenttype activeren of deactiveren](activation.md). |
| **Extraction** | Schakelaar die de extractiemodus kiest, **Flex** of **Fix**. Deze schakelt extractie niet in of uit. De modus kan alleen voor aangepaste documenttypen worden gewijzigd; voor standaardtypen wordt de wijziging met een foutmelding afgewezen. |
| **Instellingen** (tandwielpictogram) | Opent [Meer instellingen](more-settings/README.md) voor dit documenttype, bijvoorbeeld Aangepaste validatieregels, Transformatieregels en Duplicaatdetectie. |
| **Verwijderen** (prullenbakpictogram, alleen aangepaste typen) | Verwijdert het aangepaste documenttype na een bevestiging. Zie [Een aangepast documenttype verwijderen](#een-aangepast-documenttype-verwijderen). |

## Configuratiekoppelingen

Onder de schakelaars Activeren en Extraction heeft elke kaart koppelingen naar de configuratiegebieden van dat documenttype. **Indelingen**, **Velden**, **Tabellen**, **Modeltraining** en **Document-subtypen** worden altijd getoond. **Validatieregels**, **Transformatieregels**, **Scripts**, **E-Doc** en **Logboeken** verschijnen alleen wanneer de bijbehorende functie voor het type of de organisatie is ingeschakeld; een kaart kan dus minder koppelingen tonen dan de onderstaande lijst.

| Koppeling | Wat u configureert | Gids |
|------|--------------------|-------|
| **Indelingen** | Waar de velden zich op de documentafbeelding bevinden in de validatieweergave. | [Lay-outbeheer](layout-manager/README.md) |
| **Velden** | De gegevensvelden die DocBits uit dit documenttype extraheert. | [Velden](fields/README.md) |
| **Tabellen** | De kolommen van de regelitemtabel. | [Tabelkolommen](table-columns/README.md) |
| **Validatieregels** | Uw eigen regels voor waarden die correct moeten zijn voordat een document kan worden geëxporteerd. | [Aangepaste validatieregels](custom-validation-rules.md) |
| **Transformatieregels** | Stappen die waarden corrigeren na de extractie en vóór de validatie. | [Transformatieregels](transformation-rules/README.md) |
| **Scripts** | Scripts die tijdens de verwerking van een document worden uitgevoerd. | [Scripts](script/README.md) |
| **Modeltraining** | De trainingsgegevens en het model voor dit documenttype. | [Modeltraining](model-training/README.md) |
| **E-Doc** | Standaarden voor elektronische documenten zoals XRechnung, ZUGFeRD, EDI en FatturaPA. | [E-Docs](edi/README.md) |
| **Document-subtypen** | Subcategorieën van dit documenttype, bijvoorbeeld één per leveranciersjabloon. | [Document-subtypen](document-sub-types.md) |
| **Logboeken** | Eén vermelding per evaluatie van een validatie-, transformatie- of indelingsselectieregel, inclusief het conditiespoor. | [Logboeken](custom-validation-rules.md#logs) |

## Aangepaste validatieregels

Aangepaste validatieregels zijn regels die **u** schrijft voor één documenttype. Ze controleren waarden die de standaardveldcontroles niet kunnen afdekken, bijvoorbeeld een btw-nummer van de leverancier dat alleen vereist is voor Duitse facturen boven 250 EUR, of een vervaldatum die niet vóór de factuurdatum mag liggen. Elke regel heeft een voorwaarde die bepaalt of de regel überhaupt van toepassing is, een controle die waar moet zijn en een ernstniveau dat bepaalt of een overtreding het document blokkeert (Error) of alleen een melding toont (Warning).

Twee dingen die u vooraf moet weten:

* De regels worden **per documenttype** ingeschakeld, niet voor de hele organisatie. Open het instellingentandwiel van de kaart, open het paneel **Aangepaste validatieregels** en zet de schakelaar aan. De kaart toont dan de koppeling **Validatieregels**.
* Zolang de schakelaar aan staat, worden de ingebouwde bedragcontroles (totaalbedrag = netto + btw, en de controles van de regelbedragen) vervangen door uw regels. Maak de controles waarop u vertrouwt eerst opnieuw als regels aan voordat u de schakelaar aanzet.

De koppeling op de kaart opent de regellijst van het documenttype, waar u regels aanmaakt, activeert, bewerkt, test en verwijdert.

{% hint style="info" %}
Om een regel te kopiëren in plaats van opnieuw op te bouwen, volgt u [Aangepaste validatieregel dupliceren](duplicate-a-custom-validation-rule.md).
{% endhint %}

[Aangepaste validatieregels](custom-validation-rules.md) legt de hele werkwijze uit: inschakelen, de regellijst, de drie niveaus (headerveld, tabelregel, hele tabel), de controles (Required, Formula, Pattern, Range, Compare fields, Allowed values, List of Values), de conditiestap [Regelvoorwaarden (Applies when)](rule-conditions-applies-when.md), een regel testen aan de hand van een document, de uitvoeringslogboeken [Logboeken](custom-validation-rules.md#logs), kant-en-klare recepten en probleemoplossing.

## Velden en vereiste informatie

De koppeling **Velden** van een kaart opent de veldconfiguratie van het documenttype: groep, technische veldnaam, weergavelabel, vereist, alleen-lezen, verborgen en de OCR- en Match Score-drempels. Een leesbaar weergavelabel is een aparte instelling naast de technische veldnaam; het wijzigen ervan creëert geen nieuw veld. Een veld als vereist markeren betekent dat een waarde moet worden verstrekt. Het verzint geen ontbrekende waarde en garandeert geen correcte extractie. Zie [Velden](fields/README.md) en [Velden toevoegen en bewerken](fields/adding-and-editing-fields.md).

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/document-types-fields-admin/v1/nl.mp4" %}
Velden van een documenttype configureren
{% endembed %}

[Bekijk met ondertiteling](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/document-types-fields-admin/v1/nl.html)

Test een gewijzigde configuratie met representatieve documenten voordat u deze in productie gebruikt.

## Een aangepast documenttype maken

1. Scroll naar de sectie **Aangepaste documenttypen**.
2. Klik op **+ Nieuw**.
3. Voer een duidelijke naam in voor het nieuwe documenttype. De naam mag letters, cijfers, spaties, koppeltekens en underscores bevatten. DocBits zet spaties om in underscores en de naam in hoofdletters, en de naam mag niet overeenkomen met een bestaand standaard- of aangepast type. De naam kan later niet worden gewijzigd.
4. Voltooi de aangeboden installatiestappen voor de beoogde extractiemodus, velden, groepen en eventuele tabellen.
5. Zet daarna **Activeren** aan op de nieuwe kaart. **Een nieuw documenttype is standaard inactief** en verwerkt geen documenten totdat u het activeert.

Modeltraining en extractieconfiguratie staan los van het louter opslaan van de instelling voor een verplicht veld.

## Een aangepast documenttype verwijderen

Alleen aangepaste documenttypen kunnen worden verwijderd. Standaardtypen hebben geen prullenbakpictogram.

<figure><img src="../../../../.gitbook/assets/doctypes-custom-overview-20261207-nl.png" alt="De sectie Aangepaste documenttypen van de pagina Documenttypen met de knop Nieuw; elke aangepaste kaart toont de schakelaars Activeren en Extractie, het instellingentandwiel en een prullenbakpictogram"><figcaption><p>De sectie Aangepaste documenttypen. In tegenstelling tot de standaardtypen heeft elke aangepaste kaart een prullenbakpictogram.</p></figcaption></figure>

1. Klik op de kaart van het aangepaste type op het prullenbakpictogram.
2. Bevestig het dialoogvenster **Weet je het zeker? Bevestig je keuze!** met **Verwijderen**. In de interface is er geen ongedaanmaking.

<figure><img src="../../../../.gitbook/assets/doctypes-delete-dialog-20261207-nl.png" alt="Het bevestigingsdialoogvenster Weet je het zeker? Bevestig je keuze! met de knoppen Annuleren en Verwijderen boven de pagina Documenttypen"><figcaption><p>Verwijderen vraagt om bevestiging. Annuleren laat het type ongewijzigd.</p></figcaption></figure>

Bij het verwijderen verdwijnt het type samen met zijn veldgroepen, velden, veldvalidatieregels, tabellen en tabelkolommen. Er wordt niet gecontroleerd of er documenten van dit type bestaan, en bestaande documenten worden niet gewijzigd of verwijderd. Deactiveer het type in plaats van het te verwijderen als u alleen de verwerking wilt stoppen, omdat deactiveren de volledige configuratie behoudt (zie [Een documenttype activeren of deactiveren](activation.md)).

{% hint style="info" %}
Zie [Documenttype instellen](../../../setup/document-types/) voor gedetailleerde installatie-instructies.
{% endhint %}
