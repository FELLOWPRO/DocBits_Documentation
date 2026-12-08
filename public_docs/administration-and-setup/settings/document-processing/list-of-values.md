# Waardenlijsten

## Overzicht

Een waardenlijst levert vooraf gedefinieerde keuzes voor een veld, zoals factuurtypen of valuta's. Elke waarde heeft een opgeslagen **Waarde** en kan **Synoniemen** en vertaalde **Labels** hebben. Gebruik lijsten bij het configureren van keuzelijsten in [Velden](../global-settings/document-types/fields/) en bij veldvalidatie.

Lijsten en waarden kunnen aan een suborganisatie worden gekoppeld. Vertalingen bepalen het label dat voor een taal wordt getoond; de onderliggende waarde blijft gelijk.

Wijzig een lijst wanneer uw stamgegevens veranderen, bijvoorbeeld wanneer een nieuw factuurtype wordt ingevoerd. Velden en validatieregels die naar een lijst verwijzen, lezen de waarden ervan; controleer dus waar een lijst wordt gebruikt voordat u waarden hernoemt of verwijdert.

## Lijsten openen

Open **Instellingen → Documentverwerking** (zijbalkgroep **Documentverwerking**), vouw **Stamgegevens opzoeken** uit en selecteer **Lijst met waarden**.

Gebruik **Zoeklijsten** in het linkerpaneel om een lijst te vinden en selecteer de naam. De waarden verschijnen rechts. Een getal naast de lijstnaam toont het aantal geladen waarden. Het pictogram van een map met een ster markeert een door het systeem gedefinieerde lijst.

<figure><img src="../../../.gitbook/assets/s150-list_of_values_1-nl.png" alt="Waardenlijsten met afgeschermde geconfigureerde namen."><figcaption><p>Waardenlijsten met afgeschermde geconfigureerde namen.</p></figcaption></figure>

<figure><img src="../../../.gitbook/assets/list-of-values-toolbar-20261207-nl.png" alt="Invoice Type geselecteerd in het linkerpaneel; de werkbalk toont Sorteren op: Waarde met A-Z en Z-A, CSV importeren en Rij toevoegen boven de tabel met Waarde, Suborganisatie, Synoniemen, Taal en Label"><figcaption><p>Een geselecteerde lijst opent de waardentabel. De werkbalk biedt sorteren, <strong>CSV importeren</strong> en <strong>Rij toevoegen</strong>.</p></figcaption></figure>

### De waardentabel

De werkbalk boven de tabel biedt **Sorteren op: Waarde** met **A-Z** en **Z-A**, **CSV importeren** en **Rij toevoegen**. De tabel heeft de kolommen **Waarde**, **Suborganisatie**, **Synoniemen**, **Taal** en **Label**, plus een menu **Acties** per rij.

- Selecteer de kop **Waarde**, **Suborganisatie** of **Synoniemen** om op die kolom te sorteren.
- Sleep een kolomkop om de kolomvolgorde te wijzigen. De volgorde wordt alleen in uw browser onthouden en verandert dus niet voor andere gebruikers.
- Gebruik het selectievakje in een rij, of het selectievakje in de kop om alle rijen te selecteren. Zodra rijen zijn geselecteerd, verschijnt boven de tabel een kopieerknop voor **Duplicaat**.

## Een lijst toevoegen of verwijderen

### Een nieuwe waardenlijst maken

1. Selecteer **Nieuw** boven de lijstnamen in het linkerpaneel.
2. Voer een **Naam** in. De naam mag alleen letters en underscores bevatten en moet uniek zijn; een bestaande naam wordt geweigerd met de melding "Already exists".
3. Selecteer eventueel **Suborganisaties** om het bereik van de lijst te beperken. Laat het veld leeg als de lijst voor de hele organisatie beschikbaar moet zijn.
4. Selecteer **Opslaan** om de lijst te maken. Sluit het venster met **X** om te vertrekken zonder een lijst te maken.

