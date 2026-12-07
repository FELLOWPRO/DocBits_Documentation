# Transformatieregels: uitgewerkte voorbeelden

Deze pagina vult [Transformatieregels](README.md) aan. Het overzicht legt uit wat regels zijn, hoe u ze aanmaakt en wanneer ze lopen. Hier vindt u stap voor stap wat elke transformatie met een concrete waarde doet, welke tegenvoorbeelden u moet testen en waar een resultaat u kan verrassen. Negen korte video's doorlopen dezelfde onderwerpen in de editor.

**Een voorbeeld is slechts een eerste controle.** Het bewijst niet dat een document correct is opgeslagen, dat een inkooporder is gematcht of dat een ERP een export heeft ontvangen. Test altijd ook het opgeslagen resultaat, met een passende waarde, een niet-passende waarde, een lege waarde en een al verwerkte waarde.

## Een regel veilig testen

1. Definieer het resultaat dat u nodig hebt, het doelveld en het formaat dat uw doelsysteem verwacht.
2. Bouw de regel in de live preview en controleer elke tussenwaarde.
3. Sla de regel op, open hem opnieuw en controleer bron, doel, voorwaarden en stappen.
4. Test op een kopie van een document of op een documenttype dat niet in productie wordt gebruikt. Sla het document op, laad het opnieuw en vergelijk de opgeslagen waarde met de weergegeven waarde. Controleer bij tabellen ook het aantal rijen en de kolommen.
5. Sla opnieuw op. Waarden mogen niet blijven veranderen en rijen mogen zich niet vermenigvuldigen.
6. Hangt het proces ervan af, controleer dan de PO-match en de ontvangst door het ERP afzonderlijk. Een transformatielog bewijst geen van beide.

**Run only once per document** telt een regel pas als toegepast nadat hij daadwerkelijk is uitgevoerd; een doorgang waarin de voorwaarde niet klopt, verbruikt hem niet. Test zowel de bron als de pijplijn, want eenmalig uitvoeren beschermt niet tegen een verkeerde bron of een verkeerde stap.

<figure><img src="../../../../../.gitbook/assets/transformation-document-persisted-nl-20261028.png" alt="Een document na het opslaan: de oorspronkelijke waarde blijft in het bronveld staan en de getransformeerde waarde INV-4711 staat in het uitvoerveld"><figcaption><p>Na opslaan en opnieuw laden behoudt het bronveld de oorspronkelijke waarde en bevat het uitvoerveld de getransformeerde waarde.</p></figcaption></figure>

## Voorbeelden en tegenvoorbeelden per stap

De onderstaande invoer en resultaten zijn geverifieerd met de servertest van de regeleditor. Zo'n test wijzigt geen opgeslagen documenten.

### Change case, Trim en Sanitise

| Stap | Invoer | Resultaat | Let op |
| --- | --- | --- | --- |
| Change case: UPPERCASE | `inv-4711` | `INV-4711` | Een invoer die al in hoofdletters staat, blijft ongewijzigd. |
| Change case: lowercase | `INFO@BEISPIEL.DE` | `info@beispiel.de` | |
| Change case: Title Case | `acme gmbh` | `Acme Gmbh` | Afkortingen en eigennamen veranderen meer dan verwacht. |
| Change case: Capitalise first | `aCME GMBH` | `Acme gmbh` | De overige letters worden in kleine letters omgezet. |
| Trim, beide zijden | `··4711··` | `4711` | Spaties binnen een waarde blijven staan: `47 11` blijft `47 11`. |
| Trim, links, teken `0` | `004711` | `4711` | De tekens vormen een verzameling, geen voorvoegsel: `000` wordt leeg. |
| Sanitise: letters en cijfers behouden | `DE 123.456.789` | `DE123456789` | Leestekens kunnen betekenis dragen; verwijder ze alleen als het doelsysteem dat verwacht. |
| Sanitise: letters behouden | `DE-123` | `DE` | |
| Sanitise: cijfers behouden | `DE-123` | `123` | |
| Sanitise: letters, cijfers en spaties behouden | `ACME GmbH!` | `ACME GmbH` | |
| Sanitise: opgegeven tekens verwijderen | `ab-12/3.` | `ab123` | De invoer is een tekenklasse; zet een koppelteken aan het einde van de klasse zodat het letterlijk blijft, bijvoorbeeld `.-`. |

