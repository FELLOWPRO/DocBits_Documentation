# Scripts activeren en beheren

## Videohandleiding: scripts beheren

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/doc-config-manage-scripts/v4/nl.mp4" %}
De scripts van een documenttype beheren
{% endembed %}

De video toont de scriptlijst met filter en sortering, scripts in- en uitschakelen, kopiëren, de versiegeschiedenis en verwijderen met bevestiging.

Beheerders gebruiken **Scripts** om verwerkingsregels van een documenttype te beheren. Deze handleiding laat zien waar u scripts vindt, hoe u ze in- of uitschakelt en hoe u een gepubliceerd script veilig wijzigt.

## Een script vinden

**Voorwaarden:** de module **Document Script** moet voor uw organisatie zijn ingeschakeld (anders wordt de link **Scripts** niet getoond) en de editor vereist een beheerdersaccount. Zonder toegang toont de editor een kaart **No access**.

1. Open **Instellingen → Documentverwerking → Documenttypen**.
2. Selecteer **Scripts** bij het documenttype dat u wilt beheren. De pagina toont de scripts van dat documenttype. U kunt de lijst ook openen via het scriptpictogram op het validatiescherm.
3. Zoek op naam, documenttype, subdocumenttype of trigger, of gebruik **All**, **Active** en **Inactive** (met tellers) om de lijst te beperken.
4. Open het **filter**-venster om te filteren op **Document type**, **Trigger event** en een datumbereik **Modified from / to**. **Apply** past het filter toe, **Clear** zet het terug.
5. Kies de sortering met de sorteerknoppen: **Execution order** (standaard), **A-Z**, **Z-A**, laatst gewijzigd nieuwste of oudste eerst.

<figure><img src="../../../../../.gitbook/assets/scripts-filter-popover-20261207-nl.png" alt="Het geopende filtervenster van de scriptlijst met Triggergebeurtenis, Gewijzigd van en Gewijzigd naar, Filters Wissen en Toepassen"><figcaption><p>Het filtervenster: Triggergebeurtenis en een datumbereik voor de wijzigingsdatum. Toepassen filtert de lijst, Filters Wissen zet het terug.</p></figcaption></figure>

Elke kaart toont de scriptnaam, de uitvoeringsvolgorde als genummerd label, de trigger, de versie, wie het script heeft aangemaakt en het laatst heeft gewijzigd, en de status. Een badge **Standard** markeert een standaardscript dat DocBits levert: het is alleen-lezen en kan niet worden verwijderd. Het potlood opent de editor; het kopieerpictogram dupliceert het script (het dialoogvenster stelt de naam "<naam> (Copy)" voor); het prullenbakpictogram verwijdert het script na een bevestiging. **New** opent de editor voor een nieuw script. Bestaat er nog geen script, dan toont de pagina **No scripts yet** met een knop om er een aan te maken.

### Met meerdere scripts tegelijk werken

Selecteer meerdere kaarten om de selectiebalk te tonen. Die biedt **Activate**, **Deactivate**, **Copy** en **Delete** voor alle geselecteerde scripts; verwijderen vraagt om bevestiging ("Delete Multiple Scripts?") en slaat **Standard**-scripts over. Een knop **Export** is zichtbaar in de balk, maar exporteren is nog niet beschikbaar.

<figure><img src="../../../../../.gitbook/assets/core2170-script-execution-order-list-nl.png" alt="Scriptlijst van een documenttype, gesorteerd op uitvoeringsvolgorde; elke kaart toont naast de scriptnaam een genummerd label met de uitvoeringsvolgorde"><figcaption><p>Het genummerde label op elke kaart is de uitvoeringsvolgorde van het script.</p></figcaption></figure>

## Uitvoeringsvolgorde instellen

Gebruik **Execution order** om de volgorde te bepalen van scripts met **dezelfde trigger**: lagere nummers draaien eerst. Scripts met verschillende triggers draaien in de volgorde van de verwerkingsstappen (bijvoorbeeld **After Extraction** vóór **Before Validation**), ongeacht hun nummers. Scripts met de trigger **All** draaien na de scripts van de specifieke triggers.