<figure><img src="../../../.gitbook/assets/dbdc-36-new-list-nl-20261031.png" alt="Nieuw opent het lege venster Nieuwe lijst maken met Naam, Suborganisaties, X en Opslaan. Deze weergave toont geen opgeslagen lijst."><figcaption><p>Nieuw opent het lege venster Nieuwe lijst maken met Naam, Suborganisaties, X en Opslaan. Deze weergave toont geen opgeslagen lijst.</p></figcaption></figure>

### Een lijst verwijderen

Open voor een lijst van uw organisatie het menu met drie punten naast de naam en selecteer **Delete**. Een bevestigingsvenster vraagt of u de lijst wilt verwijderen. Bevestig alleen de bedoelde lijst. Door het systeem gedefinieerde lijsten hebben geen verwijdermenu.

## Waarden van een bestaande lijst toevoegen, wijzigen of verwijderen

### Waarden handmatig toevoegen

1. Selecteer de lijst in het linkerpaneel.
2. Selecteer **Rij toevoegen** boven de tabel. Onder de tabel opent het formulier **Waarden creëren**.
3. Voer de opgeslagen **Waarde** in en zo nodig de **Suborganisatie**.
4. Voeg eventueel **Synoniemen** toe. Druk na elk synoniem op **Enter**, zodat het een chip wordt.
5. Selecteer onder **Vertalingen** een **Taal** en voer een niet-leeg **Label** in. Een nieuwe waarde vereist ten minste één volledige vertaling.
6. Selecteer **Opslaan** om de waarde op te slaan, of **Annuleren** om het formulier zonder opslaan te sluiten.

<figure><img src="../../../.gitbook/assets/dbdc-36-add-row-nl-20261031.png" alt="Rij toevoegen opent Waarden creëren onder de tabel: Waarde, Suborganisatie, Synoniemen, Taal, Label en Vertaling toevoegen. Opslaan maakt de waarde; Annuleren verwerpt het niet-opgeslagen concept."><figcaption><p>Rij toevoegen opent Waarden creëren onder de tabel: Waarde, Suborganisatie, Synoniemen, Taal, Label en Vertaling toevoegen. Opslaan maakt de waarde; Annuleren verwerpt het niet-opgeslagen concept.</p></figcaption></figure>

### Bestaande waarden wijzigen

Selecteer een rij om onder de tabel het formulier **Edit Value** te openen, of gebruik **Bewerking** in het menu **Acties** van de rij. Wijzig de bewerkbare velden en selecteer **Save Changes**. **Annuleren** of het sluit-**X** in de formulierkop verwerpt de niet-opgeslagen wijziging. Wanneer u dezelfde rij opnieuw selecteert, sluit het formulier. Beveiligde velden blijven alleen-lezen; ook de opgeslagen waarde kan vergrendeld zijn zodra er vertalingen bestaan.

Het rijmenu biedt ook **Duplicaat**. Om meerdere waarden te dupliceren, selecteert u hun selectievakjes en gebruikt u de kopieerknop boven de tabel. Dupliceren maakt extra waarden aan.

### Waarden verwijderen

Voor een waarde van uw organisatie bevat het menu **Acties** van de rij de optie **Delete**. **Delete** verwijdert de waarde onmiddellijk. Er is geen bevestigingsvenster en geen ongedaanmaken; kies de optie dus alleen voor een waarde die u echt wilt verwijderen. (Het verwijderen van een hele lijst vraagt daarentegen wel om bevestiging.) Door het systeem gedefinieerde waarden bieden deze actie niet.

## Waarden uit CSV importeren

Gebruik **CSV importeren** om veel waarden van de geselecteerde lijst in één keer toe te voegen of bij te werken, in plaats van ze een voor een met **Rij toevoegen** in te voeren. Gebruik dit voor de eerste vulling van een grote stamgegevenslijst of voor regelmatige bulkupdates vanuit een ander systeem.

1. Selecteer de lijst in het linkerpaneel en selecteer **CSV importeren** in de werkbalk. Het dialoogvenster **Waarden importeren uit CSV** opent voor die lijst.