`·` markeert één spatie. Voer in DocBits echte spaties in.

Video: Tekst opschonen

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/transformation-rules-02-text-cleaning-preview-admin/v1/nl.mp4" %}
Case, Trim en Sanitise met uitgewerkte voorbeelden en tegenvoorbeelden.
{% endembed %}

### Pad, Truncate, Prefix en Suffix

| Stap | Invoer | Resultaat | Let op |
| --- | --- | --- | --- |
| Pad: lengte 10, `0`, links | `4711` | `0000004711` | |
| Pad: lengte 10, `0`, links | `12345678901` | `12345678901` | Aanvullen verkort nooit een waarde. |
| Pad: lengte 6, `_`, rechts | `ABC` | `ABC___` | |
| Truncate: 10 | `ABCDEFGHIJKL` | `ABCDEFGHIJ` | Het afgesneden deel gaat verloren; verschillende referenties kunnen identiek worden. |
| Affix: voorvoegsel `INV-` toevoegen | `4711` | `INV-4711` | |
| Affix: voorvoegsel `INV-` toevoegen | `INV-4711` | `INV-4711` | Een exact voorvoegsel dat er al staat, wordt niet dubbel toegevoegd. |
| Affix: achtervoegsel `-DE` toevoegen | `4711` | `4711-DE` | |
| Affix: voorvoegsel `Art.-Nr. ` verwijderen | `Art.-Nr. 4711` | `4711` | Vergelijken is hoofdlettergevoelig: `ART.-NR. 4711` blijft ongewijzigd. |
| Affix: voorvoegsel `Art.-Nr. ` verwijderen | `Art.-Nr. Art.-Nr. 4711` | `Art.-Nr. 4711` | Per run wordt één voorkomen verwijderd, dus herhaald opslaan kan een waarde blijven inkorten. Test een tweede run. |
| Affix: achtervoegsel ` EUR` verwijderen | `123 EUR` | `123` | Werkt alleen aan het passende einde: `123 EUR netto` blijft ongewijzigd. |

Video: Pad, Truncate, Prefix en Suffix

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/transformation-rules-03-numbers-and-affixes-preview-admin/v1/nl.mp4" %}
Pad, Truncate, Prefix en Suffix met uitgewerkte voorbeelden en tegenvoorbeelden.
{% endembed %}

### Take a slice, Extract en Find & replace

Deze drie stappen moeten lezen uit een **ander veld** dan waarnaar ze schrijven. De editor vereist een aparte bron en **Run only once per document** heft deze eis niet op.

| Stap | Invoer | Resultaat | Let op |
| --- | --- | --- | --- |
| Take a slice: start 0, lengte 4 | `2026-10-28` | `2026` | Tellen begint bij 0; een waarde die korter is dan het stuk, blijft zoals ze is. |
| Take a slice: start 3, einde 7 | `DE-4711-X` | `4711` | De eindpositie is uitgesloten. |
| Take a slice: start -4 | `INV-4711` | `4711` | Negatieve posities tellen vanaf het einde. |
| Extract: patroon `PO[- ]?(\d+)`, groep 1 | `Order PO-45001234` | `45001234` | Groep 0 geeft de volledige treffer. |
| Extract: hetzelfde patroon | `Invoice 4711` | leeg | Geen treffer levert een lege waarde op; alleen de eerste treffer wordt gebruikt. |
| Find & replace: `\s+` door één spatie | `ACME····GmbH` | `ACME·GmbH` | Geen treffer laat de invoer ongewijzigd. |
| Find & replace: `-` door `/`, aantal 1 | `AB-CD-EF` | `AB/CD-EF` | Aantal 0 vervangt elke treffer. |

