# Verwerkingstijden van facturen instellen

Met **Invoice processing times** kan Company Brain voor één factuur uitleggen waar de verwerkingstijd is gebleven: ontvangst, aanmaken in het systeem, extractie, validatie, goedkeuring, export en betaling, elk met dagen. Deze pagina is bedoeld voor **beheerders**. Uw gebruikers vinden de voorbeeldvragen onder [Verwerkingstijden van facturen in de chat laten toelichten](invoice-processing-times.md).

De functie is een schakelaar **per organisatie** en staat **standaard uit**.

{% hint style="info" %}
Het hier beschreven gedrag hebben wij op 28 november 2026 gemeten op onze DocBits Local-testinstallatie. Hoe de functie zich gedraagt met uw facturen en in uw omgeving, valt buiten deze pagina.
{% endhint %}

## Inschakelen

1. Open **Company Brain** → **Settings** en kies het tabblad **Organisation**. Alleen beheerders zien dit tabblad.
2. Scrol naar **Functions**.
3. Schakel **Invoice processing times** in.

De instelling geldt voor de hele organisatie. In de Duitse interface heet de schakelaar **Rechnungs-Durchlaufzeiten**; de naam in de Nederlandse interface is niet gecontroleerd.

## Voorwaarden

* **Factuurgegevens en geschiedenis bestaan in DocBits.** De assistent berekent de tijden uit de documentgeschiedenis, de factuurgegevens en het tijdstip van import. Stappen waarvoor DocBits geen vermelding heeft, worden getoond als "not recorded". Dit kan bij sommige facturen goedkeuring, export en betaling betreffen.
* **Voor contractvoorwaarden: contracten in een kennisbank.** Een voorwaarde zoals de betalingstermijn van een raamovereenkomst wordt **door de assistent uit de contracten gelezen** in een kennisbank. Ze is niet als gestructureerd veld opgeslagen. Bij facturen zonder contract antwoordt de assistent "no structured contract" en werkt hij alleen met de factuurgegevens. Willen uw gebruikers ERP-vervaldata met contractvoorwaarden vergelijken, upload de contracten dan eerst naar een kennisbank. Zie [Taken en waar u ze vindt](tasks-and-where-to-find-them.md).

## Wie welke facturen ziet

De functie volgt de **weergave van suborganisaties van de gebruiker die de vraag stelt**. Facturen van andere suborganisaties worden niet gevonden: de assistent antwoordt "no invoice found" en geeft geen aanwijzing of de factuur bestaat. Een gebruiker die "no invoice found" meldt voor een factuur die wel bestaat, werkt dus vaak in een andere suborganisatie.

## Wat u na het inschakelen controleert

1. Vraag in **Chat** met de agent **Smart Reasoning** naar **één bekende factuur** op factuurnummer of document-ID.
2. Vergelijk elke stap en zijn dagen met de geschiedenis van de factuur in DocBits.
3. Controleer een factuur zonder contract: u moet "no structured contract" zien.
4. Controleer een factuur met een contract: verschilt de contractvoorwaarde van de ERP-vervaldatum, dan noemt de assistent de tegenstrijdigheid.
5. Controleer als gebruiker van een **andere suborganisatie** dat de factuur niet wordt gevonden.

## Gegevensbescherming

* De assistent werkt met de factuurgegevens en de geschiedenis van **uw organisatie** en alleen voor de facturen die de vragende gebruiker mag zien.
* Contractvoorwaarden worden gelezen uit contracten in een kennisbank. Controleer wie die kennisbank kan openen voordat u er contracten in zet.

## Beperkingen van deze fase

* **Geen bedragen.** De functie licht tijden toe, geen sommen. Het bedrag van een contantkorting ontbreekt; een gemiste kortingstermijn is alleen aan de dagen te herkennen.
* **Eén factuur per vraag.** Een analyse over veel facturen is gepland en **niet beschikbaar**.
* **Stappen die niet zijn vastgelegd** verschijnen als "not recorded".
* **De goedkeurder als persoon wordt niet beoordeeld.**
* **Kalenderdagen**, afgerond: 8,83 dagen goedkeuring worden als 9 dagen weergegeven.

Zie ook: [Verwerkingstijden van facturen in de chat laten toelichten](invoice-processing-times.md), [Taken en waar u ze vindt](tasks-and-where-to-find-them.md) en [Wat het wel en niet kan](what-it-can-and-cannot-do.md).
