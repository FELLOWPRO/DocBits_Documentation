# Kiezen waar een verbinding vandaan komt

Een kennisgrafiek kan zijn verbindingen uit verschillende soorten bronnen halen. Soms moet één soort de enige waarheid zijn. Voorbeeld: **bestellingen** moeten alleen komen uit de bestellijst die uw inkoopafdeling exporteert, niet uit een zin in een e-mail of uit een factuur waarin een bestelnummer wordt genoemd. Dat kunt u de assistent laten weten per verbindingstype of per itemtype.

{% hint style="info" %}
Alle voorbeelden op deze pagina gebruiken **verzonnen demogegevens**. Het zijn geen klantgegevens en geen belofte van resultaten met uw documenten.
{% endhint %}

## De vier bronnen

| Bron | Wat het is |
| --- | --- |
| **Documents** | Bestanden die u hebt geüpload: PDF, Word, tekst, Markdown, foto's die als tekst zijn gelezen |
| **DocBits documents** | Documenten die vanuit DocBits naar de kennisbank zijn gekopieerd (import of automatische import) |
| **Tables** | Excel- en CSV-bestanden (xlsx, xls, csv) |
| **Wiki** | Pagina's van een wiki-kennisbank |

## Een regel instellen voor een verbindingstype

1. Open het tabblad **Graph** en daarna de beoordeling (**N suggestions to review** of **Manage connection types**).
2. Klik op een verbindingstype in **To review** of **Approved**.
3. Klik onder **Where may this connection come from?** op de bronnen waaruit dit type mag worden gehaald. Een gekozen bron is gemarkeerd.
4. Klik op **Save source**.

Als alle vier de bronnen zijn gekozen, heeft het type **geen beperking**. Om op te slaan is minstens één bron nodig. Een regel onder de typenaam, bijvoorbeeld **Only Tables**, laat zien dat er een regel is ingesteld. Na het opslaan noemt een groene regel het type en biedt **Undo** aan.

<figure><img src="../../.gitbook/assets/ka-source-badges-en.png" alt="Een verbindingstype met de aanduiding Only Tables en voorbeeldverbindingen, elk met een badge Document of Table en de bestandsnaam"><figcaption><p>Elke voorbeeldverbinding toont waar ze is gevonden: een badge Document of Table en de bestandsnaam. Het type draagt de aanduiding Only Tables. De schermafbeelding toont de Engelse interface.</p></figcaption></figure>

## De regel geldt voor nieuwe verbindingen

{% hint style="warning" %}
Een regel geldt voor verbindingen die worden gevonden **nadat** u hem hebt opgeslagen. Bestaande verbindingen blijven zoals ze zijn. In de schermafbeelding is het eerste voorbeeld, gevonden in een document, ouder dan de regel. Om een regel op bestaande documenten toe te passen, verwerkt u ze opnieuw.
{% endhint %}

Verbindingen die worden gevonden in een bron die de regel niet toestaat, worden **niet opgeslagen**. Items die alleen door zo'n verbinding werden gebruikt, worden ook weggelaten. Een regel blijft behouden wanneer u de instellingen van de kennisbank wijzigt, en hij volgt het type als u het hernoemt.

## Een regel voor een itemtype

Soms is het eenvoudiger om het voor een heel **itemtype** te zeggen, bijvoorbeeld "Bestelling", dan voor elk verbindingstype.

1. Open in de beoordeling de sectie **Source by kind of entry** (knop **Show**).
2. Typ het itemtype, bijvoorbeeld **Bestelling**.
3. Kies de bronnen en klik op **Save rule**.

Vanaf dan wordt de assistent gevraagd het type te benoemen van elk item dat hij vindt. Items van dat type die uit een bron komen die de regel niet toestaat, en de verbindingen die ze raken, worden weggelaten. Om een regel te wijzigen, klikt u in de lijst op de naam, wijzigt u de bronnen en slaat u opnieuw op. **Remove** verwijdert de regel. Er kunnen maximaal 30 regels per itemtype worden opgeslagen.

{% hint style="warning" %}
Het type wordt benoemd door het taalmodel. Het kan een type weglaten of anders noemen, waardoor de regel niet elk item vangt. Controleer het resultaat nadat nieuwe documenten zijn gelezen. Een regel op een verbindingstype is betrouwbaarder dan een regel op een itemtype.
{% endhint %}

## Uitgewerkt voorbeeld: bestellingen alleen uit de tabel

Inkoop exporteert **Orders.csv** met de kolommen bestelnummer, leverancier, artikel en hoeveelheid. Facturen en e-mails noemen bestellingen in zinnen als "De bestelling PO-7781 is geplaatst bij Mueller GmbH".

1. Open de beoordeling en het verbindingstype **placed with**. In een Duits document noemt de assistent het mogelijk "bestellt bei".
2. Kies alleen **Tables** en klik op **Save source**.
3. Lees de documenten (nieuwe, of verwerk bestaande opnieuw).

In onze test met verzonnen gegevens kwamen alle drie de verbindingen van dit type die daarna werden gevonden uit de tabel **Orders.csv**. Dezelfde zin in de facturen en e-mails leverde geen verbinding van dit type op. Elke voorbeeldverbinding toont de badge **Table** en de bestandsnaam, zodat u het kunt controleren.

## Veelgestelde vragen

| Vraag | Antwoord |
| --- | --- |
| Ik heb een regel opgeslagen, maar oude verbindingen zijn er nog. | Een regel geldt voor nieuwe verbindingen. Verwerk de documenten opnieuw om hem toe te passen. |
| Ik wil een beperking opheffen. | Kies alle bronnen en sla op. |
| Waar zie ik waar een verbinding vandaan komt? | In de beoordeling. Elke voorbeeldverbinding toont haar bron als badge, met de bestandsnaam. |
| Ontbreken er items in het beeld van de grafiek na een regel? | Items die alleen werden gevonden via verbindingen die de regel heeft weggelaten, worden niet opgeslagen. Alle andere blijven. |

Zie ook [Verbindingstypen beoordelen](review-connection-types.md).
