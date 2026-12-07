# Validatie van het totaalbedrag

**Validatie van het totaalbedrag** (Total Amount Validation) bepaalt hoe strikt DocBits het **berekende** totaalbedrag van een document vergelijkt met het **geëxtraheerde** totaalbedrag. Wijken beide meer af dan is toegestaan, dan wordt het veld op het validatiescherm rood gemarkeerd. Gebruik de instelling om kleine afrondingsverschillen te accepteren of om een exacte overeenkomst af te dwingen.

De instelling geldt voor één documenttype tegelijk. De kaart wordt alleen getoond voor deze documenttypen: **Invoice**, **Order Confirmation**, **Credit Note** en **Customer Orders**.

## De instelling openen

1. Open **Instellingen → Documentverwerking → Documenttypen**.
2. Selecteer op de kaart van het documenttype het tandwielpictogram (**Meer Instellingen**).
3. Klap **Total Amount Validation** uit. De ondertitel luidt *Check of the calculated against the extracted total amount*.

## De toleranties-schakelaar

De kaart heeft één schakelaar, **Allow a tolerance for the total amount**. Hij kent drie toestanden:

| Toestand | Effect |
| --- | --- |
| Nooit opgeslagen voor dit documenttype | De kaart toont een opmerking dat de standaardafrondingstolerantie van de organisatie geldt. Dit is de toestand van een documenttype voordat iemand de schakelaar heeft gebruikt. |
| **Uit** (opgeslagen) | Elk verschil tussen het berekende en het geëxtraheerde totaal markeert het veld rood, zelfs een verschil van 0,01. |
| **Aan** | Verschillen tot het door u ingestelde maximum worden geaccepteerd. |

Om op een documenttype dat nooit is opgeslagen een exacte overeenkomst te eisen, schakelt u de tolerantie in en weer uit.

Wanneer de schakelaar aan staat, verschijnen twee velden:

| Veld | Betekenis |
| --- | --- |
| **Max. difference** | Het grootste geaccepteerde verschil. Voer een getal van 0 of meer in. De standaardwaarde is **0,1**. |
| Eenheid | **Value** voor een absoluut bedrag, of **%** voor een percentage van het berekende totaal. Een percentage moet tussen 0 en 100 liggen. |

Elke wijziging wordt opgeslagen zodra u haar aanbrengt, met de melding *Saved Successfully!*.

{% hint style="info" %}
Een tolerantie maakt de controle toegeeflijker. Houd haar zo klein als uw proces toelaat, want een grotere tolerantie laat echte extractiefouten in het totaal ongemerkt passeren.
{% endhint %}

## Gerelateerde pagina's

* [Meer Instellingen](README.md)
* [Aangepaste validatieregels](../custom-validation-rules.md)
