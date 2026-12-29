# Validatie en Match Score instellen

**Force Validatie**, **OCR** en **Overeenkomstscore** bepalen wanneer een veldwaarde de aandacht van een persoon nodig heeft. Het zijn afzonderlijke instellingen die voor elk veld van een documenttype kunnen worden ingesteld.

Open **Instellingen → Documentverwerking → Documenttypen**, kies **Velden** op de kaart van het documenttype en zoek met **Zoeken op naam** een veld, bijvoorbeeld `invoice_id` (getoond als **Factuurnummer**). Klik na elke wijziging op **Instellingen opslaan**.

<figure><img src="../../../../../.gitbook/assets/fields-search-filtered-20261207-nl.png" alt="Veldrij van invoice_id met de afzonderlijke kolommen Force Validatie, OCR en Overeenkomstscore"><figcaption><p>Force Validatie, OCR en Overeenkomstscore zijn afzonderlijke kolommen in de veldrij.</p></figcaption></figure>

## Force Validation

Wanneer **Force Validatie** is ingeschakeld, moet een gebruiker de waarde van het veld in het validatiescherm bevestigen. Tot die tijd wordt het veld gemeld als "requires validation" en is het document niet gereed. Gebruik het voor waarden waarbij een fout duur is, zoals bedragen of bankgegevens.

* Het staat los van **Vereist**. **Vereist** controleert alleen dat het veld een waarde heeft; een veld als verplicht markeren schakelt Force Validation niet in.
* Het selectievakje is vergrendeld voor velden die **Verborgen** zijn; het inschakelen van **Verborgen** schakelt Force Validation ook uit.
* Het maakt geen vergelijkingsregel of reguliere expressie. Aangepaste controles worden afzonderlijk geconfigureerd, zie [Aangepaste validatieregels](../custom-validation-rules.md).

## OCR-drempel

De waarde **OCR** is de minimale herkenningszekerheid (0 tot 100) die een waarde nodig heeft. Is de zekerheid van een geëxtraheerde waarde lager en heeft nog niemand het veld bevestigd, dan markeert DocBits het veld met een melding "low confidence", zodat een gebruiker het controleert.

## Match Score-drempel

De waarde **Overeenkomstscore** is de minimale matchscore (0 tot 100) die een waarde nodig heeft. Is de score van een geëxtraheerde waarde lager en heeft nog niemand het veld bevestigd, dan markeert DocBits het veld met een melding "low match score".

## Standaardwaarden en waarden per veld

* Elke veldrij heeft een eigen waarde voor **OCR** en **OVEREENKOMSTSCORE**, ingesteld op 50 tenzij gewijzigd. De schuifregelaars bovenaan schrijven hun waarde in één keer naar alle rijen en vervangen waarden per veld.
* Een waarde in een veldrij geldt alleen voor dat veld; er is geen overerving vanaf de schuifregelaars.
* Een hogere drempel geeft meer waarschuwingen en meer handmatige controles; een lagere drempel geeft er minder. Begin met de standaardwaarden en wijzig een drempel alleen voor velden die regelmatig onjuiste waarden of onnodige waarschuwingen veroorzaken.
* **Standaardinstellingen herstellen** zet alle veldinstellingen van het documenttype terug (niet alleen de drempels), onmiddellijk en zonder bevestiging. Gebruik het alleen als u al uw eigen instellingen wilt verwerpen.

Een veld wordt in deze volgorde gecontroleerd: **Vereist** (waarde ontbreekt), daarna **Force Validatie**, daarna de drempels voor OCR en Match Score.

Voor de andere kolommen zie [Velden](README.md) en [Veldeigenschappen configureren](configuring-field-properties-1.md).

**Wanneer is een overeenkomst betrouwbaar?** · [Foutanalyse](../../../../../practice/50-cases.md#set-6)