<figure><img src="../../../.gitbook/assets/list-of-values-import-csv-20261207-nl.png" alt="Dialoogvenster Waarden importeren uit CSV met de voorbeeld-CSV-koppelingen, Bestand, scheidingsteken, Suborganisatie en Taal van de kolom label, Dichtbij en CSV importeren"><figcaption><p>Het dialoogvenster <strong>Waarden importeren uit CSV</strong> voor de geselecteerde lijst. Er is geen bestand gekozen, dus <strong>CSV importeren</strong> is nog uitgeschakeld.</p></figcaption></figure>

2. Hebt u een sjabloon nodig, download dan in het dialoogvenster **Voorbeeld-CSV: één taal** of **Voorbeeld-CSV: meerdere talen**.
3. Kies het **Bestand** (een `.csv`-bestand).
4. Stel het **scheidingsteken** in. Standaard is dat `;`; `,` is ook beschikbaar. Kies het teken dat uw bestand echt gebruikt, anders wordt de kopregel niet herkend.
5. Selecteer eventueel een **Suborganisatie** (alleen zichtbaar als uw organisatie suborganisaties heeft) om de geïmporteerde waarden daaraan toe te wijzen.
6. Stel voor een oud eentalig bestand met een kolom `label` **Taal van de kolom label** in. Standaard is dat Engels; voor bestanden met één kolom per taal is dit niet nodig.
7. Selecteer **CSV importeren**. De knop blijft uitgeschakeld totdat een bestand is gekozen. **Dichtbij** verlaat het venster zonder te importeren.

**Bestandsindeling**

- De eerste regel noemt de kolommen. Hoofdletters maken niet uit en de volgorde van de kolommen is niet van belang.
- `value` is verplicht. Voeg ten minste één taalkolom toe met de taalcodes `en-us`, `de`, `fr`, `es-es`, `it`, `nl` of `zh`. Een kolom `synonyms` is optioneel.
- Alleen gevulde cellen worden geschreven. Een lege cel, of een taalkolom die in het bestand ontbreekt, laat het bestaande label in die taal ongewijzigd, zodat een eentalig bestand nooit labels in andere talen verwijdert.
- Waarden die al in de lijst staan, worden bijgewerkt in plaats van gedupliceerd; dezelfde waarde mag niet twee keer in één bestand voorkomen.
- Een waarde mag maximaal 100 tekens bevatten en een label maximaal 255 tekens.

Na de import meldt het dialoogvenster hoeveel waarden en labels zijn aangemaakt en bijgewerkt. Wordt het bestand afgewezen, dan toont het venster de betreffende rijen met de reden, bijvoorbeeld een ontbrekende kolom `value`, een niet-ondersteunde taalkolom of een dubbele waarde, en wordt er niets uit het bestand opgeslagen. Corrigeer de rijen en importeer opnieuw.

## Vertalingen aan uw waarden toevoegen

Kies in het formulier van de waarde de **Taal** en voer het **Label** in. De beschikbare talen zijn Engels, Duits, Frans, Spaans, Italiaans, Nederlands en Chinees. Selecteer **Vertaling toevoegen** voor nog een taal en label. Vul extra lege vertaalregels in of verwijder ze voordat u opslaat. Wanneer een verwijderbare vertaalregel aanwezig is, verwijdert de prullenbak die vertaling uit het formulier; sla het formulier op om de wijziging op te slaan.

## Door het systeem gedefinieerde lijsten en rijen

Systeemlijsten zijn gemarkeerd met een map met een ster en kunnen niet worden verwijderd. Ze kunnen extra waarden bevatten die door uw organisatie zijn aangemaakt.

Door het systeem gedefinieerde waarden en overgenomen vertalingen hebben beveiligde velden. Gebruik de bewerkbare besturingselementen voor de eigen waarden en vertalingen van uw organisatie. Het ontbreken van een actie **Delete** wijst op een beveiligde waarde; een systeemlijst kan zowel beveiligde als door de organisatie aangemaakte waarden bevatten.

## Videotutorial: Stamgegevens en waardenlijsten

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/master-data-lists-admin/v1/nl.mp4" %}
Bronnen voor stamgegevens, waardenlijsten en stamgegevensinstellingen in DocBits
{% endembed %}

De video toont de bronnen voor stamgegevens, de waardenlijsten en de stamgegevensinstellingen van een documenttype.
