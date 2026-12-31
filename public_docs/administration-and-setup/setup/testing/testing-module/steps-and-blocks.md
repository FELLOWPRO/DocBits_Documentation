# Stappen en kant-en-klare blokken

Deze pagina legt uit hoe je een sjabloon in de editor bouwt ([Sjablonen](templates.md)): de stappengroepen, de
geavanceerde instellingen van een stap, de kant-en-klare blokken en hoe een test waarden van de ene stap aan de volgende doorgeeft.

## Een stap toevoegen

In de sjablooneditor kies je **+ Stap toevoegen**. Het menu **Wat moet er vervolgens gebeuren?** toont de stappen. De vijf
basisstappen zijn **Open pagina**, **Klik**, **Voer iets in**, **Wacht tot er iets zichtbaar is** en **Controleren**.
Vier **groepen** bevatten de meer gespecialiseerde stappen. Kies een groep om de stappen te zien:

| Groep | Stappen |
|---|---|
| **Tabel** | **Controleer tabelrij**, **Klik op tabelrij**, **Controleer aantal**. Voor lijsten zoals de documentenlijst op het dashboard. |
| **Pagina** | **Controleer paginaadres**, **Laad pagina opnieuw** (zie [Herladen en hervatten](reload-and-resume.md)), **Beweeg over element**. |
| **Document** | **Wacht op documentstatus**: wacht tot een document een status bereikt, bijvoorbeeld *Klaar voor validatie*. |
| **Waarden** | **Onthoud waarde**: bewaart een tekst van de pagina voor latere stappen. |

**Kant-en-klare blokken** voegen meerdere stappen tegelijk toe (zie hieronder). **Meer …** biedt verdere stappen: een optie kiezen, een bestand uploaden, een toets indrukken,
een schakelaar omzetten en een schermafbeelding maken (schermafbeeldingsstappen worden overgeslagen door de runner in de browser).

<figure><img src="../../../../.gitbook/assets/testing-22-step-groups-nl.png" alt="Menu voor een nieuwe stap met de groep Pagina open"><figcaption><p>In de groep Pagina kun je het paginaadres controleren, de pagina opnieuw laden of de muisaanwijzer over een element bewegen.</p></figcaption></figure>

Om een stap op een element van de pagina te richten, selecteer je het in de lijst of gebruik je **Pick in app**
([Een element in de app kiezen](pick-in-app.md)).

## Geavanceerde instellingen van een stap

Elke stap heeft een regel **Geavanceerd**. Selecteer die om de instellingen van die stap te openen. De ingeklapte regel toont wat je
hebt gewijzigd, bijvoorbeeld *Geavanceerd · 120 s* of *Geavanceerd · Opruimen*.

| Instelling | Betekenis |
|---|---|
| **Tijdslimiet (seconden)** | Hoe lang de stap mag duren, tot 120 seconden. Laat het leeg voor de standaard van 30 seconden. Stappen die op een document wachten hebben hun eigen, langere limiet. |
| **Nieuwe pogingen** | Hoe vaak DocBits de stap herhaalt als deze mislukt (0 tot 3). |
| **Optionele stap (een fout laat de test niet mislukken)** | Als de stap mislukt, toont het logboek hem als overgeslagen met de fout, en de test gaat verder. |
| **Continue on failure** | Alleen bij controlestappen: de test gaat verder na een mislukte controle en mislukt aan het einde. Anders dan bij een optionele stap blijft de fout zichtbaar als afwijking van de run. |
| **Sectie** | **Voorbereiding**, **Controle** of **Opruimen**. **Controle** is de standaard. |

Voorbereidingsstappen zetten de test op. controlestappen zijn de test zelf. Opruimstappen verwijderen wat de test heeft
achtergelaten, bijvoorbeeld een document dat hij heeft geüpload. **Opruimstappen worden ook uitgevoerd als de test mislukt** of een time-out krijgt, en
een mislukte opruimstap verandert nooit het resultaat van de test. Ze moeten de laatste stappen van het sjabloon zijn; de editor meldt een fout als er een
normale stap na een opruimstap volgt. Ze worden niet uitgevoerd als je de test stopt of het tabblad sluit.
Een sjabloon met opruimstappen wordt opgeslagen als schema 1.3 (zie [Voor ontwikkelaars](for-developers.md)).

<figure><img src="../../../../.gitbook/assets/testing-27-advanced-step-nl.png" alt="Geavanceerde instellingen van een stap met Opruimen als sectie"><figcaption><p>DocBits voert de opruimstappen ook uit als de test mislukt.</p></figcaption></figure>

**Continue on failure** wordt alleen aangeboden bij controlestappen, bijvoorbeeld **Check field**. Daarmee stopt een mislukte
controle noch de test noch het volgende bestand van een regressiesjabloon: het logboek legt de mislukte waarde vast en
de test eindigt als mislukt. Laat het uit als een mislukte controle de test bij die stap moet stoppen.

