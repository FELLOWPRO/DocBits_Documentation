# Documentsubtypen

Documentsubtypen zijn gespecialiseerde varianten van een documenttype. Onder het hoofddocumenttype **Factuur** kunnen bijvoorbeeld subtypen bestaan als *Standaardfactuur*, *Proforma-factuur* en *Creditfactuur*, elk met iets andere gegevensvereisten of verwerkingsregels.

## Waarom subtypen nuttig zijn

* **Specifieke verwerkingseisen** — verschillende varianten van hetzelfde documenttype hebben vaak andere velden, goedkeuringsworkflows of validatieregels nodig.
* **Aanpassing aan de organisatie** — met subtypen stemt u de documentverwerking af op uw eigen processen in plaats van op een generieke opzet.
* **Duidelijke structuur** — gebruikers kunnen wisselen tussen de varianten van een documenttype en zien alleen de informatie die bij de variant hoort waaraan ze werken.
* **Consistentie en nauwkeurigheid** — gestandaardiseerde subtypen leggen dezelfde informatie in dezelfde structuur vast voor elk document van die variant.
* **Efficiënte verwerking** — vooraf gebouwde sjablonen en workflows voor een subtype verminderen handmatig werk en fouten.

## De subtypen van een documenttype openen

1. Ga naar **Instellingen → Documentverwerking → Documenttypen**.
2. Selecteer op de kaart van het documenttype **Document-subtypen**.

<figure><img src="../../../../.gitbook/assets/doctypes-activation-20261207-nl.png" alt="Instellingenpagina Documenttypen met de kaart Factuur en de actierij met Indelingen, Velden, Tabellen, Validatieregels, Transformatieregels, Scripts, Modeltraining, E-Doc, Document-subtypen en Logboeken"><figcaption>Document-subtypen is een van de acties op elke kaart van een documenttype.</figcaption></figure>

De pagina toont de subtypen van dat documenttype met hun **Naam** en de beschikbare **Acties** per subtype.

<figure><img src="../../../../.gitbook/assets/subtypes-list-20261207-nl.png" alt="Pagina Document-subtypen van het documenttype Factuur met de knop Nieuw en de kolommen Naam en Acties; de lijst is leeg en toont Geen gegevens gevonden!"><figcaption>De subtypen van het geselecteerde documenttype; een documenttype zonder subtypen toont een lege lijst.</figcaption></figure>

## Acties op een subtype

Elke rij biedt de volgende acties:

* **Velden** — configureer welke gegevensvelden bij het subtype horen en hoe ze worden beheerd.
* **Lay-outbouwer** — open de lay-out van dit subtype en wijzig hoe de velden zijn gerangschikt.
* **Scripts** — koppel of bewerk de scripts die worden uitgevoerd wanneer een document van dit subtype wordt verwerkt.
* **Kopiëren** — dupliceer het subtype als uitgangspunt voor een nieuw subtype.
* **Bewerking** — wijzig de **Titel** van het subtype. De **Naam** wordt getoond maar kan niet worden gewijzigd.
* **Verwijderen** — verwijder het subtype wanneer het niet meer nodig is.

## Een subtype toevoegen

Maak alleen een subtype aan wanneer de variant eigen velden, een eigen lay-out of eigen scripts nodig heeft. Zijn de verschillen klein, dan is één documenttype eenvoudiger te onderhouden. Gebruik duidelijke, consistente namen, zodat andere beheerders de subtypen uit elkaar kunnen houden.

1. Selecteer **Nieuw** boven de tabel.
2. Voer een **Naam** in. Deze mag letters, cijfers, koppeltekens en underscores bevatten en DocBits slaat hem op in hoofdletters. De naam moet uniek zijn binnen het documenttype en kan later niet worden gewijzigd.
3. Voer een **Titel** voor het subtype in. Beide velden zijn verplicht.
4. Selecteer **Opslaan** om het subtype aan te maken, of **Annuleren** om te sluiten zonder het aan te maken.

<figure><img src="../../../../.gitbook/assets/subtypes-create-dialog-20261207-nl.png" alt="Dialoogvenster Nieuw subdocumenttype maken met de velden Naam en Titel, een aanwijzing dat het veld alleen tekens en onderstrepingstekens mag bevatten, en de knoppen Annuleren en Opslaan"><figcaption>Een nieuw subtype wordt aangemaakt in het dialoogvenster Nieuw subdocumenttype maken.</figcaption></figure>

Na het opslaan verschijnt het nieuwe subtype in de lijst. De velden, de lay-out en de scripts worden niet in het dialoogvenster **Nieuw** ingesteld; open het menu **Acties** van de rij en volg [Subtypes configureren](configure-subtypes.md). Om een subtype te kopiëren of te verwijderen, zie [Acties gebruiken](using-actions.md).
