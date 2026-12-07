# Trainingsgegevens beheren

De trainingslijst op de pagina [Modeltraining](README.md) toont de voorbeelddocumenten die voor het documenttype zijn geïmporteerd, op bestandsnaam. Trainingsvoorbeelden die DocBits automatisch uit verwerkte documenten verzamelt, staan hier niet; ze worden alleen geteld in **Exported** en **Company Σ**. U kunt documenten toevoegen en weer verwijderen.

## Documenten toevoegen

Gebruik **Import** om PDF-documenten toe te voegen, zie [Voorbeelddocumenten voor modeltraining importeren](import-data-model-training.md). Een document dat al in de lijst staat, kan niet tweemaal worden toegevoegd.

## Documenten verwijderen

1. Open **Instellingen → Documentverwerking → Documenttypen** en selecteer **Model Training** op de kaart van het documenttype.
2. Open in de rij van het document het driepuntsmenu onder **Actions** en kies **Delete**.

Verwijder documenten die niet representatief zijn, bij een ander documenttype horen of per vergissing zijn geïmporteerd. **Delete** werkt onmiddellijk, vraagt om geen bevestiging en kan niet ongedaan worden gemaakt.

Een trainingsdocument, de labels of de metadata ervan bewerken is niet mogelijk. Om een voorbeeld te corrigeren, verwijdert u het en importeert u het gecorrigeerde bestand.

## Na wijzigingen

Klik opnieuw op **Train model** zodat het model de gewijzigde lijst gebruikt, en controleer het resultaat daarna met [Test classification](testing-the-model.md).
