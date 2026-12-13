# Wijzigingen opslaan en toepassen

Wijzigingen in de Lay-Outbouwer zijn pas live wanneer u ze opslaat. Bij het opslaan wordt de lay-out voor het documenttype bewaard, zodat nieuwe documenten hem gebruiken.

## Uw wijzigingen opslaan

Nadat u de lay-out hebt bewerkt, selecteert u **Opslaan** in de kopbalk rechtsboven, of drukt u op **Ctrl+S** (**Cmd+S** op een Mac).

<figure><img src="../../../../../.gitbook/assets/layout-builder-header-saved-20261207-nl.png" alt="Lay-Outbouwer met links de lay-outnaam, Documenttype en Indelingstype en rechts de pictogrammen Auto generate template, Ongedaan maken, Opnieuw, JSON bewerken, JSON kopiëren en Indelingsinstellingen en de grijze knop Opslaan"><figcaption><p>De kopbalk van de Lay-Outbouwer zonder wijzigingen: <strong>Opslaan</strong> is grijs.</p></figcaption></figure>

Terwijl u werkt, toont de kopbalk de status van uw wijzigingen:

- **Opslaan** is grijs zolang de lay-out ongewijzigd is — er valt niets op te slaan.
- **Niet-opgeslagen wijzigingen** verschijnt zodra u de lay-out wijzigt, ook als u hem hernoemt. **Opslaan** is dan beschikbaar.

<figure><img src="../../../../../.gitbook/assets/layout-builder-header-unsaved-20261207-nl.png" alt="Kopbalk van de Lay-Outbouwer met de aanduiding Niet-opgeslagen wijzigingen naast de pictogrammen en de actieve knop Opslaan"><figcaption><p>De aanduiding <strong>Niet-opgeslagen wijzigingen</strong> verschijnt zolang de lay-out nog niet is opgeslagen.</p></figcaption></figure>

Na een geslaagde opslag wordt de aanduiding vervangen door het tijdstip waarop de lay-out voor het laatst is opgeslagen.

Een lay-out **System default** kan niet worden gewijzigd. De kopbalk toont dan "This is a system default layout and cannot be edited." en heeft geen knop **Opslaan**. [Kloon](README.md) de lay-out op het tabblad **Layouts** en bewerk de kopie.

### De controle vóór het opslaan

Voordat een lay-out wordt opgeslagen, controleert DocBits hem. Als er iets niet klopt, toont een dialoog elk probleem en springt u met een selectie van een vermelding naar het element op het canvas:

- de lay-out heeft **geen naam** (elke lay-out heeft er een nodig — hernoem hem met het potlood naast de naam),
- een **veld wordt tweemaal gebruikt** in de lay-out,
- een **groep is leeg**,
- een veld in de lay-out **bestaat niet meer** in de [Fields-instellingen](../fields/configuring-field-properties-1.md) van het documenttype, bijvoorbeeld omdat het is hernoemd.

Voor het laatste geval biedt de dialoog **Remove missing fields** en **Remove missing fields (and save)**. Beide halen de betreffende elementen uit de lay-out; daarna kunt u het veld onder zijn nieuwe naam opnieuw plaatsen. Los de andere problemen op het canvas op en selecteer opnieuw **Opslaan**. Lay-outs waarin een veldnaam tweemaal voorkomt, worden ook geweigerd, met een melding die het veld noemt.

### Weggaan met niet-opgeslagen wijzigingen

Als u de Lay-Outbouwer met niet-opgeslagen wijzigingen probeert te verlaten, vraagt DocBits **Discard changes?**. Selecteer **Cancel** om te blijven en op te slaan, of **OK** om weg te gaan zonder op te slaan. Dezelfde vraag verschijnt wanneer u van documenttype, van lay-outtype of, in de op herkomst gebaseerde builder, van herkomst wisselt. Sluit u het browsertabblad, dan waarschuwt de browser zelf.

<figure><img src="../../../../../.gitbook/assets/layout-builder-save-leave-prompt-en.png" alt="Dialoogvenster dat vraagt om het verlaten van de Lay-Outbouwer met niet-opgeslagen wijzigingen te bevestigen"><figcaption><em>Afbeelding · Engels</em> — Bevestiging bij het weggaan met niet-opgeslagen wijzigingen.</figcaption></figure>