Video: Deelstukken en patronen

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/transformation-rules-04-substrings-and-patterns-preview-admin/v1/nl.mp4" %}
Knippen, Extract en Replace met uitgewerkte voorbeelden en tegenvoorbeelden.
{% endembed %}

### Waarden toewijzen (per tabelrij)

| Geval | Invoer | Resultaat | Let op |
| --- | --- | --- | --- |
| `STK → PCE`, hoofdletters negeren | `stk` | `PCE` | |
| `STK → PCE` | `PCE` | `PCE` | Een waarde die al genormaliseerd is, blijft ongewijzigd. |
| `STK → PCE`, geen terugvalwaarde | `BOX` | `BOX` | Bij een lege waarde voor "geen treffer" blijft de invoer behouden. |
| `STK → PCE`, terugvalwaarde `C62` | `BOX` | `C62` | Een terugvalwaarde overschrijft elke waarde zonder paar. |
| Voorvoegsel verwijderen, alfanumeriek behouden, UPPERCASE | `Art.-Nr. ab-12/3` | `AB123` | Gebruik dit alleen als uw inkooporders precies deze vorm gebruiken. |

Spaties worden niet automatisch getrimd; voeg indien nodig eerst **Trim** toe. Paren zoals `A → B` en `B → C` kunnen over twee runs heen van `A` een `C` maken. Test elke uitvoercode ook opnieuw als invoer.

Video: Waardetoewijzingen

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/transformation-rules-05-value-mapping-preview-admin/v1/nl.mp4" %}
Waardetoewijzingen en regels per tabelrij.
{% endembed %}

### Reformat date en Format number

| Stap | Invoer | Resultaat | Let op |
| --- | --- | --- | --- |
| Reformat date: `%d.%m.%Y` | `2026-10-28` | `28.10.2026` | De invoer moet in de opgeslagen vorm `YYYY-MM-DD` staan. |
| Reformat date: `%d.%m.%Y` | tekst zonder datum | ongewijzigd | Onleesbare tekst blijft ongewijzigd. |
| Format number: `de_DE`, 2 decimalen | `1234.5` | `1234,50` | Geen duizendtalscheidingsteken; dit is opmaak, geen conversie. |
| Format number: `en_US`, 2 decimalen | `1234.5` | `1234.50` | |

Bij een datumveld kan de opgeslagen waarde ISO blijven terwijl het weergegeven formaat wisselt. Controleer opgeslagen en weergegeven waarden afzonderlijk.

Video: Datums en getallen

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/transformation-rules-06-dates-and-numbers-preview-admin/v1/nl.mp4" %}
Datums en getallen correct opmaken.
{% endembed %}

### Kopiëren uit een ander veld, Fix value en Clear

| Stap | Invoer | Resultaat | Let op |
| --- | --- | --- | --- |
| Read from another field, Trim, UPPERCASE | `··po-4711··` | `PO-4711` | De bron blijft ongewijzigd: dit is een kopie met bewerking, geen verplaatsing. |
| Fix value `EUR` | `USD` | `EUR` | Overschrijft de bestaande waarde en is geen valutaconversie. Beperk het met een voorwaarde. |
| Fix value `EUR` | leeg | `EUR` | |
| Clear | `Altwert` | leeg | Maakt de waarde leeg; het veld en het document blijven bestaan. |

Om alleen lege doelen te vullen, voegt u de voorwaarde **target is empty** toe en gebruikt u **Fix value**. Een aparte stap "default" bestaat niet in het stappenmenu van de editor.

Video: Velden kopiëren, vaste waarden, Clear

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/transformation-rules-07-field-copy-and-defaults-preview-admin/v1/nl.mp4" %}
Velden overnemen, vaste waarden, Clear en standaardwaarden.
{% endembed %}

