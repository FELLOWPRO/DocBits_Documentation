# Vergelijk waarden in tabel

<figure><img src="../../../../../.gitbook/assets/workflow_card_condition_compare_table_column_entries_v1-nl-nl.png" alt="Vergelijk waarden in tabel, Versie 1" width="634"><figcaption><p>Versie 1</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/workflow_card_condition_compare_table_column_entries_v2-nl-nl.png" alt="Vergelijk waarden in tabel, Versie 2" width="634"><figcaption><p>Versie 2</p></figcaption></figure>

## **Doel:**

Deze DocBits-kaart voert een vergelijking uit tussen waarden in twee opgegeven kolommen binnen een tabel, op basis van een gekozen voorwaarde. Hij is nuttig voor scenario's die het valideren van relaties tussen datapunten vereisen, zoals kwaliteitscontrole, gegevensconsistentiecontroles of nalevingsverificatie.

## **Functionaliteit:**

* **Kolomvergelijking:** Met deze kaart kunnen gebruikers voorwaarden instellen om waarden tussen twee kolommen in dezelfde tabel te vergelijken.
* **Operatoren:** De volgende operatoren zijn beschikbaar om de vergelijking te definiëren:
  * **Is gelijk aan (=):** Controleert of de waarden in de twee kolommen exact gelijk zijn.
  * **Niet gelijk aan (≠):** Zorgt ervoor dat de waarden in de twee kolommen niet gelijk zijn.
  * **Groter dan (>):** Bevestigt dat de waarden in de eerste kolom groter zijn dan die in de tweede kolom.
  * **Groter of gelijk aan (≥):** Zorgt ervoor dat de waarden in de eerste kolom groter dan of gelijk zijn aan die in de tweede kolom.
  * **Kleiner dan (<):** Controleert of de waarden in de eerste kolom kleiner zijn dan die in de tweede kolom.
  * **Minder of gelijk aan (≤):** Zorgt ervoor dat de waarden in de eerste kolom kleiner dan of gelijk zijn aan die in de tweede kolom.
* **Tabel- en kolomselectie:** Gebruikers geven de tabel en de twee te vergelijken kolommen op.

## **Gebruik:**

Deze kaart is ideaal voor data-analisten, kwaliteitscontroleteams of nalevingsfunctionarissen die ervoor moeten zorgen dat waarden in de ene kolom volgens specifieke regels samenhangen met waarden in een andere, wat geavanceerde gegevensvalidatie mogelijk maakt.

## **Voorbeeldscenario:**

* Een gebruiker configureert de kaart om te controleren of de waarden in de kolom "Current Stock" **groter dan of gelijk zijn aan (≥)** de waarden in de kolom "Minimum Stock Level" in de tabel "Inventory". Als alle waarden aan deze voorwaarde voldoen, gaat de workflow verder, wat bevestigt dat de voorraadniveaus toereikend zijn.

Door de kaart "Column Value Comparison" te gebruiken, kunnen organisaties gegevensconsistentie waarborgen, kwaliteitsnormen handhaven en gegevensrelaties binnen tabellen valideren.

**Gerelateerde handleidingen** · [P1: Tabelkolommen berekenen en regex-afhankelijkheid controleren](../../../workflow-learning-path/table-calculations.md) · [Field is, Docfield is of Compare two Fields kiezen](../../../workflow-learning-path/field-conditions.md)
