# Stappen en kant-en-klare blokken

Deze pagina legt uit hoe je een sjabloon in de editor bouwt ([Sjablonen](templates.md)): de stappengroepen, de
**Advanced**-instellingen van een stap, de kant-en-klare blokken en hoe een test waarden van de ene stap aan de volgende doorgeeft.

## Een stap toevoegen

In de sjablooneditor kies je **+ Add step**. Het menu **What should happen next?** toont de stappen. De vijf
basilstappen zijn **Open page**, **Click**, **Enter something**, **Wait until something is visible** en **Check**.
Vier **groepen** bevatten de meer gespecialiseerde stappen. Kies een groep om de stappen te zien:

| Groep | Stappen |
|---|---|
| **Table** | **Check table row**, **Click table row**, **Check count**. Voor lijsten zoals de documentenlijst op het dashboard. |
| **Page** | **Check page address**, **Reload page** (zie [Herladen en hervatten](reload-and-resume.md)), **Hover over element**. |
| **Document** | **Wait for document status**: wacht tot een document een status bereikt, bijvoorbeeld *Ready for validation*. |
| **Values** | **Remember value**: bewaart een tekst van de pagina voor latere stappen. |

**Ready-made blocks** voegen meerdere stappen tegelijk toe (zie hieronder). **More …** biedt verdere stappen: een optie kiezen, een bestand uploaden, een toets indrukken,
een schakelaar omzetten en een schermafbeelding maken (schermafbeeldingsstappen worden overgeslagen door de runner in de browser).

<figure><img src="../../../../.gitbook/assets/testing-22-step-groups.png" alt="Add step menu with the groups Table, Page, Document and Values; the group Page is open"><figcaption><p>Add step-menu met de groepen Table, Page, Document en Values; de groep Page is open</p></figcaption></figure>

Om een stap op een element van de pagina te richten, selecteer je het in de lijst of gebruik je **Pick in app**
([Een element in de app kiezen](pick-in-app.md)).

## Geavanceerde instellingen van een stap

Elke stap heeft een regel **Advanced**. Selecteer die om de instellingen van die stap te openen. De ingeklapte regel toont wat je
hebt gewijzigd, bijvoorbeeld *Advanced · 120 s* of *Advanced · Cleanup*.

| Instelling | Betekenis |
|---|---|
| **Time limit (seconds)** | Hoe lang de stap mag duren, tot 120 seconden. Laat het leeg voor de standaard van 30 seconden. Stappen die op een document wachten hebben hun eigen, langere limiet. |
| **Retries** | Hoe vaak DocBits de stap herhaalt als deze mislukt (0 tot 3). |
| **Optional step (failure does not fail the test)** | Als de stap mislukt, toont het logboek hem als overgeslagen met de fout, en de test gaat verder. |
| **Continue on failure** | Alleen bij **Check**-stappen: de test gaat verder na een mislukte controle en mislukt aan het einde. Anders dan bij een optionele stap blijft de fout zichtbaar als afwijking van de run. |
| **Section** | **Prepare**, **Check** of **Cleanup**. **Check** is de standaard. |

**Prepare**-stappen zetten de test op. **Check**-stappen zijn de test zelf. **Cleanup**-stappen verwijderen wat de test heeft
achtergelaten, bijvoorbeeld een document dat hij heeft geüpload. **Opruimstappen worden ook uitgevoerd als de test mislukt** of een time-out krijgt, en
een mislukte opruimstap verandert nooit het resultaat van de test. Ze moeten de laatste stappen van het sjabloon zijn; de editor meldt een fout als er een
normale stap na een opruimstap volgt. Ze worden niet uitgevoerd als je de test stopt of het tabblad sluit.
Een sjabloon met opruimstappen wordt opgeslagen als schema 1.3 (zie [Voor ontwikkelaars](for-developers.md)).

<figure><img src="../../../../.gitbook/assets/testing-27-advanced-step.png" alt="Advanced settings of a step: time limit, retries, optional step and section, with Cleanup selected"><figcaption><p>Advanced-instellingen van een stap: tijdslimiet, herhalingen, optionele stap en sectie, met Cleanup geselecteerd</p></figcaption></figure>

**Continue on failure** wordt alleen aangeboden bij **Check**-stappen, bijvoorbeeld **Check field**. Daarmee stopt een mislukte
controle noch de test noch het volgende bestand van een regressiesjabloon: het logboek legt de mislukte waarde vast en
de test eindigt als mislukt. Laat het uit als een mislukte controle de test bij die stap moet stoppen.

<figure><img src="../../../../.gitbook/assets/testing-37-advanced-continue.png" alt="Advanced settings of a Wait for document status step: time limit 600 seconds, Optional step and Continue on failure, Section Check"><figcaption><p>Advanced-instellingen van een <strong>Wait for document status</strong>-stap met <strong>Continue on failure</strong>.</p></figcaption></figure>

## Kant-en-klare blokken

