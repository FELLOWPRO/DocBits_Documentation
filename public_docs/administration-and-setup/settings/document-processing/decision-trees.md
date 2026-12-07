# Beslissingsbomen

{% embed url="https://youtu.be/omFWSkSjlL0" %}
Een beslissingsboom maken in DocBits (Voorwaarden, Beleidsregels, Testen & Exporteren)
{% endembed %}

## Overzicht

Een beslissingsboom is een regeltabel: u beschrijft voorwaarden voor documentvelden (bijvoorbeeld *Total Amount <= 1000*) en wat er moet worden teruggegeven wanneer aan de voorwaarden is voldaan (bijvoorbeeld een gebruiker of een groep). DocBits evalueert de regels voor een document en geeft het resultaat terug, zodat u beslissingen over routering en toewijzing kunt automatiseren zonder scripts. Een veelvoorkomend gebruik is het kiezen van de goedkeuringsgroep voor een factuur op basis van het bedrag.

Beslissingsbomen worden gebruikt vanuit workflows: een workflowkaart kan een beslissingsboom om een gebruiker of groep vragen, bijvoorbeeld om een taak toe te wijzen. Zie [Workflow](../../workflow/README.md).

Open de pagina via **Settings → Document Processing → Decision Trees**. Alleen beheerders kunnen de pagina zien.

#### Belangrijkste componenten

* **Lijst met beslissingsbomen**: Dit is de hoofdinterface waar alle bestaande beslissingsbomen worden weergegeven. Elke beslissingsboom kan worden gekoppeld aan een specifiek documenttype zoals een `INVOICE` of `QUOTE`.
* **Beslissingsboom-ontwerper**: Met deze interface kunt u beslissingsbomen maken en bewerken, waarbij u regels, operatoren en acties kunt definiëren die moeten worden uitgevoerd wanneer aan bepaalde voorwaarden is voldaan.

## Beslissingsboom-interface

#### Lijst met beslissingsbomen

De lijst met beslissingsbomen toont alle geconfigureerde beslissingsbomen.

<figure><img src="../../../.gitbook/assets/site-extra-decision-trees-nl.png" alt="Lijst met beslisbomen; namen en organisatiegegevens zijn afgeschermd. De verborgen rijen betekenen niet dat de lijst leeg is."><figcaption><p>Lijst met beslisbomen; namen en organisatiegegevens zijn afgeschermd. De verborgen rijen betekenen niet dat de lijst leeg is.</p></figcaption></figure>

Elke vermelding toont:

| Kolom | Beschrijving |
|--------|-------------|
| **Name** | De naam van de beslissingsboom. Klik erop om de Ontwerper te openen. |
| **Document Type** | Het documenttype waarop de boom van toepassing is (bijv. `INVOICE`, `QUOTE`). |
| **Last Modified By** | De gebruiker die de boom als laatste heeft bewerkt. |
| **Last Modified At** | Tijdstempel van de laatste wijziging. |
| **Actions** | Menu met drie puntjes om de boom te bewerken, kopiëren, exporteren of verwijderen. |

#### Een beslissingsboom maken

1. Klik op **+ Add Decision Tree** in de rechterbovenhoek.
2. Voer een **Name** in en selecteer het **Document Type**.
3. Gebruik de Beslissingsboom-ontwerper (hieronder) om voorwaarden, beleidsregels en resultaten te definiëren.

#### Een beslissingsboom importeren

Klik op **Import Decision Tree** om een eerder geëxporteerd beslissingsboombestand (JSON-formaat) te uploaden. Dit is handig voor het kopiëren van een boom tussen organisaties of omgevingen.

## Beslissingsboom-ontwerper

Met de Beslissingsboom-ontwerper kunt u regels configureren die bepalen hoe beslissingen worden genomen.

### **Componenten van de Beslissingsboom-ontwerper**

