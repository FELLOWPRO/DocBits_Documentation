# Script

<figure><img src="../../../../../.gitbook/assets/scripts-list-20261207-nl.png" alt="De scriptlijst van een documenttype met de scriptkaarten, de zoekbalk met filterknop, de statusfilters, de sorteerknoppen en de knop Nieuw"><figcaption><p>De scriptlijst van een documenttype.</p></figcaption></figure>

{% embed url="https://youtu.be/n8NpWWIjmlA" %}
DocBits-scripts uitgelegd: eigen logica automatiseren in uw documentworkflow
{% endembed %}

## Waarvoor scripts dienen

Scripts automatiseren regels die specifiek zijn voor uw organisatie, zodat mensen ze niet met de hand op het validatiescherm hoeven toe te passen. Typische toepassingen in DocBits:

* **Waarden opschonen en standaardiseren**, bijvoorbeeld valutasymbolen omzetten naar ISO-codes of referentienummers aanvullen (zie [Velden formatteren en combineren](scripting-in-docbits/sample-scripts/more-examples.md)).
* **Bedrijfsregels toepassen**, bijvoorbeeld een inkoopordernummer alleen voor inkoopfacturen verplicht stellen of een goedkeuringstaak aanmaken voor hoge bedragen (zie [Taak bij Hoog Factuurbedrag](scripting-in-docbits/sample-scripts/task-high-amount.md) en [Dynamische Verplichte Velden](scripting-in-docbits/sample-scripts/dynamic-required-fields.md)).
* **Gegevens controleren tegen andere gegevens**, bijvoorbeeld een leverancier tegen stamgegevens of de regeltotalen tegen het nettobedrag (zie [Leverancier Lookup Validatie](scripting-in-docbits/sample-scripts/lookup-supplier-validation.md) en [Tabelsom Validatie](scripting-in-docbits/sample-scripts/table-sum-validation.md)).
* **Herhaalde stappen automatiseren**, bijvoorbeeld PO-matching starten of een vervaldatum berekenen (zie [Automatische PO-Matching](scripting-in-docbits/sample-scripts/auto-po-matching.md) en [Vervaldatumberekening](scripting-in-docbits/sample-scripts/due-date-calculation.md)).

Scripts beheert u onder **Instellingen → Documenttypen** (groep **Documentverwerking**): selecteer **Scripts** bij een documenttype. Begin met [Scripts activeren en beheren](script-activation-and-management.md).

## Overzicht

Met scripts voegt u uw eigen bedrijfslogica toe aan de documentverwerking: velden vullen of corrigeren, datums en totalen berekenen, velden verplicht of verborgen maken, waarden als ongeldig markeren of taken aanmaken. Scripts zijn in Python geschreven en draaien automatisch op het verwerkingsmoment dat u kiest, voor elk document van het geselecteerde documenttype.

Gebruik een script wanneer een regel niet met de standaard veldinstellingen of validatieregels is uit te drukken, bijvoorbeeld "zet het valutasymbool om naar een ISO-code" of "zet de vervaldatum 30 dagen na de factuurdatum".

Open de scripts onder **Instellingen → Documentverwerking → Documenttypen** en selecteer **Scripts** op de kaart van het documenttype.

## Voorwaarden

* De module **Document Script** moet voor uw organisatie zijn ingeschakeld. Zonder die module verschijnt de link **Scripts** niet op de kaart van het documenttype.
* Voor het openen van de editor is een beheerder nodig. Heeft u geen toegang, dan toont de editor een kaart **No access** in plaats van het script.
* De editor accepteert alleen **Python**; er is geen taalkeuze.

## Belangrijkste kenmerken en opties

1. **Scriptbeheer**:
   * **Name**: unieke naam van het script.
   * **Document Type** en **Sub Document Type**: de documenten waarop het script van toepassing is.
   * **Trigger On**: wanneer het script draait. Beschikbare opties: **After Extraction**, **Before Transformation**, **After Transformation**, **Before Validation**, **After Validation**, **Before Formatting**, **After Formatting**, **On Field Change**, **On Table Change**, **Before PO Matching**, **On Save**, **Approval** en **All**.
   * **Execution order**: bepaalt de volgorde van scripts die bij **dezelfde trigger** draaien (lagere nummers eerst). Scripts met verschillende triggers draaien in de volgorde van de verwerkingsstappen (bijvoorbeeld **After Extraction** vóór **Before Validation**), ongeacht hun nummers; scripts met de trigger **All** draaien als laatste.
   * **Active/Inactive**: schakel een script in of uit zonder het te verwijderen. Een inactief script draait niet.
2. **Scripteditor**: schrijf en bewerk de Python-code, met een AI-assistent en een versiegeschiedenis. Zie [Scripts maken en bewerken](creating-and-editing-scripts.md) en [AI-assistent in de scripteditor](script-ai-assistant.md).
3. **Functies en voorbeelden**: [Scripting in DocBits](scripting-in-docbits/README.md) toont de functies, de [contextvariabelen](scripting-in-docbits/context-variables.md) en kant-en-klare [voorbeeldscripts](scripting-in-docbits/sample-scripts/README.md).

## Hoe scripts draaien

* Scripts draaien in een beperkte Python-omgeving. U kunt de DocBits-functies en standaard Python-bewerkingen gebruiken, maar geen `import`, `open`, `eval` of vergelijkbare functies; het script wordt gecontroleerd bij het opslaan en opnieuw bij het uitvoeren.
* Faalt een script, dan wordt het document **niet** gestopt: DocBits legt de mislukking voor dat script vast (succes of mislukking, looptijd en foutmelding) en gaat verder met het volgende script. Het scriptlogboek op het validatiescherm van het document toont dit.
* Alleen **actieve** scripts draaien. De uitvoeringsvolgorde sorteert alleen scripts die dezelfde trigger delen (zie boven).

## Voordat u scripts gebruikt

Een script dat automatisch draait, kan waarden op elk document wijzigen. De editor heeft geen knop **Test**. Test het script eerst door representatieve documenten te verwerken, bij voorkeur in een testorganisatie, en schakel het pas in wanneer het resultaat klopt. Zie [Scripts testen](testing-scripts.md) en [Scripts activeren en beheren](script-activation-and-management.md).