Kies **+ Add step**, dan **Ready-made blocks**. Een blok voegt de stappen van een veelvoorkomende reeks toe samen met de
parameters die het nodig heeft. Je kunt elke stap achteraf wijzigen.

| Blok | Wat het toevoegt |
|---|---|
| **Upload a document** | Opent het dashboard, opent het uploaddialoogvenster, selecteert het testbestand en bevestigt. |
| **Check a document field** | Opent een document en vergelijkt een veld met een verwachte waarde. |
| **Check export status** | Opent een document en vergelijkt de status. |
| **Upload document and wait until processed** | Uploadt het testbestand, onthoudt het nieuwe document en wacht op de status. |
| **Find row in table** | Controleert dat een rij van de dashboardlijst met een gegeven factuurnummer bestaat en opent die. |
| **Remember value** | Onthoudt een tekst van de pagina voor latere stappen. |

<figure><img src="../../../../.gitbook/assets/testing-23-ready-made-blocks.png" alt="Ready-made blocks in the Add step menu"><figcaption><p>Ready-made blocks in het Add step-menu</p></figcaption></figure>

### Upload document and wait until processed

Gebruik dit blok als een latere stap het document nodig heeft dat de test zojuist heeft geüpload. Het herkent het nieuwe document
zelf, niet aan de bovenste rij van de lijst, zodat een ouder document nooit per ongeluk wordt gekozen. Daarna leest het
`document_id` uit **Field value → Validation header**, onthoudt het voor de statuscontrole en wacht tot het
document de verwachte status bereikt (standaard *Ready for validation*, tot 10 minuten; het stopt onmiddellijk als het
document de status *Error* krijgt).
Het voegt de invoerwaarden **fixture** (het testbestand) en **expected_status** toe, en verhoogt de tijdsduur van de hele test tot minstens 15 minuten.

<figure><img src="../../../../.gitbook/assets/testing-upload-and-wait-validation-header-20261106.png" alt="Steps of the block Upload document and wait until processed, with document_id read from the validation header"><figcaption><p>Stappen van het blok Upload document and wait until processed</p></figcaption></figure>

{% hint style="info" %}
**Waar uploads heen gaan:** als je organisatie sub-organisaties heeft en het dashboard ze allemaal toont, vraagt het upload-
dialoogvenster normaal naar welke sub-organisatie het document hoort. Een test kan die vraag niet beantwoorden. Terwijl een
test in het tabblad loopt, gaat de upload naar de **eerste sub-organisatie die het dialoogvenster aanbiedt**, zonder te vragen.
Buiten een test verandert er niets. Om in een bepaalde sub-organisatie te uploaden, start je de test vanuit de weergave van die
sub-organisatie.
{% endhint %}

### Find row in table

Het blok controleert dat de dashboardlijst een rij heeft met het gegeven factuurnummer (de invoerwaarde **row_value**)
en opent die. Om op een andere kolom te zoeken, wijzig je de kolom en de waarde in de stap. Beide stappen horen bij de
**Table**-groep; **Check count** telt rijen of een ander element.

## Een waarde onthouden en later gebruiken

Een test heeft vaak een waarde nodig die alleen bestaat terwijl hij loopt, bijvoorbeeld de ID van een document dat hij zojuist heeft geüpload.

1. Voeg **Remember value** toe (groep **Values**). Kies waar de waarde vandaan komt: een tekst van de pagina, het pagina-
   adres (een deel van het pad of een queryparameter) of een cel van een tabelrij. Voer een naam in onder **Remember as**,
   bijvoorbeeld `document_id`. Zet **Treat as secret (never shown)** aan voor waarden die nergens mogen verschijnen.
2. Kies in een latere stap de onthouden waarde in plaats van er een te typen. De stap toont een chip zoals
   *document_id · remembered*. In de sjabloon-JSON staat het als `{{vars.document_id}}`.

Er zijn twee soorten waarden die je in een stap kunt gebruiken:

| Soort | Geschreven als | Komt uit | Voorbeeld |
|---|---|---|---|
| **Input** | `{{params.name}}` | De opgeslagen [invoer](inputs.md): die is hetzelfde voor elke run van die invoer. Maak hem aan met de parameterknop naast een waarde. | *fixture · changes per run* |
| **Remembered value** | `{{vars.name}}` | Een eerdere **Remember value**-stap van dezelfde run. | *document_id · remembered* |

<figure><img src="../../../../.gitbook/assets/testing-25-remember-and-wait.png" alt="Remember value stores the document ID; the next step waits for that document"><figcaption><p>Remember value slaat de document-ID op; de volgende stap wacht op dat document</p></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/testing-26-input-value.png" alt="A step that uses the input value fixture"><figcaption><p>Een stap die de invoerwaarde fixture gebruikt</p></figcaption></figure>

Een onthouden waarde bestaat alleen voor de huidige run en wordt nooit in het sjabloon of het logboek opgeslagen. Onthouden
waarden overleven een [pagina herladen](reload-and-resume.md) binnen de test, tenzij ze als geheim zijn gemarkeerd.
