# Velden

De pagina **Veldinstellingen** van een documenttype toont elk veld dat DocBits voor dat type extraheert of opslaat. Hier bepaalt u welke velden de validatie nodig heeft en hoeveel herkenningszekerheid elk veld vereist. Open de pagina via de kaart van het documenttype: **Instellingen → Documentverwerking → Documenttypen**, en kies daarna **Velden** op de kaart.

<figure><img src="../../../../../.gitbook/assets/fields-page-20261207-nl.png" alt="Pagina Veldinstellingen van het documenttype Factuur: de schuifregelaars OCR en Overeenkomstscore en de knop Standaardinstellingen herstellen bovenaan, daaronder de groep Factuurgegevens met één rij per veld en de kolommen Vereist, Alleen Lezen, Verborgen, Force Validatie, Telt Als Correctie, Gebruik AI, OCR, Overeenkomstscore en Formule"><figcaption><p>De pagina <strong>Veldinstellingen</strong> van het documenttype Factuur. De schakelaars en drempels in een rij gelden voor dat ene veld.</p></figcaption></figure>

## Overzicht

Elk veld kan worden aangepast om de nauwkeurigheid en efficiëntie van gegevensregistratie en validatie te optimaliseren. Een wijziging op deze pagina geldt alleen voor het documenttype; andere documenttypen behouden hun eigen veldinstellingen. Voor wanneer en waarom u veldinstellingen wijzigt, zie [Doel en gebruik](purpose-and-use.md).

## Wat de pagina bepaalt

* **Herkenningsinstellingen**: de schuifregelaars **OCR** en **OVEREENKOMSTSCORE** bovenaan schrijven hun waarde in één keer naar de cellen **OCR** en **OVEREENKOMSTSCORE** van **alle** veldrijen van het documenttype (de schuifregelaars tonen de hoogste waarde die in de rijen wordt gevonden). Daarna kunt u de waarde van afzonderlijke velden in hun eigen rij wijzigen.
* **Standaardinstellingen herstellen** (rode knop): zet **alle** veldinstellingen van dit documenttype terug, niet alleen de schuifregelaars: Required, Read Only, Hidden, Force Validation, de drempels, gewijzigde weergavenamen, Use AI en Counts as correction. Velden en groepen die u zelf hebt aangemaakt blijven behouden. De actie werkt onmiddellijk, zonder bevestiging en zonder **Instellingen opslaan**; gebruik haar dus alleen als u alle wijzigingen van het documenttype wilt verwerpen.
* **Veldgroepen**: de velden zijn gegroepeerd naar onderdeel van het document, zoals *Factuurgegevens*, *Betalingsgegevens* en *Inkooporder*. **Veld maken** in een groepskop voegt een veld aan die groep toe. **Nieuwe groep maken** vraagt om een **Naam** (zonder spaties) en een **Titel** en maakt de groep direct aan. Een groep die u zelf hebt gemaakt, kunt u met het prullenbakpictogram in de groepskop verwijderen; standaardgroepen zijn vergrendeld.

<figure><img src="../../../../../.gitbook/assets/field-create-group-20261207-nl.png" alt="Dialoog Documenttypedetails voor een nieuwe veldgroep met Naam, Titel, Annuleren en Opslaan"><figcaption><p><strong>Nieuwe groep maken</strong> vraagt om een naam zonder spaties en een titel.</p></figcaption></figure>
* **Zoeken op naam**: filtert de lijst tijdens het typen; het zoekt in de weergavenaam, de technische naam en de groepstitel.
* **Instellingen opslaan**: schrijft de wijzigingen weg die in de veldrijen zijn gemaakt (schakelaars, drempels, weergavenamen). Het aanmaken van een veld of groep wordt direct opgeslagen en heeft deze knop niet nodig; **Standaardinstellingen herstellen** wordt eveneens direct toegepast.
* **Mastergegevensinstellingen**: opent de lookup-stamgegevens van het documenttype.

## De kolommen van een veldrij

* **Velden**: een invoerveld met de naam die gebruikers zien (de weergavenaam), met in kleine letters de technische naam van het veld. U kunt de weergavenaam direct in de rij bewerken en opslaan met **Instellingen opslaan**. De technische naam en het gegevenstype kunnen niet worden gewijzigd.
* **VEREIST**: het document kan de validatie niet afronden zolang het veld leeg is.
* **Alleen Lezen**: de waarde wordt getoond, maar kan tijdens de validatie niet worden bewerkt.
* **Verborgen**: het veld wordt niet in de interface getoond. Het inschakelen schakelt ook **Vereist** en **FORCE VALIDATIE** voor de rij uit en vergrendelt beide selectievakjes.
* **FORCE VALIDATIE**: de waarde moet de validatieregels van het veld doorstaan voordat het document kan worden gevalideerd.
* **Telt Als Correctie**: wanneer uitgeschakeld, telt een wijziging van de waarde van dit veld niet als handmatige correctie in het touchless-percentage. Laat de optie voor gewone velden ingeschakeld.
* **Gebruik AI**: of de AI-extractie het veld vult. **Standaard** behoudt het ingebouwde gedrag van het veld, **Ja** en **Nee** forceren het gedrag voor dit veld. Het einde van elke optie (**aangevraagd** / **niet aangevraagd**) geeft aan wat de extractie momenteel met het veld doet.

