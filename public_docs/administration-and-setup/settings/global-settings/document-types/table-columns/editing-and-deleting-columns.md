# Kolommen bewerken en verwijderen

Selectievakjes regelen verplichte waarden, bewerkbaarheid en zichtbaarheid. Gebruik AI wordt apart ingesteld met de hieronder beschreven keuzelijst met drie toestanden.

Vlaggen en Gebruik AI worden direct in de lijst gewijzigd. De titel bewerkt u ter plaatse of in het dialoogvenster *Update de vertaalsleutel* (zie hieronder).

**Waar:** Instellingen → Documentverwerking → Documenttypen → kaart van het documenttype → link **Tabellen** (alleen beheerders)

## Een vlag omschakelen

Vink het selectievakje in de rij aan of uit. De wijziging wordt direct opgeslagen; er verschijnt geen bevestigingsmelding.

| Vlag | Aan | Uit |
|---|---|---|
| **Is Vereist** | Goedkeuring wordt geblokkeerd zolang de kolom in een rij leeg is; het validatiescherm markeert de cel. | Lege cellen zijn toegestaan. |
| **Alleen Lezen** | De waarde wordt getoond, maar kan niet worden overschreven. Gebruik dit voor waarden die uit een lookup of een script komen. | Gebruikers kunnen de cel bewerken. |
| **Verborgen** | De kolom verdwijnt van het validatiescherm en uit de export. De gegevens blijven bewaard. | De kolom wordt getoond en geëxporteerd. |


{% hint style="info" %}
Vlaggen gelden voor documenten die **na** de wijziging worden geüpload of opnieuw gestart. Geopende documenten behouden hun huidige tabel totdat ze opnieuw worden gestart.
{% endhint %}

## De titel hernoemen

Er zijn twee manieren:

* Klik op de titel in de lijst, wijzig de tekst in de pop-up *Update title* en druk op Enter.
* Klik op het vertaalpictogram in de kolom *Acties* om het dialoogvenster *Update de vertaalsleutel* te openen. Het toont de *Kolomnaam* (alleen-lezen), de *Titel* en de *Vertaalsleutel* (alleen-lezen, met een knop **Auto-Generate**), en de knoppen **Terug** en **Update**. Na **Update** verschijnt een bevestigingsmelding.

<figure><img src="../../../../../.gitbook/assets/table-columns-translation-key-20261207-nl.png" alt="Dialoog Update de vertaalsleutel voor de kolom ITEM_NUMBER met Kolomnaam, Titel en Vertaalsleutel en de knoppen Terug en Update"><figcaption><p>Het dialoogvenster <strong>Update de vertaalsleutel</strong>.</p></figcaption></figure>

Het infopictogram ernaast toont welk label momenteel actief is en waar het vandaan komt. Alleen het label verandert; de technische *Kolomnaam* blijft gelijk, zodat scripts, exportmappings en getrainde regels blijven werken.

## Het type of de tabel wijzigen

Niet mogelijk. Verberg de kolom (of verwijder de kolom als het uw eigen kolom is) en voeg een nieuwe kolom met het juiste type toe.

## Een kolom verwijderen

De verwijderactie wordt alleen aangeboden voor kolommen die uw organisatie heeft aangemaakt. Standaardkolommen kunnen niet worden verwijderd; verberg ze.

1. Open het menu met drie puntjes in de kolom *Acties* en kies **Verwijderen**. Bij standaardkolommen ontbreekt deze optie.

<figure><img src="../../../../../.gitbook/assets/table-columns-row-menu-20261207-nl.png" alt="Lijst Tabelkolommen met het menu met drie puntjes van een rij geopend met de optie Verwijderen"><figcaption><p>Het menu met drie puntjes van een kolom biedt <strong>Verwijderen</strong>.</p></figcaption></figure>

2. De kolom wordt direct verwijderd. Er is geen bevestigingsvenster, dus controleer de rij voordat u klikt.

Wat er gebeurt:

* De kolom wordt uit de configuratie verwijderd. Documenten die **vanaf nu** worden verwerkt, hebben de kolom niet meer.
* Documenten die al zijn geëxtraheerd, behouden de kolom en de waarden totdat ze opnieuw worden gestart.
* Getrainde regels die deze kolom koppelden, blijven werken voor de andere kolommen; de koppeling voor de verwijderde kolom wordt genegeerd.
* Als er in een exportmapping of een script naar de kolom wordt verwezen, verwijder dan die verwijzing; anders mislukt de export of het script met een fout over een ontbrekende kolom.

## Een verwijdering ongedaan maken

Een verwijderde kolom kan niet vanuit de lijst worden hersteld. U kunt de kolom opnieuw toevoegen met dezelfde titel: de technische naam wordt van de titel afgeleid, dus de nieuwe kolom krijgt dezelfde *Kolomnaam*. Controleer daarna of mappings en scripts werken zoals verwacht.

## Gebruik AI: Standaard, Ja of Nee

Open [Tabelkolommen](README.md) voor het juiste documenttype en de juiste tabel. **Gebruik AI** is een keuzelijst met drie toestanden, geen selectievakje. Wijzigingen worden direct opgeslagen.

| Huidige keuze | Betekenis voor het basisschema |
| --- | --- |
| **Standaard · aangevraagd** of **Standaard · niet aangevraagd** | Neemt de DocBits-standaard voor dit documenttype en deze kolomnaam over. Standaard betekent niet altijd aan of altijd uit. |
| **Ja · aangevraagd** | Vraagt deze geconfigureerde kolom uitdrukkelijk aan de AI. |
| **Nee · niet aangevraagd** | Sluit de kolom uit het basisschema uit, ook als deze normaal wordt gevraagd. |

Terug naar **Standaard** verwijdert de uitdrukkelijke keuze. Een nieuwe eigen kolom valt normaal niet onder de AI-standaardselectie: kies **Ja** als de AI haar moet teruggeven. De AI-standaardkolommen zijn niet alle meegeleverde kolommen. Controleer de aangegeven werking en het voorbeeld.

**Vereist**, **Alleen Lezen** en **Verborgen** regelen volledigheid, bewerkbaarheid en zichtbaarheid; ze vervangen de AI-keuze niet. **Nee** verwijdert de kolom of bestaande waarden niet en verhindert niet dat regels, scripts of andere bronnen haar vullen. Leverancierstraining en extra AI-tags kunnen de werkelijke aanvraag uitbreiden: los tegenstrijdigheden daar ook op. De schakelaar vervangt niet automatisch een resultaat dat uitsluitend uit regels komt.

Zie ook [Structured Output voor tabellen](../../../../../end-user-and-partner-section/end-user-section/ai-table/structured-output.md).
