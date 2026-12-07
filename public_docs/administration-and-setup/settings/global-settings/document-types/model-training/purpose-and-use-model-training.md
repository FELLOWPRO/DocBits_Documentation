# Doel en gebruik: modeltraining

Modeltraining verbetert hoe DocBits uw documenten herkent. U levert voorbeeld-PDF-documenten van een documenttype aan, start de training, en DocBits gebruikt ze om voor nieuwe documenten te bepalen bij welk documenttype en welke herkomst ze horen.

## Wanneer trainen

* Nieuwe leveranciers of lay-outs worden als het verkeerde documenttype geclassificeerd.
* U hebt een documenttype toegevoegd en wilt dat DocBits het automatisch herkent.
* Bij veel documenten van één documenttype moet het type handmatig worden gecorrigeerd.

Training is niet voor elke wijziging nodig. Ontbrekende of onjuiste veldwaarden worden afgehandeld door [veldinstellingen](../fields/README.md), [scripts](../script/README.md) of de configuratie van tabellen en extractie, niet door modeltraining.

## Wat het wijzigt en waarop u moet letten

* DocBits traint ook elk uur automatisch opnieuw, onder meer met geëxporteerde en handmatig gecorrigeerde documenten. Met een klik op **Train model** werkt een wijziging alleen eerder.
* Training wijzigt het model van uw hele organisatie, niet alleen van één documenttype, en geldt alleen voor nieuwe documenten. Al geclassificeerde documenten veranderen niet. Er is geen terugdraaien of geschiedenis van modelversies.
* Na de training worden nieuwe documenten met het bijgewerkte model geclassificeerd. Controleer daarna enkele documenten van uw belangrijkste documenttypen, want een gewijzigd model kan ook beïnvloeden hoe andere documenten worden herkend.
* Maak en test wijzigingen in een klantomgeving eerst in een testorganisatie voordat u in productie traint.

Volgende stappen: [Voorbeelddocumenten importeren](import-data-model-training.md), [Trainingsgegevens beheren](manage-training-data.md), [Het model testen](testing-the-model.md).
