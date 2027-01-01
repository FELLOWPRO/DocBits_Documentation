# Geavanceerde instellingen

Een artikel op een bestelling beslaat drie regels, het volgende maar één. Hoe weet DocBits welke regels bij elkaar horen? In de trainingsmodus geef je aan waar de tabelkop eindigt, welke rijen één artikel vormen en waar DocBits tekst moet splitsen.

Open de tabelextractie en schakel de **Trainingsmodus** in. Zie je nog geen tabel? Laat DocBits dan automatisch tabellen detecteren. Klik boven de herkende tabel op het tandwiel **Instellingen**. Klap **Geavanceerde instellingen** open om de opties voor het groeperen van rijen te bekijken.

<figure><img src="../../../../.gitbook/assets/training-advanced-gear-20270101-nl.png" alt="Trainingsmodus ingeschakeld en tandwiel voor de instellingen boven de tabel" width="593"><figcaption></figcaption></figure>

## Aantal koptekstrijen

Tel de rijen met kolomnamen en eenheden. Staat er ‘Prijs’ op de eerste regel en ‘in EUR’ direct daaronder, dan horen beide rijen bij de tabelkop.

<figure><img src="../../../../.gitbook/assets/training-example-header-two-lines-20270101-nl.png" alt="Tabelkop met kolomnamen in de eerste rij en valuta in de tweede" width="700"><figcaption><p>Tabelkop met kolomnamen in de eerste rij en valuta in de tweede</p></figcaption></figure>

Vul in dit voorbeeld **2** in bij **Aantal koprijen**.

<figure><img src="../../../../.gitbook/assets/training-advanced-header-20270101-nl.png" alt="Aantal koprijen ingesteld op 2" width="700"><figcaption></figcaption></figure>

### Waarom is dit belangrijk?

Als je maar één koprij opgeeft, kan DocBits de tweede rij als artikel opnemen. Vergelijk het eerste artikel in de tabel met het origineel.

<figure><img src="../../../../.gitbook/assets/a-training-line-fields-table-training-advanced-settings-header-before-en-20261014.png" alt="Vóór de correctie staat de tweede koprij tussen de artikelgegevens."><figcaption></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/a-training-line-fields-table-training-advanced-settings-header-after-en-20261014.png" alt="Na de correctie begint de tabel met het eerste artikel."><figcaption></figcaption></figure>

## Verplaats extra rijen naar prullenbak

Een omschrijving kan meerdere regels beslaan. Controleer eerst of de volgende regels belangrijke informatie bevatten, zoals een artikelnummer.

<figure><img src="../../../../.gitbook/assets/training-example-overflow-doc-20270101-nl.png" alt="Artikelen met omschrijvingen van meerdere regels in het brondocument" width="700"><figcaption><p>Artikelen met omschrijvingen van meerdere regels in het brondocument</p></figcaption></figure>

Heb je alleen de eerste rij per artikel nodig? Kies dan **Afval** bij **Verplaats extra rijen naar**.

<figure><img src="../../../../.gitbook/assets/training-advanced-trash-20270101-nl.png" alt="Afval geselecteerd als bestemming voor extra rijen" width="700"><figcaption></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/a-training-line-fields-table-training-advanced-settings-trash-result-en-20261014.png" alt="Uitgelezen tabel met één rij per artikel"><figcaption></figcaption></figure>

## Minimum gegroepeerde rijen

Als elk artikel twee rijen beslaat, vormen zes rijen drie artikelen. Vul **2** in bij **Minimaal gegroepeerde rijen**. Hiermee geef je aan hoeveel rijen er minimaal nodig zijn om een groep te vormen.

<figure><img src="../../../../.gitbook/assets/training-advanced-min-20270101-nl.png" alt="Minimaal twee rijen per groep" width="700"><figcaption></figcaption></figure>

Wil je ook de extra rijen weglaten? Kies dan **Afval**.

<figure><img src="../../../../.gitbook/assets/training-advanced-mintrash-20270101-nl.png" alt="Twee koprijen, minimaal twee rijen per groep en Afval als bestemming" width="700"><figcaption></figcaption></figure>

