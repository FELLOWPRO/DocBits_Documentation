# DocBits Operator

DocBits Operator voert taken uit op basis van instructies van gebruikers. Een instructie beschrijft de stappen, terwijl variabelen de gegevens leveren die voor een bepaalde uitvoering nodig zijn.

## Inschakelen en openen

1. Open **Instellingen → Documentverwerking → Module → Documentintegratie** (zijbalkgroep **Documentverwerking**).
2. Schakel in de kaart **Documenttype** **DocBits Operator** in. Hiervoor is een beheerder van de organisatie nodig. Eerst opent een abonnementsvenster; de schakelaar blijft uit tot u bevestigt.
3. Open **DocBits Operator** via de hoofdnavigatie van de toepassing.

<figure><img src="../../.gitbook/assets/site-extra-modules-document-integration-nl.png" alt="Modules voor documentintegratie: scripts, documentscan, barcode-extractie en aangepaste stamgegevens."><figcaption><p>Modules voor documentintegratie: scripts, documentscan, barcode-extractie en aangepaste stamgegevens.</p></figcaption></figure>

## Een instructie invoeren

Gebruik het invoerveld onderaan het scherm om het verwachte resultaat en de te nemen stappen te beschrijven. Schrijf variabelen tussen accolades, zoals `{invoice_number}` of `{url}`. De tandwielknop opent het venster om namen en waarden van variabelen te definiëren.

<figure><img src="../../.gitbook/assets/site-extra-docbits-operator-en.png" alt="Interface van DocBits Operator met een leeg instructieveld. Er is geen taak gestart."><figcaption><p><em>Afbeelding · Engels</em> — Interface van DocBits Operator met een leeg instructieveld. Er is geen taak gestart.</p></figcaption></figure>

De pijl start de uitvoering. Het downloadpictogram opent het venster om de prompt op te slaan en het prullenbakpictogram wist het gesprek. Het openen van het opslagvenster slaat geen sjabloon op.

Zie de [Prompt-schrijfgids](prompt-writing-guide.md) voor voorbeelden.

## Een instructie opslaan

Voer in het opslagvenster een **promptnaam** in. De optie voor openbaar delen regelt het delen van het sjabloon. Gebruik bij het voorbereiden van een gedeeld sjabloon variabelenamen in de instructie en lever vóór elke uitvoering de benodigde waarden aan.

<figure><img src="../../.gitbook/assets/site-extra-operator-prompt-dialog-en.png" alt="Leeg opslagvenster voor prompts. Er zijn geen waarden ingevoerd en de laatste knop Save is niet gebruikt."><figcaption><p><em>Afbeelding · Engels</em> — Leeg opslagvenster voor prompts. Er zijn geen waarden ingevoerd en de laatste knop Save is niet gebruikt.</p></figcaption></figure>

Indien ingeschakeld opent de knop voor het bewerken van variabelen de variabelendefinities. De opslagknop slaat het sjabloon op. Gebruik het kruisje rechtsboven om het venster te sluiten zonder op te slaan.

In de afgebeelde versie sluit **Cancel** dit venster zonder op te slaan. **Edit Variables** kan voor een lege prompt uitgeschakeld zijn; voer de bedoelde instructie en variabelen in voordat u de knop gebruikt.

## Opgeslagen instructies

Het menu rechtsboven opent de zijbalk met opgeslagen prompts. Die heeft aparte secties voor prompts van de organisatie en openbare prompts, plus zoeken op naam.

Prompts van de organisatie hebben pictogrammen voor uitvoeren, bewerken en verwijderen. In de openbare sectie voert de pijl het geselecteerde sjabloon uit. Lever de waarden van de variabelen aan voordat u het uitvoert.

## Bedieningselementen tijdens de uitvoering

Tijdens de uitvoering kunt u pauzeren, hervatten, annuleren of de besturing overnemen. Pauzeren stopt verdere stappen terwijl u de huidige status bekijkt. Hervatten zet het werk voort; annuleren beëindigt de uitvoering. Met de besturing overnemen kunt u handmatig met de browserweergave werken.

<figure><img src="../../.gitbook/assets/image (4).png" alt="Voorbeeld van de pictogrammen voor hervatten en stoppen."><figcaption><p>Voorbeeld van de pictogrammen voor hervatten en stoppen.</p></figcaption></figure>

## Detailweergave

De uitbreidknop opent de detailweergave van de uitvoering. Gebruik die om de acties, de huidige stap en de berichten van de Operator te volgen en om bij de bedieningselementen van de uitvoering te komen.

<figure><img src="../../.gitbook/assets/Detailed view .jpg" alt="Uitbreidpictogram voor de detailweergave."><figcaption><p>Uitbreidpictogram voor de detailweergave.</p></figcaption></figure>