* **Select Decision Tree Policy**: Kiest hoe meerdere overeenkomende regels tot één resultaat worden gecombineerd. Dit is verplicht; een boom kan niet worden opgeslagen zonder beleid. Zie [Beslissingsboombeleid](#beslissingsboombeleid).
* **Regels**: Elke regel is één rij. Ze bestaat uit voorwaarden en een resultaat.
* **Bron selecteren**: Met deze vervolgkeuzelijst kunt u het bronveld opgeven dat moet worden geëvalueerd.
* **Operator selecteren**: Definieert de logische operator (bijv. `<=`, `>=`, `=`, `!=`) die op het bronveld moet worden toegepast.
* **Resultaat**: Definieert de uitkomst die wordt teruggegeven wanneer aan alle voorwaarden van de rij is voldaan. Voor elke resultaatkolom kiest u een **Return Type**:

| Return Type | Wat de regel teruggeeft |
| --- | --- |
| **Return Value** | Een vaste waarde die u zelf invoert. |
| **Return User** | Een gebruiker. Als meerdere gebruikers worden teruggegeven, wordt alleen de eerste toegewezen. |
| **Return Group** | Een groep. |
| **Priority** | Een prioriteitsnummer, gebruikt door het beleid Priority. |
| **Return Document Field** | De waarde van een geselecteerd documentveld. |
| **Set Document Field** | Schrijft een waarde in een geselecteerd documentveld. |

* **Nieuwe rij toevoegen**: Hiermee kunt u extra regels aan de beslissingsboom toevoegen.

### Voorbeeld van een beslissingsboomconfiguratie

Deze beslissingsboom evalueert het veld **Total Amount** en wijst het toe aan verschillende groepen op basis van vooraf gedefinieerde voorwaarden. Elke regel vergelijkt het totaalbedrag met een specifieke waarde, en op basis van welke voorwaarde waar is, wordt de bijbehorende **Group** geretourneerd.

| Regel | Voorwaarde | Return Group |
| ---- | --------- | ------------ |
| 1 | Total Amount <= 1000 | GROUP_1 |
| 2 | Total Amount <= 5000 | GROUP_2 |
| 3 | Total Amount <= 20000 | GROUP_3 |

Deze beslissingsboom evalueert twee belangrijke voorwaarden om te bepalen welke groep moet worden toegewezen: **Total Amount** en **Warehouse Status**. De boom gebruikt drempelwaarden op basis van het totaalbedrag om te definiëren welke groep wordt geretourneerd, met het aanvullende onderscheid of het magazijn is aangemerkt als "Warehouse Main", "Warehouse Sub" of "Not Warehouse Main".

<figure><img src="../../../.gitbook/assets/decision_tree_example_warehouse_status.png" alt="Beslissingsboom Voorbeeld Warehouse Status"><figcaption></figcaption></figure>

Hoe meerdere overeenkomende regels worden gecombineerd, hangt af van het gekozen beleid (zie hieronder). Let op: bij het bovenstaande voorbeeld komt een bedrag van 800 met alle drie de regels overeen, dus het beleid bepaalt welke groep wordt teruggegeven.

## Beslissingsboombeleid

Het Beslissingsboombeleid definieert hoe meerdere regels binnen een beslissingsboom worden verwerkt. Kies het beleid in **Select Decision Tree Policy** bovenaan de ontwerper.

| Als u wilt... | Gebruik |
| --- | --- |
| Zeker zijn dat precies één regel kan overeenkomen en alles anders als fout behandelen | [Uniek](decision-trees/unique-policy.md) |
| De eerste overeenkomende regel van boven nemen | [Eerst](decision-trees/first-policy.md) |
| Elke regel een prioriteit geven en de beste nemen | [Prioriteit](decision-trees/priority-policy.md) |
| De waarden van alle overeenkomende regels optellen | [Verzamelen (Sommen)](decision-trees/collect-sum-policy.md) |
| De kleinste of grootste waarde of het aantal overeenkomende regels krijgen | [Verzamelen (Min/Max/tellen)](decision-trees/collect-min-max-count-policy.md) |
| De resultaten van alle overeenkomende regels als lijst krijgen, in regelvolgorde | [Regelvolgorde](decision-trees/rule-order-policy.md) |
| Meerdere overeenkomende regels alleen accepteren als ze allemaal hetzelfde resultaat geven | [Elk](decision-trees/any-policy.md) |
| Een keten van twee goedkeurders via de aanvrager vinden | [Eerste en aangrenzende](decision-trees/first-and-adjacent-policy.md) |

U kunt kiezen uit deze beleidsregels:

* [Uniek](decision-trees/unique-policy.md)
* [Eerst](decision-trees/first-policy.md)
* [Prioriteit](decision-trees/priority-policy.md)
* [Verzamelen (Sommen)](decision-trees/collect-sum-policy.md)
* [Verzamelen (Min/Max/tellen)](decision-trees/collect-min-max-count-policy.md)
* [Regelvolgorde](decision-trees/rule-order-policy.md)
* [Elk](decision-trees/any-policy.md)
* [Eerste en aangrenzende](decision-trees/first-and-adjacent-policy.md)
* **First & Next**: geeft het resultaat van de eerste overeenkomende regel en het resultaat van de regel direct eronder.

## **De beslissingsboom testen**

**Overzicht:**
De beslissingsboom-ontwerper bevat een testfunctie om de logica van de geconfigureerde regels te valideren. Met deze functie kunnen gebruikers de beslissingsboom testen door specifieke invoerwaarden voor de geselecteerde velden op te geven.

**Stappen om de testfunctie te gebruiken:**

1.  **Zoek de testknop:**

    * Zoek in de beslissingsboom-ontwerper de knop **Test**.

    <figure><img src="../../../.gitbook/assets/decision_tree_test_button.png" alt="Beslissingsboom Testknop" width="563"><figcaption></figcaption></figure>
2.  **Open de test-pop-up:**

    * Klik op de knop **Test**.
    * Er verschijnt een pop-upvenster met invoervelden die overeenkomen met de criteria die in de beslissingsboom worden gebruikt.

    <figure><img src="../../../.gitbook/assets/decision_tree_test_popup.png" alt="Beslissingsboom Test-pop-up" width="421"><figcaption></figcaption></figure>
3. **Geef invoerwaarden op:**
   *   Voer waarden in de invoervelden in om een realistisch scenario te simuleren.

       <figure><img src="../../../.gitbook/assets/decision_tree_test_input.png" alt="Beslissingsboom Testinvoer" width="428"><figcaption></figcaption></figure>
4.  **Evalueer de resultaten:**

    * Nadat u de invoer hebt ingevoerd, verwerkt de boom deze op basis van het gekozen beleid.
    * Het systeem markeert de regel(s) die overeenkomen met de opgegeven invoer.

    <figure><img src="../../../.gitbook/assets/decision_tree_test_result.png" alt="Beslissingsboom Testresultaat" width="563"><figcaption></figcaption></figure>
5. **Bekijk feedback bij geen overeenkomst:**
   * Als er geen regel wordt gemarkeerd, toont het systeem feedback met uitleg waarom geen enkele regel overeenkwam.
   * Gebruik deze feedback om de invoer aan te passen of de configuratie van de boom te controleren op mogelijke problemen.

## Exporteren en opslaan

* **Save**: Slaat de huidige configuratie van de beslissingsboom op.
* **Export**: Hiermee kunt u de configuratie van de beslissingsboom exporteren, die vervolgens in een andere omgeving kan worden geïmporteerd of voor back-updoeleinden kan worden gebruikt.

## Toepassingsscenario's

* **Goedkeuringsworkflows** — routeer facturen naar verschillende goedkeurders op basis van bedragdrempels (bijvoorbeeld bedragen boven 10.000 vereisen goedkeuring door een manager).
* **Validatieregels** — valideer veldwaarden automatisch en markeer documenten die niet voldoen aan de geconfigureerde criteria.
* **Sequentiële toewijzing** — wijs documenten in een specifieke volgorde toe aan gebruikers op basis van voorwaarden.