Open het menu van de kolom waaraan je een groep herkent, bijvoorbeeld *Positie*. Kies **Groepsrijen** om de rijen te groeperen. Controleer daarna of elke positie maar één keer voorkomt.

<figure><img src="../../../../.gitbook/assets/a-training-line-fields-table-training-advanced-settings-group-key-en-20261014.png" alt="Kolommenu met de optie om rijen te groeperen"><figcaption></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/a-training-line-fields-table-training-advanced-settings-grouped-result-en-20261014.png" alt="Resultaat na het groeperen op positienummer"><figcaption></figcaption></figure>

## Maximaal aantal gegroepeerde rijen

Beslaat een artikel meestal twee of drie rijen? Vul dan **3** in bij **Maximaal aantal gegroepeerde rijen**. Een blok van vier rijen blijft apart, zodat je het kunt controleren. Laat het veld leeg als je geen bovengrens wilt instellen.

<figure><img src="../../../../.gitbook/assets/training-advanced-max-20270101-nl.png" alt="Minimaal twee en maximaal drie rijen per groep" width="700"><figcaption></figcaption></figure>

## Verschillende groepskolommen

Komt dezelfde groepssleutel vaker voor? Schakel dan **Verschillende groepskolommen** in. DocBits toont de sleutel alleen bij de eerste vermelding. Bij volgende groepen met dezelfde sleutel blijft die cel leeg. De waarden in de andere kolommen blijven staan.

<figure><img src="../../../../.gitbook/assets/training-advanced-unique-20270101-nl.png" alt="Verschillende groepskolommen ingeschakeld" width="700"><figcaption></figcaption></figure>

## Omgekeerde groepering

Staat het positienummer onder de omschrijving? Dan horen de regels boven het nummer bij die positie.

<figure><img src="../../../../.gitbook/assets/training-example-reverse-doc-20270101-nl.png" alt="Omschrijving boven de regel met het positienummer en het bedrag" width="700"><figcaption><p>Omschrijving boven de regel met het positienummer en het bedrag</p></figcaption></figure>

Schakel **Omgekeerde groepering** in en groepeer de rijen op de kolom met de sleutel. Controleer vooral het eerste en het laatste artikel.

<figure><img src="../../../../.gitbook/assets/training-advanced-reverse-20270101-nl.png" alt="Omgekeerde groepering ingeschakeld en Afval geselecteerd voor extra rijen" width="700"><figcaption></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/a-training-line-fields-table-training-advanced-settings-reverse-result-en-20261014.png" alt="Omschrijvingen gekoppeld aan de posities die eronder staan"><figcaption></figcaption></figure>

## Tekst splitsen

Komen de omschrijving en de hoeveelheid in dezelfde cel terecht? Controleer eerst waar de scheidingslijn tussen beide kolommen staat. Schakel **Tekst splitsen** in. Als DocBits de tabel opnieuw uitleest, splitst het de tekst op die lijn.

<figure><img src="../../../../.gitbook/assets/training-advanced-split-20270101-nl.png" alt="Tekst splitsen aangevinkt onderaan de geavanceerde instellingen" width="700"><figcaption></figcaption></figure>

Zodra je het vakje aanvinkt, vraagt DocBits om bevestiging. Klik op **Doorgaan** om de tabel opnieuw uit te lezen of op **Annuleren** om terug te gaan naar de instellingen. Controleer na de extractie de waarden aan beide kanten van de scheidingslijn.

<figure><img src="../../../../.gitbook/assets/training-advanced-confirm-20270101-nl.png" alt="Bevestigingsvenster met de knoppen Annuleren en Doorgaan" width="392"><figcaption></figcaption></figure>

## Samenvatting

Vergelijk het aantal artikelen, de eerste en laatste rij, de hoeveelheden en de bedragen met het origineel voordat je de regels opslaat. Controleer ook een artikel met een omschrijving van meerdere regels. Opgeslagen regels kunnen ook gelden voor andere documenten van hetzelfde type met dezelfde indeling.

**Gerelateerde handleidingen** · [Regelvelden trainen/Tabel Training](README.md) · [Documenttraining](../README.md)
