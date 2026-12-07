# Kolommen bewerken en verwijderen

Selectievakjes regelen verplichte waarden, bewerkbaarheid en zichtbaarheid. Use AI wordt apart ingesteld met de hieronder beschreven keuzelijst met drie toestanden.

Vlaggen en Use AI worden direct in de lijst gewijzigd. De titel bewerkt u ter plaatse of in het dialoogvenster *Vertaalsleutel bijwerken* (zie hieronder).

**Waar:** Instellingen → Documentverwerking → Documenttypen → kaart van het documenttype → link **Tables** (alleen beheerders)

## Een vlag omschakelen

Vink het selectievakje in de rij aan of uit. De wijziging wordt direct opgeslagen; er verschijnt geen bevestigingsmelding.

| Vlag | Aan | Uit |
|---|---|---|
| **Is Required** | Goedkeuring wordt geblokkeerd zolang de kolom in een rij leeg is; het validatiescherm markeert de cel. | Lege cellen zijn toegestaan. |
| **Read Only** | De waarde wordt getoond, maar kan niet worden overschreven. Gebruik dit voor waarden die uit een lookup of een script komen. | Gebruikers kunnen de cel bewerken. |
| **Hidden** | De kolom verdwijnt van het validatiescherm en uit de export. De gegevens blijven bewaard. | De kolom wordt getoond en geëxporteerd. |


{% hint style="info" %}
Vlaggen gelden voor documenten die **na** de wijziging worden geüpload of opnieuw gestart. Geopende documenten behouden hun huidige tabel totdat ze opnieuw worden gestart.
{% endhint %}

## De titel hernoemen

Er zijn twee manieren:

* Klik op de titel in de lijst, wijzig de tekst in de pop-up *Update title* en druk op Enter.
* Klik op het vertaalpictogram in de kolom *Acties* om het dialoogvenster *Vertaalsleutel bijwerken* te openen. Het toont de *Kolomnaam* (alleen-lezen), de *Title* en de *Translation Key* (alleen-lezen, met een knop **Auto-Generate**), en de knoppen **Back** en **Update**. Na **Update** verschijnt een bevestigingsmelding.

Het infopictogram ernaast toont welk label momenteel actief is en waar het vandaan komt. Alleen het label verandert; de technische *Kolomnaam* blijft gelijk, zodat scripts, exportmappings en getrainde regels blijven werken.

## Het type of de tabel wijzigen

Niet mogelijk. Verberg de kolom (of verwijder de kolom als het uw eigen kolom is) en voeg een nieuwe kolom met het juiste type toe.

## Een kolom verwijderen

De verwijderactie wordt alleen aangeboden voor kolommen die uw organisatie heeft aangemaakt. Standaardkolommen kunnen niet worden verwijderd; verberg ze.

1. Open het menu met drie puntjes in de kolom *Acties* en kies **Delete**. Bij standaardkolommen ontbreekt deze optie.
2. De kolom wordt direct verwijderd. Er is geen bevestigingsvenster, dus controleer de rij voordat u klikt.

Wat er gebeurt:

* De kolom wordt uit de configuratie verwijderd. Documenten die **vanaf nu** worden verwerkt, hebben de kolom niet meer.
* Documenten die al zijn geëxtraheerd, behouden de kolom en de waarden totdat ze opnieuw worden gestart.
* Getrainde regels die deze kolom koppelden, blijven werken voor de andere kolommen; de koppeling voor de verwijderde kolom wordt genegeerd.
* Als er in een exportmapping of een script naar de kolom wordt verwezen, verwijder dan die verwijzing; anders mislukt de export of het script met een fout over een ontbrekende kolom.

## Een verwijdering ongedaan maken

Een verwijderde kolom kan niet vanuit de lijst worden hersteld. U kunt de kolom opnieuw toevoegen met dezelfde titel: de technische naam wordt van de titel afgeleid, dus de nieuwe kolom krijgt dezelfde *Kolomnaam*. Controleer daarna of mappings en scripts werken zoals verwacht.

## Use AI: Standaard, Ja of Nee

Open [Tabelkolommen](README.md) voor het juiste documenttype en de juiste tabel. **Use AI** is een keuzelijst met drie toestanden, geen selectievakje. Wijzigingen worden direct opgeslagen.

| Huidige keuze | Betekenis voor het basisschema |
| --- | --- |
| **Default · aangevraagd** of **Default · niet aangevraagd** | Neemt de DocBits-standaard voor dit documenttype en deze kolomnaam over. Standaard betekent niet altijd aan of altijd uit. |
| **Yes · aangevraagd** | Vraagt deze geconfigureerde kolom uitdrukkelijk aan de AI. |
| **No · niet aangevraagd** | Sluit de kolom uit het basisschema uit, ook als deze normaal wordt gevraagd. |

Terug naar **Default** verwijdert de uitdrukkelijke keuze. Een nieuwe eigen kolom valt normaal niet onder de AI-standaardselectie: kies **Yes** als de AI haar moet teruggeven. De AI-standaardkolommen zijn niet alle meegeleverde kolommen. Controleer de aangegeven werking en het voorbeeld.

**Required**, **Read Only** en **Hidden** regelen volledigheid, bewerkbaarheid en zichtbaarheid; ze vervangen de AI-keuze niet. **No** verwijdert de kolom of bestaande waarden niet en verhindert niet dat regels, scripts of andere bronnen haar vullen. Leverancierstraining en extra AI-tags kunnen de werkelijke aanvraag uitbreiden: los tegenstrijdigheden daar ook op. De schakelaar vervangt niet automatisch een resultaat dat uitsluitend uit regels komt.

Zie ook [Structured Output voor tabellen](../../../../../end-user-and-partner-section/end-user-section/ai-table/structured-output.md).
