# Tabelextractie voor kostenelement

Kostenelementen zijn kostenposten of andere bedragen die als aparte regels in een factuurtabel voorkomen, bijvoorbeeld vracht of verpakkingskosten, en die u anders wilt boeken dan gewone artikelen. Als deze functie is ingeschakeld en het document geëxtraheerde regels heeft, kan DocBits die regels classificeren tegen de kostenelementen die voor de organisatie zijn geconfigureerd. Een reviewer kan de classificatie van een regel in de documenttabel corrigeren.

## De instelling inschakelen

1. Open als beheerder **Classificatie En Extractie** in de instellingen. Ontbreekt dit menuonderdeel, open dan `/settings/classify-extract` in uw DocBits-omgeving.
2. Klap op het tabblad **Algemeen** de sectie **Extractie** uit.
3. Schakel onder de aangevraagde velden **Tabelextractie voor kostenelement** in.

<figure><img src="../../../../.gitbook/assets/doc-type-charge-0101-nl.png" alt="Schakelaar ‘Tabelextractie voor kostenelement’ boven ‘Automatisch belastingcode ophalen’" width="800"><figcaption><p>Met de bovenste schakelaar herkent DocBits kostenelementen. In dit voorbeeld staat de schakelaar uit.</p></figcaption></figure>

{% hint style="info" %}
De schakelaar alleen maakt geen kostenelementen of factuurregels aan. Configureer eerst de elementen en importeer eventueel vereiste gegevens. De gekoppelde [handleiding voor het instellen van kostenelementen](../../../../infor-integration-and-configuration/importing-customer-master-data/m3/table-extraction-for-costing-element.md) legt het M3-voorbeeld uit. Zie [Classificatie En Extractie](README.md) voor de andere extractiebesturingselementen.
{% endhint %}

## Een regel controleren of corrigeren

Open een document waarvan de factuurtabel geëxtraheerde regels bevat en bekijk het pictogram voor het kostenelement naast de betreffende regel. Selecteer het pictogram om de beschikbare classificaties te openen. Kies het juiste geconfigureerde kostenelement, of kies **Uncategorize** als de regel een gewoon artikel is. Controleer daarna de resulterende regel en de totalen voordat u het document opslaat.

Als het pictogram of een classificatie ontbreekt, controleert u eerst of het document geëxtraheerde regels heeft, de functie is ingeschakeld en er een kostenelement voor de organisatie is geconfigureerd.
