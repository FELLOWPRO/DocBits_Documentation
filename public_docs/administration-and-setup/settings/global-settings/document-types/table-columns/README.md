# Tabelkolommen

Tabelkolommen bepalen welke kolommen de regelitemtabel van een documenttype heeft: wat DocBits in elke kolom extraheert, wat de gebruiker op het validatiescherm ziet en wat bij het exporteren naar het ERP wordt verzonden.

**Waar:** Instellingen → Documentverwerking → Documenttypen → kaart van het documenttype → link **Tabellen** (de pagina heet *Tabelkolommen*). Alleen beheerders kunnen haar openen. Deze pagina configureert de kolommen van de regelitemtabel, niet de kolommen van het dashboard.

<figure><img src="../../../../../.gitbook/assets/table-columns-use-ai-20261207-nl.png" alt="De lijst Tabelkolommen van het documenttype Factuur met de geopende keuzelijst Gebruik AI van een kolom met Standaard, Ja en Nee"><figcaption><p>De lijst Tabelkolommen. De keuzelijst Gebruik AI van een kolom biedt Standaard, Ja en Nee.</p></figcaption></figure>

## Wat u ziet

Elke rij is één kolom van één tabel. De lijst toont:

| Kolom | Betekenis |
|---|---|
| **Kolomnaam** | Technische naam, afgeleid van de titel (hoofdletters, underscores). Wordt gebruikt in scripts, exportmappings en de API. Kan achteraf niet worden gewijzigd. |
| **Titel** | Label dat op het validatiescherm wordt getoond. Klik op de titel om haar ter plaatse te bewerken, of gebruik het vertaalpictogram in de kolom *Acties* (*Update de vertaalsleutel*). |
| **Kolomtype** | Amount, STRING, Date, Number of BOOLEAN. Bepaalt de validatie en de opmaak. |
| **Tabelnaam** | De tabel waartoe de kolom behoort, bijvoorbeeld `INVOICE_TABLE`. |
| **Is Vereist** | Het document kan niet worden goedgekeurd zolang deze kolom in een rij leeg is. |
| **Alleen Lezen** | Gebruikers zien de waarde, maar kunnen deze niet bewerken. |
| **Verborgen** | De kolom wordt niet getoond en niet geëxporteerd. Wordt gebruikt om standaardkolommen uit te schakelen die u niet nodig hebt. |
| **Gebruik AI** | Keuze met drie toestanden: Standaard neemt de AI-selectie van het documenttype over, Ja vraagt de kolom uitdrukkelijk en Nee sluit haar uit het basisschema uit. Dit staat los van Is Required, Read Only en Hidden. Zie [Gebruik AI: Standaard, Ja of Nee](editing-and-deleting-columns.md#use-ai-standaard-ja-of-nee). |
| **Acties** | Vertaalpictogram: het dialoogvenster *Update de vertaalsleutel* openen. Infopictogram: waar het getoonde label vandaan komt (uw vertaling, de standaard, de sleutel). Menu met drie puntjes: *Verwijderen*, alleen voor kolommen die uw organisatie heeft aangemaakt; standaardkolommen kunnen alleen worden verborgen. |

Boven de lijst filtert een **zoekveld** de rijen (het doorzoekt alle cellen). De kolommen van de lijst kunnen met slepen en neerzetten worden herschikt; deze volgorde wordt alleen in uw browser bewaard. Twee knoppen:

* **Nieuwe tabel maken**: een tweede regelitemtabel voor het documenttype (bijvoorbeeld een kostentabel naast de artikeltabel). Het dialoogvenster vraagt om een *Tabelnaam*: die wordt in hoofdletters opgeslagen, mag letters, cijfers, koppelteken en underscore bevatten (geen spaties) en moet uniek zijn.
* **Nieuwe tabelkolom toevoegen**: opent het dialoogvenster dat wordt beschreven in [Een nieuwe kolom toevoegen](adding-a-new-column.md).

## Standaardkolommen en eigen kolommen

Elk documenttype wordt geleverd met een set standaardkolommen (voor facturen: artikelnummer, omschrijving, hoeveelheid, eenheidsprijs, totaalbedrag, belasting, …). Ze horen bij DocBits, niet bij uw organisatie, en kunnen daarom niet worden verwijderd, verberg ze in plaats daarvan. Kolommen die u zelf toevoegt, horen bij uw organisatie en kunnen wel worden verwijderd.

{% hint style="info" %}
**Wijzigingen gelden alleen voor nieuwe documenten.** Een kolom die u toevoegt, verbergt of verwijdert, verschijnt op documenten die na de wijziging worden geüpload of opnieuw gestart. Documenten die al op het dashboard staan, behouden hun tabel zoals die is geëxtraheerd. Start een document opnieuw om de nieuwe configuratie over te nemen.
{% endhint %}

## Gerelateerde pagina's

* [Doel en gebruik](purpose-and-use.md): waar tabelkolommen voorkomen
* [Een nieuwe kolom toevoegen](adding-a-new-column.md)
* [Kolommen bewerken en verwijderen](editing-and-deleting-columns.md)
* [Best practices](best-practices-2.md)
* [Probleemoplossing](troubleshooting-1.md)
* [Structured Output voor tabellen](../../../../../end-user-and-partner-section/end-user-section/ai-table/structured-output.md): hoe de AI de kolommen gebruikt
* [Training Line Fields / Tabeltraining](../../../../setup/document-training/training-line-fields-table-training/README.md): leer DocBits waar de tabel van een leverancier staat
* [AI Tabel](../../../../../end-user-and-partner-section/end-user-section/ai-table/README.md): wat de gebruiker op het validatiescherm ziet
