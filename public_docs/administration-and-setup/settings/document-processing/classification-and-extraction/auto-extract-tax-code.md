# De belastingcode automatisch uitlezen

Wanneer deze instelling aan staat, vult DocBits het veld voor de belastingcode op het validatiescherm automatisch in, zodat beoordelaars de code niet voor elke factuur hoeven te kiezen. De code wordt afgeleid van het documenttype (kostenfactuur of orderfactuur), van de vraag of de factuur een belastingbedrag toont, van het belastingpercentage en van het land van de leverancier ten opzichte van het land van uw eigen bedrijf.

## Vereisten

* Voor het documenttype is een **belastingcodeveld** ingesteld. Zonder dat veld valt er niets in te vullen.
* Uw belastingcodes in het ERP komen overeen met de codes in de onderstaande tabel. De tabel toont de codes die de automatische logica gebruikt; controleer ze aan de hand van uw eigen configuratie voordat u op het resultaat vertrouwt.

## Waar u het inschakelt

1. Ga naar **Settings → Document Processing → Classification and Extraction** (zijbalkgroep **Documentverwerking**).
2. Klap **Extraction** uit op het tabblad **General** en schakel **Auto extract tax code** in.

<figure><img src="../../../../.gitbook/assets/s150-auto_extract_tax_code_1.png" alt="Het gedeelte Extraction van de instellingen voor Classification and Extraction met de schakelaar Auto extract tax code"><figcaption><p>De schakelaar <strong>Auto extract tax code</strong> in de extractie-instellingen.</p></figcaption></figure>

## Hoe de belastingcode wordt bepaald

* **Kostenfactuur** betekent een factuur zonder PO-nummer. **Orderfactuur** betekent een factuur met een PO-nummer.
* Het land van de leverancier wordt afgeleid uit de eerste twee tekens van de Tax ID of uit het land van het adres van de leverancier.
* "Land van het bedrijf" is het land van uw eigen bedrijf; "EU-land" en "niet-EU-land" worden getoetst aan de landentabel van het ERP.
* De tekstwaarde ("LD", "ED", "ID", "IG") wordt gecombineerd met het belastingpercentage, afgerond naar het hoogste absolute bedrag op de factuur.

| Factuurtype | Belastingbedrag op factuur | Land van leverancier | Belastingcode | Tekstwaarde |
| --- | --- | --- | --- | --- |
| Kostenfactuur | Ja | Land van het bedrijf | NAGDH | LD + % |
| Kostenfactuur | Nee | Land van het bedrijf | NAGD0 | LD + % |
| Kostenfactuur | Nee | Ander EU-land | EUDH | ED 0 % |
| Kostenfactuur | Nee | Niet-EU-land | IMGD | ID 0 % |
| Orderfactuur | Ja | Land van het bedrijf | NAHGH | IG + % |
| Orderfactuur | Nee | Land van het bedrijf | NAHG0 | IG + % |
| Orderfactuur | Ja | Ander EU-land | EUGH | ED 0 % |
| Orderfactuur | Ja | Niet-EU-land | IMHG | IG 0 % |

{% hint style="info" %}
De bovenstaande codes zijn die welke de automatische logica gebruikt. Of ze per organisatie kunnen worden gewijzigd, wordt hier niet beschreven; neem contact op met support als uw ERP andere belastingcodes gebruikt.
{% endhint %}

Beoordelaars kunnen de belastingcode op het validatiescherm nog steeds wijzigen voordat ze een document goedkeuren.

**Gerelateerde handleidingen** · [Classificatie en extractie](README.md)
