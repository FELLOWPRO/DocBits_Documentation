# Kolommen en correcties

[AI Table](README.md) · [Structured Output voor tabellen](structured-output.md)

## Een kolom wijzigen

### De juiste kolom kiezen (herkoppelen)

Gebruik dit wanneer een waarde in de verkeerde kolom staat, bijvoorbeeld wanneer het nettobedrag in *Totaalbedrag* staat of *Hoeveelheid* leeg is, terwijl de factuur de waarde wel heeft.

1. Klik op de **kolomnaam** in de kop.
2. Kies de geconfigureerde tabelkolom waartoe de waarden werkelijk behoren.

<figure><img src="../../../.gitbook/assets/ai-table-map-column-nl.png" alt="De lijst met kolomnamen, geopend boven de kolom Beschrijving"><figcaption><p>Klik op de kolomnaam en kies de kolom die het moet zijn. Scrol door de lijst om elke geconfigureerde tabelkolom te zien.</p></figcaption></figure>

DocBits maakt de tabel direct opnieuw op, alleen voor dit document. Als de gekozen kolom al door een andere kolom wordt gebruikt, waarschuwt een dialoogvenster *"…" opnieuw toewijzen?* dat de andere kolom niet meer gekoppeld zal zijn. Bevestig om door te gaan; de andere kolom toont dan het foutpictogram *Selecteer een kolom om in kaart te brengen uit de vervolgkeuzelijst*, zodat u ook daarvoor een kolom kunt kiezen.

### Het menu met drie puntjes

<figure><img src="../../../.gitbook/assets/ai-table-column-menu-nl.png" alt="Menu met drie puntjes met Kolom verwijderen en Extract From"><figcaption><p>Het menu met drie puntjes van een kolom, hier Beschrijving. Het opent naar links, onder de drie puntjes van die kolom.</p></figcaption></figure>

| Optie | Wat het doet |
| --- | --- |
| **Kolom verwijderen** | Verbergt de kolom. Een bevestiging meldt *Wijzigingen worden verwijderd*; kies **Klaar**. De tabel wordt zonder de kolom opnieuw opgebouwd. Gebruik **Tabelkolom herstellen** in de werkbalk onderaan om verborgen kolommen terug te halen. |
| **Kolom uitschakelen** | Voor een kolom die u zelf hebt toegevoegd: verbergt deze zonder de AI opnieuw uit te voeren. |
| **Bedrag opmaak** | Alleen voor bedragkolommen. Kies hoe getallen worden gelezen (decimaal- en duizendtalscheidingsteken). **Auto** laat DocBits beslissen. |
| **Extract From** | Vertelt de AI de waarde te nemen uit de regel **Above** (boven) of **Below** (onder) het kolomlabel. Laat het leeg als de waarde op de normale plek staat. |

### Werkbalk onderaan

<figure><img src="../../../.gitbook/assets/ai-table-footer-toolbar-nl.png" alt="Pictogrammen van de werkbalk onderaan voor de tabel"><figcaption><p>De tabelpictogrammen onderaan het validatiescherm, van links naar rechts.</p></figcaption></figure>

| Pictogram (tooltip) | Wat het doet |
| --- | --- |
| **Ga naar tabel-extractieweergave** | Opent de klassieke tabeltraining. Als het document een AI-tabel heeft, waarschuwt DocBits: *De tabel is al door AI geëxtraheerd. Wilt u de tabel handmatig trainen? Zodra u de regels opslaat, worden deze eerst gebruikt en extraheert AI de tabel alleen als de regels geen rijen vinden. Opgeslagen tabelregels zijn van toepassing op alle documenten van dit documenttype in uw organisatie die door DocBits als dezelfde lay-out worden herkend, zelfs als ze van andere leveranciers afkomstig zijn.* |
| **Lege toegewezen kolommen toevoegen** | Opent **Kolommeninstellingen** om geconfigureerde kolommen toe te voegen die de AI niet heeft gevuld, zodat u de waarden met de hand kunt invoeren. |
| **Niet-toegewezen kolommen weergeven** / **Niet-toegewezen kolommen verbergen** | Toont of verbergt de kolommen die de AI heeft teruggegeven en die niet aan een geconfigureerde kolom zijn gekoppeld. Standaard zijn ze verborgen. De keuze wordt met het document opgeslagen. Zolang deze kolommen zichtbaar zijn, kan een niet-toegewezen kolom met waarden het document tegenhouden. Wijs de kolom toe, verberg de niet-toegewezen kolommen weer of gebruik **Negeer tabelvalidatie**. Lege kolommen en kolommen die u hebt verwijderd, blokkeren niet. |
| **Bloktabelextractie voor deze leverancier** | Schakelt de tabelextractie uit voor deze indeling, niet voor de naam van de leverancier. De blokkering geldt voor alle documenten van hetzelfde documenttype in uw organisatie die DocBits aan deze indeling toewijst, ook voor documenten van andere leveranciers. |
| **Tabel verwijderen** | Wist de tabel in de editor. |
| **Nieuwe tabelkolom toevoegen** | Voegt een eigen kolom toe. Alleen voor beheerders. |
| **Nieuwe tabelrij toevoegen** | Voegt een lege rij toe. |
| **Negeer tabelvalidatie** | Negeert de tabelvalidatie voor dit document. |
| **Tabelkolom herstellen** | Haalt elke kolom terug die u hebt verwijderd. |

<figure><img src="../../../.gitbook/assets/ai-table-columns-settings-nl.png" alt="Dialoogvenster Kolommeninstellingen met twee lijsten"><figcaption><p>Kolommeninstellingen: verplaats kolommen met de pijlknoppen van <em>Beschikbare kolommen</em> naar <em>Kolommen in tabel</em> en kies daarna <strong>Klaar</strong>.</p></figcaption></figure>

**Hoe controleer ik een verschoven kolom?** · [Documentcontrole](../../../practice/50-cases.md#set-2)
