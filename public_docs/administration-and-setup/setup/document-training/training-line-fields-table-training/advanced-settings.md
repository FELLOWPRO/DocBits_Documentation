# Geavanceerde instellingen

In sommige documenten kunnen tabelstructuren complex zijn - meerdere regels beslaan, gegroepeerde informatie bevatten of onnodige extra rijen bevatten. De _Geavanceerde instellingen_ in trainingsmodus stellen u in staat om de tabeluitvoer voor dergelijke gevallen nauwkeuriger en consistenter af te stemmen.

Om toegang te krijgen tot deze instellingen, activeert u **Trainingsmodus** en klikt u op het **Instellingen** tandwielicoon in de bovenste actiebalk:

![](../../../../.gitbook/assets/a-training-line-fields-table-training-advanced-settings-gear-en-20261014.png)

## Aantal koptekstrijen

**Gebruik deze instelling om te definiëren uit hoeveel regels de tabelkop bestaat.**

Sommige tabellen hebben meerdere regels in de kop. Bijvoorbeeld, de kop van deze tabel beslaat twee regels:

![](../../../../.gitbook/assets/a-training-line-fields-table-training-advanced-settings-header-two-lines-en-20261014.png)

Stel het **Aantal koptekstrijen** in om overeen te komen:

![](../../../../.gitbook/assets/a-training-line-fields-table-training-advanced-settings-header-row-count-en-20261014.png)

### Waarom is dit belangrijk?

Als u dit niet instelt, kan DocBits de tweede regel behandelen als gegevens in plaats van als onderdeel van de koptekst, wat leidt tot extractiefouten:

**Voor:**

![](../../../../.gitbook/assets/a-training-line-fields-table-training-advanced-settings-header-before-en-20261014.png)

Na:

![](../../../../.gitbook/assets/a-training-line-fields-table-training-advanced-settings-header-after-en-20261014.png)

## Verplaats extra rijen naar prullenbak

**Gebruik dit om ongewenste meerregelige vermeldingen te negeren, zoals overloopbeschrijvingen.**

In dit voorbeeld loopt de beschrijving over meerdere rijen, maar alleen de eerste regel is relevant:

![](../../../../.gitbook/assets/a-training-line-fields-table-training-advanced-settings-overflow-doc-en-20261014.png)

Activeer **Verplaats extra rijen naar prullenbak** om de overloop te verwijderen:

![](../../../../.gitbook/assets/a-training-line-fields-table-training-advanced-settings-move-extra-rows-en-20261014.png)

**Resultaat na mapping:**

![](../../../../.gitbook/assets/a-training-line-fields-table-training-advanced-settings-trash-result-en-20261014.png)

## Minimum gegroepeerde rijen

**Gebruik dit wanneer rijen onder één hoofdrij moeten worden gegroepeerd (bijv. regelitems met meerdere subregels).**

Hier zijn slechts drie van de zes rijen relevant. Twee belangrijke kolommen zijn toegewezen (bijv. Positie, Beschrijving), terwijl andere worden behandeld als aangepaste velden.

Begin met het instellen van **Aantal koptekstrijen** en de **Minimum gegroepeerde rijen**:

![](../../../../.gitbook/assets/a-training-line-fields-table-training-advanced-settings-min-grouped-en-20261014.png)

Schakel ook **Verplaats extra rijen naar prullenbak** in om irrelevante gegevens op te ruimen:

<figure><img src="../../../../.gitbook/assets/docbits_purchase_order_supplier.png" alt="DocBits Aankoop Bestelling Leverancier" width="522"><figcaption></figcaption></figure>

Definieer vervolgens de groeperingssleutelkolom, bijv. _Positie_:

![](../../../../.gitbook/assets/a-training-line-fields-table-training-advanced-settings-group-key-en-20261014.png)

**Resultaat:**

![](../../../../.gitbook/assets/a-training-line-fields-table-training-advanced-settings-grouped-result-en-20261014.png)

## Omgekeerde groepering

**Gebruik dit wanneer de groeperingsrij** _**na**_ **de rijen verschijnt die het moet groeperen.**

Als de rij die met andere gegevens moet worden gegroepeerd _boven_ de groeperingssleutel verschijnt, schakel dan deze optie in:

![](../../../../.gitbook/assets/a-training-line-fields-table-training-advanced-settings-reverse-doc-en-20261014.png)

Schakel **Omgekeerde groepering** in, groepeer op een hoofdkolom (bijv. Netto bedrag), en gebruik **Verplaats extra rijen naar prullenbak** indien nodig:

![](../../../../.gitbook/assets/a-training-line-fields-table-training-advanced-settings-reverse-dialog-en-20261014.png)

**Definitief resultaat:**

![](../../../../.gitbook/assets/a-training-line-fields-table-training-advanced-settings-reverse-result-en-20261014.png)

## Samenvatting

Gebruik de _Geavanceerde instellingen_ om DocBits te leren hoe om te gaan met meer complexe of inconsistente tabelstructuren. Deze instellingen verbeteren de precisie van extractie door rekening te houden met:

* Meerregelige kopteksten
* Meerrijige beschrijvingen
* Gegroepeerde regelitems
* Omgekeerde volgorde van gegroepeerde gegevens

Door deze opties in te schakelen tijdens de training, zorgt u ervoor dat DocBits de juiste tabelstructuur onthoudt voor toekomstige documenten met dezelfde lay-out.

**Gerelateerde handleidingen** · [Regelvelden trainen/Tabel Training](README.md) · [Documenttraining](../README.md)