## Overige acties in de kopbalk

De overige lay-outacties zijn afzonderlijke pictogramknoppen naast **Opslaan**; houd de aanwijzer boven een pictogram om de naam ervan te zien:

- **Undo** en **Redo** — stap terug en vooruit door uw bewerkingen in de builder. **Ctrl+Z** maakt ongedaan, **Ctrl+Shift+Z** (of **Ctrl+Y**) voert opnieuw uit; gebruik op een Mac **Cmd** in plaats van **Ctrl**. In een tekstveld geldt het eigen ongedaan maken van de browser.
- **Edit JSON** (bij een alleen-lezen lay-out: **View JSON**) — toon of bewerk de ruwe lay-outdefinitie als JSON. Gebruik het alleen als u het lay-outformaat kent.
- **Copy JSON** — kopieer de lay-outdefinitie naar het klembord.
- **Indelingsinstellingen** — open de algemene instellingen van de lay-out, zie hieronder.
- **Auto generate template** — bouw automatisch een lay-out op uit de velden van het documenttype. Alleen beschikbaar bij Field Validation-lay-outs.
- **Apply Default layout to Origins** en **Use default template** — worden alleen getoond wanneer **Manage Layouts** voor het documenttype is uitgeschakeld (de op herkomst gebaseerde builder, zie [Origin Layouts](../../../../setup/document-types/origin-layouts.md)). **Apply Default layout to Origins** kopieert de standaardlay-out naar de lay-outs van de herkomsten die u selecteert; **Use default template** zet de huidige lay-out terug naar de standaardlay-out nadat u hebt bevestigd. Beide vervangen de indeling die u ziet, dus controleer eerst het documenttype en de lay-out, of kloon de lay-out vooraf.

{% hint style="warning" %}
**Auto generate template** en **Use default template** vervangen de indeling in de builder. Controleer het resultaat voordat u **Opslaan** selecteert.
{% endhint %}

### Indelingsinstellingen

**Indelingsinstellingen** opent een klein dialoogvenster met selectievakjes voor de hele lay-out:

<figure><img src="../../../../../.gitbook/assets/layout-builder-settings-dialog-20261207-nl.png" alt="Dialoog Indelingsinstellingen met de vier selectievakjes Tabbladindex weergeven, Tabbladindex automatisch genereren, Extractie uitschakelen en Validatie tijdsbestedingsteller"><figcaption><p>Het dialoogvenster <strong>Indelingsinstellingen</strong>.</p></figcaption></figure>

- **Tabbladindex weergeven** — toont het tabvolgnummer bij de velden in de builder, zodat u de tabvolgorde kunt controleren. Het is een hulpmiddel bij het bewerken.
- **Tabbladindex automatisch genereren** — tabvolgnummers worden automatisch en in oplopende volgorde aan de invoervelden toegekend.
- **Extractie uitschakelen** — verbergt het grijze extractiebevestigingsvak op het validatiescherm.
- **Validatie tijdsbestedingsteller** — toont een teller voor de bestede tijd in de validatieweergave.

Vergeet niet **Opslaan** te selecteren nadat u een instelling hebt gewijzigd.

## De wijzigingen toepassen

Een lay-out wordt niet op een document gekopieerd. DocBits kiest de lay-out voor een document telkens wanneer het document wordt geopend, en opnieuw nadat het is opgeslagen, door de [selectieregels](layout-selection-rules.md) te toetsen aan de actuele waarden van het document:

- Eenmaal opgeslagen wordt de bijgewerkte lay-out gebruikt door elk document dat de regels eraan toewijzen, zowel nieuwe als reeds verwerkte.
- Om te wijzigen welke lay-out een document krijgt, wijzigt u de selectieregels, niet de lay-out.

## De wijzigingen testen

Open na het opslaan een document van dat documenttype en controleer of de velden en groepen verschijnen zoals bedoeld. Ontbreekt er iets, ga dan terug naar de Lay-Outbouwer, pas de lay-out aan en sla opnieuw op.