1. Open het script in de editor.
2. Vul in **Execution order** een geheel getal in, vanaf 0. Laat het veld leeg om 0 te behouden.
3. Sla het script op. Letters, decimalen en negatieve getallen worden met een foutmelding bij het veld geweigerd en er wordt niets opgeslagen.

Als u de uitvoeringsvolgorde wijzigt en daarna een versie activeert, slaat DocBits eerst het script op en activeert de versie pas als dat opslaan is gelukt.

## Een script activeren of deactiveren

Gebruik de schakelaar **Active/Inactive** op de scriptkaart. De wijziging wordt direct opgeslagen; de tellers in de lijst worden bijgewerkt. Een inactief script blijft beschikbaar om te bekijken of te bewerken, maar draait niet tijdens de documentverwerking.

**Controleer de status na het aanmaken van een script.** Kijk na het opslaan van een nieuw script naar de schakelaar **Active/Inactive** op de kaart en zet deze op **Inactive** als het script slechts een concept of testvoorbeeld is.

## Een bestaand script wijzigen

1. Selecteer de scriptkaart of het potloodpictogram. Een gepubliceerde versie is alleen-lezen, dus u kunt er niet rechtstreeks overheen typen.
2. Selecteer in **Version History** het potloodpictogram bij de versie die u wilt wijzigen. Dit maakt een **Draft** op basis van die versie.
3. Bewerk het concept en selecteer het pictogram **Save**. Controleer de naam, het documenttype, de trigger en de code voordat u opslaat.
4. Test het gewijzigde script door representatieve documenten te verwerken in een testomgeving (de editor heeft geen knop **Test**). Is het klaar, selecteer dan in **Version History** het vinkjepictogram bij het concept om die versie actief te maken. DocBits waarschuwt dat niet-opgeslagen wijzigingen verloren gaan wanneer u een andere versie activeert.
5. Ga terug naar de scriptlijst en controleer de schakelaar **Active/Inactive** van de kaart. De versie met het label **ACTIVE** in Version History is de geselecteerde versie; de schakelaar op de kaart bepaalt of het script draait.

<figure><img src="../../../../../.gitbook/assets/dbdc157-script-published-version-en.png" alt="Gepubliceerde scriptversie in alleen-lezen weergave met de melding dat ze als concept moet worden gekloond"><figcaption><p><em>Afbeelding · Engels</em> — Een gepubliceerde versie kan niet rechtstreeks worden bewerkt. Maak met het potlood in Version History een concept aan.</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/dbdc157-script-editable-draft-en.png" alt="Bewerkbaar concept in Version History naast de momenteel actieve scriptversie"><figcaption><p><em>Afbeelding · Engels</em> — Sla het concept op en controleer het voordat u het de actieve versie maakt.</p></figcaption></figure>

### Version History

**Show Version History** opent een lijst met alle versies van het script. Elke versie toont zijn status (**DRAFT**, **ACTIVE** of **APPROVED**), de gebruiker en de volgende acties; gebruik **Load more** om oudere versies te zien.

* **Mark as Active** (vinkjepictogram): maakt de versie de actieve versie.
* **Restore Version**: herstelt een oudere versie. Wordt niet aangeboden voor de actieve of goedgekeurde versie.
* **Create Draft** (potloodpictogram): maakt een bewerkbaar concept van de versie.
* **Delete Draft**: verwijdert een concept. Wordt alleen aangeboden voor concepten, en alleen zolang het script meer dan één versie heeft.

Wanneer u een andere versie actief maakt, waarschuwt DocBits dat niet-opgeslagen wijzigingen verloren gaan. **Undo Unsaved Changes** in de werkbalk verwerpt uw niet-opgeslagen bewerkingen.

<figure><img src="../../../../../.gitbook/assets/script-editor-version-history-20261207-nl.png" alt="De scripteditor met naam, documenttype, trigger en uitvoeringsvolgorde, de code en het geopende paneel Versiegeschiedenis met de actieve versie 2 en de goedgekeurde versie 1"><figcaption><p>De editor van een gepubliceerd script met het veld Execution order en het paneel Versiegeschiedenis.</p></figcaption></figure>

Voor scriptvoorbeelden en beschikbare functies, zie [Scripting in DocBits](scripting-in-docbits/README.md).