### Tabelrijen opnieuw opbouwen

**Clear all rows** verwijdert de rijen van de gekozen tabel; **Add a row** voegt een rij toe vóór de eerste of na de laatste rij, met voor elke kolom een vaste waarde of een headerveld. Dit is geen automatische sommering van bestaande regels.

* De volgorde telt. **Clear all rows** en daarna **Add a row** geeft de nieuwe rij. De omgekeerde volgorde verwijdert de zojuist toegevoegde rij.
* Zonder voorafgaande **Clear all rows** voegt elke opslag nog een rij toe.
* Het opnieuw opbouwen van regels kan rij-identiteiten wijzigen en een bestaande inkooporder-toewijzing verwijderen. Voor een factuur die bewust op het totaal wordt gematcht, hebt u bovendien een passende [PO-matchingregel](../more-settings/purchase-order/purchase-order-matching-rules.md) nodig.
* Een kolomregel loopt na de tabelregels en ruimt dus ook nieuw toegevoegde rijen op.
* Controleer na een tweede opslag opnieuw het aantal rijen, de kolomwaarden en de matchingstatus.

Video: Tabelrijen opnieuw opbouwen

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/transformation-rules-08-table-rows-preview-admin/v1/nl.mp4" %}
Tabelrijen opnieuw opbouwen met Clear all rows en Add a row.
{% endembed %}

### Routing, volgorde, stamgegevens en herhalingen

**Routing** schrijft de suborganisatie van het document, hetzij als vaste keuze, hetzij toegewezen vanuit een bronwaarde. Het verleent geen gebruikersrechten en neemt geen goedkeuringsbeslissingen. Gebruik alleen bestaande suborganisaties en test ook het omgekeerde geval.

Scopes lopen in de volgorde header field, routing, table rows, table column. Een opgeschoonde headerwaarde kan dus al door een routingregel worden gelezen. **Also run after master data lookup** voegt een doorgang vóór de PO-matching toe, zodat een regel waarden kan gebruiken die uit stamgegevens zijn ingevuld; de overige doorgangen verplaatst het niet. Samen met **Run only once per document** wacht de regel bij de eerste extractie op die doorgang. Controleer in het uitvoeringslogboek voorwaarde, resultaat en fase, en laad het document opnieuw om het opgeslagen effect te bevestigen.

<figure><img src="../../../../../.gitbook/assets/transformation-routing-phases-nl-20261028.png" alt="De regelopties Run only once per document en Also run after master data lookup in de editor voor transformatieregels"><figcaption><p>De opties voor eenmalige uitvoering en de extra doorgang na de stamgegevenslookup (niet-opgeslagen voorbeeld).</p></figcaption></figure>

Video: Routing en uitvoering

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/transformation-rules-09-routing-and-execution-preview-admin/v1/nl.mp4" %}
Routing, volgorde, stamgegevens en herhalingen.
{% endembed %}

### Basis en scopes

Video: Basis, scopes en veilig testen

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/transformation-rules-01-foundations-preview-admin/v1/nl.mp4" %}
Kies een scope, configureer bron en doel en controleer het resultaat.
{% endembed %}

## Grenzen

Transformatieregels voeren geen OCR opnieuw uit, rekenen eenheden of valuta's niet wiskundig om, aggregeren geen willekeurige tabelregels en voltooien geen ERP-boeking. Routing is beperkt tot de suborganisatie. Een voorbeeld, een opgeslagen waarde, een PO-match en een ERP-ontvangst zijn afzonderlijke controles.

## Trainingsdocument

{% file src="../../../../../.gitbook/assets/transformation-training-invoice-nl-20261028.pdf" %}
Trainingsfactuur downloaden
{% endfile %}

De fictieve factuur bevat twee regels, verschillende weergaven van eenheden en een inkooporderverwijzing in vrije tekst. Gebruik haar om de bovenstaande voorbeelden uit te proberen.
