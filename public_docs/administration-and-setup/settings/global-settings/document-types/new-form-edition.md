# Een nieuwe versie van een formulier instellen

Als een formulier dat DocBits al verwerkt bij de jaarwisseling verandert, kunnen er velden bijkomen of van plaats veranderen. Om beide versies te verwerken, kopieert u het bestaande subtype en stelt u de kopie in als een nieuw subtype van hetzelfde documenttype. Behoud het oude subtype zolang er nog oude formulieren binnenkomen. U stelt dit per organisatie in. U hoeft hiervoor geen code te schrijven.

## Stappen

Voer stap 2 tot en met 9 uit in de **testorganisatie**. Pas de **productieorganisatie** pas in stap 10 aan, nadat de test is geslaagd.

1. **Vergelijk de formulieren.** Controleer de velden, hun positie en het aantal pagina’s. Noteer elk verschil dat u moet instellen. Bewaar van beide versies een voorbeeld voor de tests in stap 9.
2. **Kopieer het oude subtype.** Open bij de documentsubtypen het menu **Acties** van het oude subtype en kies **Kopiëren**. Neem het jaar van de nieuwe versie op in de naam. U kunt de naam later niet meer wijzigen. Open vervolgens **Bewerken** en stel de titel in. Zie [Acties gebruiken](using-actions.md).
3. **Controleer de velden en de lay-out.** De kopie bevat de lay-outs en de velden uit de eigen veldgroepen van het subtype. Voeg velden die aan een groep van het bovenliggende documenttype zijn toegevoegd opnieuw toe. Ook instellingen zoals de waardenlijst en het veldlabel kunnen ontbreken. Vergelijk elk veld met dat van het oude subtype. Controleer naast de lijst met instellingen ook een verwerkt testdocument van het nieuwe subtype. Voeg waar nodig velden toe, verplaats ze of verwijder ze. Noteer voor stap 8 welke velden u hebt toegevoegd, hernoemd of verwijderd. Zie [Subtypen configureren](configure-subtypes.md).
4. **Koppel de scripts opnieuw.** Scripts die alleen voor het oude subtype gelden, worden niet gekopieerd. Koppel onder [Scripts](configure-subtypes.md#scripts) de benodigde scripts aan het nieuwe subtype en activeer ze.
5. **Stel de toewijzing van het nieuwe subtype in.** Door het kopiëren veranderen de bestaande regels niet. Regels die het oude subtype toewijzen, blijven dat ook bij nieuwe formulieren doen.
   * Controleer alle [classificatieregels](../../document-processing/classification-and-extraction/README.md#classification-rules) waarin het oude documentsubtype staat. Maak voor het nieuwe subtype een regel met een patroon dat alleen bij de nieuwe versie past, bijvoorbeeld de streepjescode. Het dialoogvenster accepteert geen patroon dat al bij een andere regel in gebruik is. Wijzigt u de oude regel, dan krijgen ook oude formulieren die eraan voldoen het nieuwe subtype.
   * Gebruikt uw organisatie [AI-modellen](../../document-processing/classification-and-extraction/README.md#ai-models), controleer dan het documentsubtype van de labels. In het bewerkingsvenster van een label kunt u het subtype niet kiezen. Vraag uw DocBits-consultant om de toewijzing te wijzigen.
6. **Controleer de andere verwijzingen naar het oude subtype.** Deze instellingen gelden niet automatisch voor de kopie. Voeg het nieuwe subtype toe waar dezelfde verwerking nodig is en behoud het oude zolang er oude documenten binnenkomen.
   * Controleer de [voorwaarden](rule-conditions-applies-when.md) voor het documentsubtype in regels voor validatie, transformatie en selectie van de lay-out.
   * Controleer de [selectieregels voor lay-outs](layout-manager/layout-selection-rules.md) die een lay-out van het oude subtype kiezen. De kopie heeft eigen lay-outs.
   * Controleer de [workflows](../../../workflow/README.md) met een voorwaarde voor het subtype.
   * Controleer scripts voor het hele documenttype die in de code het subtype toetsen.
7. **Importeer voorbeelden en train het model.** [Importeer voorbeeldbestanden in pdf-formaat](model-training/import-data-model-training.md) van de nieuwe versie en start de training. De training geldt voor de hele organisatie en werkt alleen voor nieuwe documenten. [Test de classificatie](model-training/testing-the-model.md) voordat u op het resultaat vertrouwt. De training slaat het documenttype en de herkomst van het voorbeeld op, maar niet het subtype. Stap 5 blijft dus nodig.
8. **Werk de export bij.** DocBits kiest de exportconfiguratie op basis van het documenttype. Beide versies gebruiken daardoor dezelfde configuratie.
   * Voeg alle nieuwe velden uit stap 3 die het doelsysteem nodig heeft toe aan het toewijzingsbestand of het exportbestand, bijvoorbeeld de XML-uitvoer. Controleer de vermeldingen voor hernoemde en verwijderde velden. Behoud de vermeldingen die de oude versie nog nodig heeft. Zie [Export](../../document-processing/export/README.md).
   * De instelling voor het exporteren van niet-gematchte inkooporderregels wordt per subtype opgeslagen en niet gekopieerd. Bij de inkooporderinstellingen kunt u geen subtype kiezen. Heeft het oude subtype een eigen waarde, vraag dan uw DocBits-consultant om die voor het nieuwe subtype in te stellen.
9. **Test met echte documenten.** Verwerk in de testorganisatie meerdere nieuwe formulieren en ten minste één oud formulier. Controleer het subtype, de veldwaarden, de lay-out, de workflow en het exportresultaat. Ga bij een verkeerd subtype terug naar stap 5.
10. **Herhaal de configuratie in productie.** Voer stap 2 tot en met 8 uit in de productieorganisatie en controleer de eerste verwerkte documenten. De interne sleutel van het subtype bevat de organisatie. Kies het subtype in de regels opnieuw of voer het opnieuw in. Neem de waarde uit de testorganisatie niet over. Verwijder het oude subtype pas als er geen oude formulieren meer binnenkomen en er geen documenten van die versie meer zijn.

Alleen als een script, export of integratie nieuwe code vereist, moet u nieuwe software uitrollen.

## Verantwoordelijkheden en controle

| Stap | Vereist | Verantwoordelijke | Bewijs |
| --- | --- | --- | --- |
| 1. Formulieren vergelijken | Nieuw formulier en oud subtype | Consultant | Aantekeningen en voorbeeldbestanden |
| 2. Subtype kopiëren | Stap 1 | Beheerder | Nieuw subtype in de lijst met naam en titel |
| 3. Velden en lay-out controleren | Stap 1 en 2 | Beheerder | Vergelijking van veldinstellingen, lay-outvoorbeeld en lijst met wijzigingen |
| 4. Scripts koppelen | Stap 2 en 3 | Beheerder | Lijst met actieve scripts |
| 5. Toewijzing instellen | Stap 2 | Beheerder | Classificatieregel met het nieuwe subtype |
| 6. Verwijzingen controleren | Stap 2 en 3 | Beheerder | Lijst met gecontroleerde regels en workflows |
| 7. Importeren en trainen | Stap 1 en de voorbeelden | Beheerder | Trainingslijst en resultaat van de classificatietest |
| 8. Export bijwerken | Veldenlijst uit stap 3 | ERP-verantwoordelijke | Toewijzingsbestand met de toegevoegde velden |
| 9. Documenten testen | Stap 3 tot en met 8 | Consultant | Verwerkte testdocumenten van beide versies |
| 10. Productie instellen | Geslaagde test in stap 9 | Beheerder | Subtype in productie en eerste verwerkte documenten |

## Gerelateerde pagina’s

* [Documentsubtypen](document-sub-types.md)
* [Subtypen configureren](configure-subtypes.md)
* [Acties gebruiken](using-actions.md)
* [Modeltraining](model-training/README.md)
* [Classificatie en extractie](../../document-processing/classification-and-extraction/README.md)
* [Regelvoorwaarden (Applies when)](rule-conditions-applies-when.md)
* [Exporteren](../../document-processing/export/README.md)
