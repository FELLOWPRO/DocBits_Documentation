# Tabelextractie voor kostenelement

Kostenelementen zijn kostenposten of andere bedragen die als aparte regels in een factuurtabel voorkomen, bijvoorbeeld vracht of verpakkingskosten, en die u anders wilt boeken dan gewone artikelen. Als deze functie is ingeschakeld en het document geëxtraheerde regels heeft, kan DocBits die regels classificeren tegen de kostenelementen die voor de organisatie zijn geconfigureerd. Een reviewer kan de classificatie van een regel in de documenttabel corrigeren.

## De instelling inschakelen

1. Open **Settings → Document Processing → Classification and Extraction** (zijbalkgroep **Documentverwerking**).
2. Blijf op **General** en klap **Extraction** uit.
3. Zoek **Table extraction for costing element** onder de velden die voor tabelextractie worden gevraagd. Een beheerder kan deze schakelaar voor de organisatie aanzetten.

<figure><img src="../../../../.gitbook/assets/costing-table-extraction-setting-en.png" alt="The Extraction section of the Classification and Extraction settings with the switches Table Extraction, AI Table extraction, Use Table Extraction Vision, Use Structured Extraction, Table extraction for costing element, Auto extract tax code, Save extraction rules, Extract hidden fields and the AI model selector"><figcaption><p><em>Afbeelding · Engels</em> — De schakelaar <strong>Table extraction for costing element</strong> staat tussen <strong>Use Structured Extraction (AI)</strong> en <strong>Auto extract tax code</strong>.</p></figcaption></figure>

{% hint style="info" %}
De schakelaar alleen maakt geen kostenelementen of factuurregels aan. Configureer eerst de elementen en importeer eventueel vereiste gegevens. De gekoppelde [handleiding voor het instellen van kostenelementen](../../../../infor-integration-and-configuration/importing-customer-master-data/m3/table-extraction-for-costing-element.md) legt het M3-voorbeeld uit. Zie [Classification and Extraction](README.md) voor de andere extractiebesturingselementen.
{% endhint %}

## Een regel controleren of corrigeren

Open een document waarvan de factuurtabel geëxtraheerde regels bevat en bekijk het pictogram voor het kostenelement naast de betreffende regel. Selecteer het pictogram om de beschikbare classificaties te openen. Kies het juiste geconfigureerde kostenelement, of kies **Uncategorize** als de regel een gewoon artikel is. Controleer daarna de resulterende regel en de totalen voordat u het document opslaat.

Als het pictogram of een classificatie ontbreekt, controleert u eerst of het document geëxtraheerde regels heeft, de functie is ingeschakeld en er een kostenelement voor de organisatie is geconfigureerd.
