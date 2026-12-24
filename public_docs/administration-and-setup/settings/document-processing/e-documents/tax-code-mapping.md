# Btw-categorieën van e-facturen aan ERP-belastingcodes koppelen

Elektronische facturen kunnen een btw-categorie zoals **S** bevatten in plaats van de belastingcode van het ERP. De **Toewijzing van belastingcodes** (eDoc Tax Code Mapping) legt de beoogde omzetting vast. Dit staat los van het aanpassen van belastingbedragen en van de validatieregels voor e-facturen.

<figure><img src="../../../../.gitbook/assets/edoc-tax-mapping-page-20261207-nl.png" alt="De pagina Toewijzing van belastingcodes met de knop Kaart toevoegen en een lege tabel"><figcaption><p>Toewijzing van belastingcodes met een lege tabel. Regels voegt u toe met Kaart toevoegen.</p></figcaption></figure>

## Voordat u begint

U hebt beheerdersrechten nodig; de pagina is niet beschikbaar voor andere gebruikers. Wijzigingen gelden alleen voor de huidige organisatie. Houd het belastingland, de btw-categorie en het belastingtarief van de betreffende facturen bij de hand, evenals de ERP-belastingcode die u met uw ERP-beheerder hebt afgesproken.

## Een toewijzing toevoegen

1. Open **Instellingen → Documentverwerking → E-documenten → Toewijzing van belastingcodes**. De tabel toont bestaande regels met de kolommen **Belastingland**, **E-factuur btw-categorie**, **Belastingtarief (%)**, **ERP-belastingcode**, **Suborganisaties** en **Actief**. Een lege tabel toont alleen de koprij.
2. Kies **Kaart toevoegen**.

<figure><img src="../../../../.gitbook/assets/edoc-tax-mapping-form-20261207-nl.png" alt="Het dialoogvenster Voeg een koppeling met belastingcodes toe voordat een regel wordt opgeslagen"><figcaption><p>Het formulier voordat een regel wordt opgeslagen.</p></figcaption></figure>

3. Voer het **Belastingland** in als ISO-code van twee letters, bijvoorbeeld `DE`. Het veld is verplicht.
4. Selecteer de **E-factuur btw-categorie** (standaard **S — Standard rate**). De lijst is vast en bevat de tien onderstaande categorieën. Ze hebben verschillende betekenissen; wissel ze niet om een fout te omzeilen.

<figure><img src="../../../../.gitbook/assets/edoc-tax-mapping-category-20261207-nl.png" alt="De lijst met de tien btw-categorieën van e-facturen, geopend in het dialoogvenster Voeg een koppeling met belastingcodes toe"><figcaption><p>De vaste lijst met btw-categorieën.</p></figcaption></figure>

5. Voer optioneel het **Belastingtarief (%)** in. Laat het leeg om elk tarief van deze categorie te laten overeenkomen.
6. Voer de **ERP-belastingcode** in. Laat het leeg om expliciet toe te staan dat de oorspronkelijke categorie ongewijzigd wordt geëxporteerd; gebruik dit alleen als het doelsysteem de categorie accepteert. Zulke regels krijgen een oranje badge **allowed unmapped**.
7. Kies optioneel één van de **Suborganisaties** (enkele selectie). Laat het leeg om de toewijzing voor de hele organisatie te laten gelden. Maak voor meerdere suborganisaties telkens een eigen regel.
8. Kies **Toevoegen**. Nieuwe regels zijn altijd actief; de kolom **Actief** is alleen ter weergave (groen vinkje).
9. Test een representatieve e-factuur met een gecontroleerd exportdoel en test ook een ontbrekende toewijzing om het foutpad te controleren.

| Code | Betekenis |
|---|---|
| S | Standaardtarief |
| AA | Verlaagd tarief |
| Z | Nultarief |
| E | Vrijgesteld van belasting |
| AE | Btw verlegd |
| K | Intracommunautair vrijgesteld |
| G | Export buiten de EU |
| O | Buiten de reikwijdte van de belasting |
| L | Canarische Eilanden (IGIC) |
| M | Ceuta/Melilla (IPSI) |

De categorieomschrijvingen worden in elke interfacetaal in het Engels getoond.

Een Duitse factuur met categorie `S` en tarief `19` vereist bijvoorbeeld de ERP-code die voor dat geval is ingesteld. Haal de werkelijke code uit uw ERP-configuratie; een voorbeeldcode is geen productiestandaard.

## Invoerregels

* Het belastingland moet uit precies twee letters bestaan.
* De ERP-belastingcode mag maximaal 50 tekens bevatten en mag geen underscore (`_`) bevatten.
* Voor dezelfde combinatie van land, categorie, tarief en suborganisatie mag maar één actieve regel bestaan. Anders weigert DocBits de regel met de melding "An active mapping with this key already exists".

## Welke regel wordt gebruikt

Als meerdere regels bij een factuurregel passen, wint de meest specifieke: een regel voor de suborganisatie gaat voor een regel voor de hele organisatie, en een regel met een exact belastingtarief gaat voor een regel die alleen op de categorie is gebaseerd. Zijn twee regels even specifiek, dan is de overeenkomst dubbelzinnig en stopt de export met een fout; vermijd dus overlappende regels.

## Wat er bij de export gebeurt

Vóór een export vervangt DocBits de oorspronkelijke btw-categorieën (zoals `S` of `Z`) in belastingcodevelden en in de belastingkolommen van tabellen door de toegewezen ERP-belastingcode. Heeft een categorie geen regel, dan stopt de export met een fout in plaats van een ongeldige belastingcode naar het ERP te sturen. Een regel met een lege ERP-code laat de oorspronkelijke categorie door. Wijzigingen gelden alleen voor latere exports; eerdere exports blijven ongewijzigd.

## Een toewijzing wijzigen of verwijderen

Regels kunnen niet worden bewerkt. Om er een te wijzigen, verwijdert u die met het rode prullenbakpictogram in de laatste kolom (bevestig het dialoogvenster) en voegt u hem opnieuw toe. Verwijderen is definitief en geldt alleen voor toekomstige exports.

## Een fout oplossen

Vergelijk bij een fout over een ontbrekende toewijzing het land, de categorie, het tarief en de suborganisatie van de factuur met uw regels. Controleer het integratieantwoord voordat u een export met een onzeker resultaat bij het doelsysteem herhaalt.

Zie [Validatie van elektronische facturen](validation-rules/README.md) en [Export](../export/README.md).