<figure><img src="../../../../.gitbook/assets/testing-37-advanced-continue.png" alt="Geavanceerde instellingen voor het wachten op de documentstatus met een tijdslimiet van 600 seconden"><figcaption><p>De Engelse weergave toont de optie <strong>Continue on failure</strong> om de test na een fout voort te zetten.</p></figcaption></figure>

## Kant-en-klare blokken

Kies **+ Stap toevoegen**, dan **Kant-en-klare blokken**. Een blok voegt de stappen van een veelvoorkomende reeks toe samen met de
parameters die het nodig heeft. Je kunt elke stap achteraf wijzigen.

| Blok | Wat het toevoegt |
|---|---|
| **Een document uploaden** | Opent het dashboard, opent het uploaddialoogvenster, selecteert het testbestand en bevestigt. |
| **Controleer een documentveld** | Opent een document en vergelijkt een veld met een verwachte waarde. |
| **Controleer de exportstatus** | Opent een document en vergelijkt de status. |
| **Document uploaden en wachten tot het is verwerkt** | Uploadt het testbestand, onthoudt het nieuwe document en wacht op de status. |
| **Rij in tabel zoeken** | Controleert dat een rij van de dashboardlijst met een gegeven factuurnummer bestaat en opent die. |
| **Waarde onthouden** | Onthoudt een tekst van de pagina voor latere stappen. |

<figure><img src="../../../../.gitbook/assets/testing-23-ready-made-blocks-nl.png" alt="Menu met kant-en-klare blokken om een test uit te breiden"><figcaption><p>Een blok voegt meerdere stappen tegelijk toe. Zo kun je met één blok een document uploaden en op de verwerking wachten.</p></figcaption></figure>

### Upload document and wait until processed

Gebruik dit blok als een latere stap het document nodig heeft dat de test zojuist heeft geüpload. Het herkent het nieuwe document
zelf, niet aan de bovenste rij van de lijst, zodat een ouder document nooit per ongeluk wordt gekozen. Daarna leest het
`document_id` uit **Field value → Validation header**, onthoudt het voor de statuscontrole en wacht tot het
document de verwachte status bereikt (standaard *Klaar voor validatie*, tot 10 minuten; het stopt onmiddellijk als het
document de status *Fout* krijgt).
Het voegt de invoerwaarden **fixture** (het testbestand) en **expected_status** toe, en verhoogt de tijdsduur van de hele test tot minstens 15 minuten.

<figure><img src="../../../../.gitbook/assets/testing-upload-and-wait-validation-header-20261106.png" alt="Het uploadblok leest document_id uit de koptekst van het validatiescherm"><figcaption><p>De Engelse weergave toont de stappen voor het uploaden en verwerken van een document.</p></figcaption></figure>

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
**Tabel**-groep; **Controleer aantal** telt rijen of een ander element.

## Een waarde onthouden en later gebruiken

Een test heeft vaak een waarde nodig die alleen bestaat terwijl hij loopt, bijvoorbeeld de ID van een document dat hij zojuist heeft geüpload.

1. Voeg **Onthoud waarde** toe (groep **Waarden**). Kies waar de waarde vandaan komt: een tekst van de pagina, het pagina-
   adres (een deel van het pad of een queryparameter) of een cel van een tabelrij. Voer een naam in onder **Onthouden als**,
   bijvoorbeeld `document_id`. Zet **Behandelen als geheim (nooit getoond)** aan voor waarden die nergens mogen verschijnen.
2. Kies in een latere stap de onthouden waarde in plaats van er een te typen. De stap toont een chip zoals
   *document_id · onthouden*. In de sjabloon-JSON staat het als `{{vars.document_id}}`.

Er zijn twee soorten waarden die je in een stap kunt gebruiken:

| Soort | Geschreven als | Komt uit | Voorbeeld |
|---|---|---|---|
| **Invoer** | `{{params.name}}` | De opgeslagen [invoer](inputs.md): die is hetzelfde voor elke run van die invoer. Maak hem aan met de parameterknop naast een waarde. | *fixture · verandert per run* |
| **Onthouden waarde** | `{{vars.name}}` | Een eerdere **Onthoud waarde**-stap van dezelfde run. | *document_id · onthouden* |

<figure><img src="../../../../.gitbook/assets/testing-25-remember-and-wait-nl.png" alt="Twee stappen die de document-ID onthouden en de documentstatus controleren"><figcaption><p>De eerste stap bewaart de ID als document_id. De volgende stap wacht tot datzelfde document de status Klaar voor validatie heeft.</p></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/testing-26-input-value-nl.png" alt="Uploadstap die het testbestand uit de parameter fixture haalt"><figcaption><p>Met fixture kun je voor elke uitvoering een ander bestand kiezen zonder de stap aan te passen.</p></figcaption></figure>

Een onthouden waarde bestaat alleen voor de huidige run en wordt nooit in het sjabloon of het logboek opgeslagen. Onthouden
waarden overleven een [pagina herladen](reload-and-resume.md) binnen de test, tenzij ze als geheim zijn gemarkeerd.