<figure><img src="../../../../../.gitbook/assets/fields-use-ai-dropdown-20261207-nl.png" alt="Veldinstellingen met de keuzelijst Gebruik AI van de rij Factuurnummer geopend met de opties Standaard · aangevraagd, Ja · aangevraagd en Nee · niet aangevraagd"><figcaption><p>De keuzelijst <strong>Gebruik AI</strong> van een veldrij biedt <strong>Standaard</strong>, <strong>Ja</strong> en <strong>Nee</strong>.</p></figcaption></figure>
* **OCR** en **OVEREENKOMSTSCORE**: drempels voor dit ene veld. Rijen hebben altijd een waarde (50 tenzij gewijzigd); er is geen gedrag waarbij leeg betekent dat de schuifregelaar wordt gebruikt.
* De pictogrammen aan het einde van de rij: het prullenbakpictogram verwijdert een veld dat u zelf hebt aangemaakt (standaardvelden zijn vergrendeld; u bevestigt **Are you sure?**), een ander pictogram opent **Update de vertaalsleutel** voor het veldlabel en het infopictogram toont een tooltip.

<figure><img src="../../../../../.gitbook/assets/field-translation-key-20261207-nl.png" alt="Dialoog Update de vertaalsleutel voor het veld invoice_id met Veldnaam, Titel en Vertaalsleutel en de knoppen Terug en Update"><figcaption><p>Het vertaalpictogram aan het einde van een rij opent <strong>Update de vertaalsleutel</strong>.</p></figcaption></figure>

Het selectievakje in de kop van de kolommen **VEREIST**, **Alleen Lezen**, **Verborgen** en **FORCE VALIDATIE** schakelt die kolom in één keer in of uit voor elk veld van het documenttype. Als een paar instellingen niet kunnen worden toegepast, vraagt een melding u de rijen te controleren.

## Een veld bewerken

Voor een bestaand veld is er geen bewerkingsdialoog. Wijzig de weergavenaam in de cel **Velden** van de rij, wijzig de schakelaars en drempels in dezelfde rij en klik op **Instellingen opslaan**. De naam en het gegevenstype van een bestaand veld kunnen niet worden gewijzigd; maak een nieuw veld aan als u een andere naam of een ander type nodig hebt.

Om velden naar een andere groep te verplaatsen, vinkt u ze aan in de eerste kolom, kiest u **Veldgroep opnieuw toewijzen** in het menu in de tabelkop en selecteert u de doelgroep.

## Documenttypen met subtypen

Wanneer de pagina voor een subtype is geopend, toont ze een tweede tabblad dat naar het bovenliggende documenttype is genoemd en eindigt op **Fields (ReadOnly)**. Dat tabblad toont ter referentie de velden die van het bovenliggende documenttype worden overgenomen; ze worden op het bovenliggende documenttype gewijzigd.

{% hint style="info" %}
Het toevoegen van een veld, ook van een veld met een toeslag, wordt stap voor stap beschreven op [Nieuwe velden met toeslagen](new-fields-with-charges.md). De dialoog zelf wordt behandeld op [Velden toevoegen en bewerken](adding-and-editing-fields.md).
{% endhint %}

## Aanbevelingen

* Markeer alleen velden als **Vereist** die u echt nodig hebt in vervolgstappen, bijvoorbeeld voor de export. Elk verplicht veld blokkeert de validatie zolang het leeg is.
* Gebruik **Force Validatie** alleen voor kritieke waarden, zoals bedragen. Elk geforceerd veld voegt voor elk document een handmatige controle toe.
* Houd de waarden voor OCR en MATCH SCORE op 50 totdat u een patroon van onnodige of gemiste waarschuwingen ziet; wijzig de drempels dan alleen in de rijen van de betrokken velden. Het verplaatsen van een schuifregelaar overschrijft de waarde van elke veldrij.
* Test elke wijziging met enkele echte documenten van het documenttype voordat u erop vertrouwt. Voer de wijziging in een klantomgeving eerst in een testorganisatie door.
* Als iets zich niet gedraagt zoals verwacht, zie [Probleemoplossing](troubleshooting-2.md).
