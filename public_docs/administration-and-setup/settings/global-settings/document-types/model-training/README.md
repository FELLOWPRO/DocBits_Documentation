# Modeltraining

De pagina zelf heet **Model Trainen**. Alleen beheerders kunnen hem openen.

<figure><img src="../../../../../.gitbook/assets/model-training-page-en-20261010.png" alt="Pagina Train Model van het documenttype Invoice met voorbeeldmetrics, Import, Train model, Test classification en de lijst met trainingsdocumenten"><figcaption><p><em>Afbeelding · Engels</em> — De pagina Train Model toont de voorbeeldmetrics, de acties Import, Train model en Test classification en de lijst met trainingsdocumenten.</p></figcaption></figure>

## Overzicht

Modeltraining leert DocBits hoe het uw documenten herkent. Beheerders importeren voorbeeld-PDF-documenten, starten de training en controleren daarna met nieuwe documenten of DocBits het juiste documenttype en de juiste herkomst toewijst. Zie [Doel en gebruik](purpose-and-use-model-training.md) voor wanneer training de moeite waard is.

De pagina is één enkele pagina: er zijn geen tabbladen, geen trainingsgeschiedenis en geen statuspaneel.

Open de pagina onder **Instellingen → Documentverwerking → Documenttypen** en selecteer **Modeltraining** op de kaart van het documenttype.

## Belangrijkste functies en opties

1. **Metrics-overzicht** (boven de lijst):
   * **Steekproef**: aantal geïmporteerde voorbeelddocumenten in de lijst eronder.
   * **Geëxporteerd**: aantal documenten dat uw organisatie heeft verwerkt en dat DocBits automatisch als trainingsvoorbeeld heeft verzameld (bijvoorbeeld geëxporteerde of handmatig gecorrigeerde documenten van dit type). Alleen getoond als de waarde groter is dan nul.
   * **Bedrijf Σ**: alle trainingsvoorbeelden van dit documenttype in uw organisatie: geïmporteerde voorbeelden plus de automatisch verzamelde. Alleen getoond als de waarde groter is dan nul.
   * **Algemeen Σ**: dezelfde telling voor dit documenttype over alle organisaties op het platform. Het is een platformbrede teller, geen telling van uw eigen documenten. Alleen getoond als de waarde groter is dan nul.
2. **Opties voor trainen en testen**:
   * **Importeren**: voegt voorbeelddocumenten toe aan de trainingslijst. Alleen PDF-bestanden worden geaccepteerd. Zie [Voorbeelddocumenten voor modeltraining importeren](import-data-model-training.md).
   * **Model trainen**: start de training van het classificatiemodel van uw hele organisatie, niet alleen van dit documenttype. Het gebruikt uw geïmporteerde voorbeelden en de trainingsvoorbeelden die DocBits automatisch heeft verzameld. De training draait op de achtergrond en kan enkele minuten duren. DocBits toont een melding wanneer hij is gestart en controleert de voortgang ongeveer elke 10 seconden; na 30 minuten meldt de pagina dat de training nog loopt, maar ze gaat op de server door. Een foutmelding verschijnt als de training mislukt.
   * **Testclassificatie**: controleert welk documenttype en welke herkomst DocBits toewijst aan één PDF-document dat u uploadt. Zie [Het model testen](testing-the-model.md).
3. **Lijst met trainingsdocumenten**:
   * **Naam**: bestandsnaam van elk geïmporteerd trainingsdocument.
   * **Acties** (het driepuntsmenu in elke rij): **Delete** verwijdert dat document onmiddellijk uit de lijst, zonder bevestiging, en dit kan niet ongedaan worden gemaakt. Zie [Trainingsgegevens beheren](manage-training-data.md).

<figure><img src="../../../../../.gitbook/assets/model-training-train-started-20261207-nl.png" alt="Pagina Model Trainen met de infomelding De modeltraining is gestart. Dit kan enkele minuten duren. en de knop Model trainen in de laadstatus"><figcaption><p>Nadat u op <strong>Model trainen</strong> hebt geklikt, toont DocBits een melding en blijft de knop bezig terwijl de training loopt.</p></figcaption></figure>

## Vereisten en beperkingen

* Alleen beheerders kunnen de pagina openen.
* **Model trainen** en **Testclassificatie** zijn altijd beschikbaar; er is geen minimumaantal geïmporteerde documenten. Resultaten zijn pas zinvol met voldoende gevarieerde voorbeelden.
* Een document dat al in de lijst staat, kan niet opnieuw worden geïmporteerd.
* Training geldt voor de hele organisatie en alleen voor **nieuwe** documenten. Documenten die al zijn geclassificeerd, worden niet opnieuw geclassificeerd.
* Er is geen terugdraaien: een nieuwe training vervangt het vorige model en er zijn geen modelversies om naar terug te keren. Worden de resultaten slechter, corrigeer dan de trainingslijst en train opnieuw.
* DocBits traint ook elk uur automatisch opnieuw, onder meer met geëxporteerde en handmatig gecorrigeerde documenten, zodat het model verandert ook als u niet op **Model trainen** klikt. Met de knop werkt de wijziging alleen eerder.
* Importeren en trainen veranderen hoe DocBits nieuwe documenten herkent. Controleer het effect na elke training met **Testclassificatie** en enkele echte documenten.

## Veelvoorkomende problemen

| Probleem | Wat te doen |
| --- | --- |
| Import wordt geweigerd als "invalid file type" | Alleen PDF-bestanden kunnen worden geïmporteerd. Converteer andere formaten eerst. |
| Import wordt geweigerd als "already uploaded" | Het document staat al in de trainingslijst. Kies andere documenten. |
| De melding zegt dat de training nog loopt | De training gaat op de achtergrond door. Wacht enkele minuten en voer dan **Testclassificatie** uit. |
| Testclassificatie toont **Failed** | Het gevonden documenttype komt niet overeen met dit documenttype. Het resultaat toont alleen de badge **Failed**, zonder het gevonden type of scores. Importeer meer en gevarieerdere voorbeelden van dit type, train opnieuw en test opnieuw. Zie [Aanbevolen werkwijzen](best-practices.md). |
