# Veldeigenschappen configureren

Open **Instellingen → Documentverwerking → Documenttypen** en kies **Velden** op de kaart van het documenttype. De afbeeldingen tonen Factuurvelden in de Nederlandstalige interface; technische identifiers zoals `invoice_id` blijven ongewijzigd. Een wijziging geldt alleen voor dit documenttype.

<figure><img src="../../../../../.gitbook/assets/fields-page-20261207-nl.png" alt="Veldinstellingen van het documenttype Factuur met de kolommen Vereist, Alleen Lezen, Verborgen, Force Validatie, Telt Als Correctie, Gebruik AI, OCR en Overeenkomstscore"><figcaption><p>De veldinstellingen: Vereist, Alleen Lezen, Verborgen, Force Validatie en de andere bedieningselementen zijn kolommen van de veldrij.</p></figcaption></figure>

## Een veld zoeken en de eigenschappen wijzigen

1. Voer in **Zoeken op naam** de veldnaam of het label in. Hiermee wordt de lijst gefilterd; het veld zelf wordt niet gewijzigd.
2. Zoek de rij van het veld. **Factuurnummer** heeft bijvoorbeeld de technische naam `invoice_id`.
3. Pas de bedieningselementen in die rij aan en selecteer vervolgens **Instellingen opslaan**. Dezelfde opslaanknop is beschikbaar boven en onder de tabel.

<figure><img src="../../../../../.gitbook/assets/fields-search-filtered-20261207-nl.png" alt="Veldinstellingen gefilterd op invoice_id: alleen de rij Factuurnummer blijft over, met zichtbare Gebruik AI, OCR en Overeenkomstscore"><figcaption><p>Veldinstellingen gefilterd op invoice_id, met zichtbare OCR- en Overeenkomstscore-drempels.</p></figcaption></figure>

| Bedieningselement | Waarvoor u het gebruikt |
| --- | --- |
| **Vereist** | Markeer informatie die aanwezig moet zijn voor de validatie. Controleer het validatieresultaat van het document nadat u deze instelling hebt gewijzigd. |
| **Alleen Lezen** | Toon een veld zonder dat gebruikers de waarde kunnen bewerken. Het vergrendelt de andere selectievakjes van de rij niet. |
| **Verborgen** | Houd het veld buiten de normale documentweergave. Het inschakelen schakelt ook **Vereist** en **Force Validatie** uit en vergrendelt beide selectievakjes. |
| **Force Validatie** | Vereist een expliciete controle van het veld. Het maakt geen vergelijkingsregel of reguliere expressie; stel aangepaste validatieregels afzonderlijk in. |
| **Telt Als Correctie** | Wanneer uitgeschakeld, telt een wijziging van de waarde van dit veld niet als handmatige correctie in het touchless-percentage. |
| **Gebruik AI** | **Standaard** behoudt het ingebouwde gedrag van het veld, **Ja** vraagt AI-extractie aan voor dit veld en **Nee** schakelt die uit, zodat het veld niet door de AI wordt gevuld. De rij toont of extractie is aangevraagd. |
| **OCR** | Voer de OCR-betrouwbaarheidsdrempel van het veld in. Dit is een getal, geen aan/uit-schakelaar en geen taalinstelling. Een nieuwe rij begint bij 50. |
| **Overeenkomstscore** | Voer de matchingdrempel van het veld in. Dit is een getal, geen aan/uit-schakelaar. Een nieuwe rij begint bij 50. |

De schuifregelaars **OCR** en **Overeenkomstscore** onder **Herkenningsinstellingen** schrijven hun waarde naar elke rij van de veldlijst en vervangen daarmee elke waarde per veld. De selectievakjes direct onder de kolomtitels passen **Vereist**, **Alleen Lezen**, **Verborgen** of **Force Validatie** toe op de hele lijst. Controleer de betreffende rijen voordat u **Instellingen opslaan** selecteert.

{% hint style="warning" %}
**Standaardinstellingen herstellen** zet alle veldinstellingen van het documenttype terug (Required, Read Only, Hidden, Force Validation, drempels, weergavenamen, Use AI en Counts as correction), onmiddellijk, zonder bevestiging en zonder **Instellingen opslaan**. Velden en groepen die u hebt aangemaakt, blijven behouden. Gebruik het alleen als u al uw wijzigingen wilt vervangen.
{% endhint %}

## Eigenschappen combineren

**Verborgen** en **Vereist** sluiten elkaar uit: het inschakelen van **Verborgen** schakelt **Vereist** en **Force Validatie** voor de rij uit. **Alleen Lezen** kan met **Vereist** worden gecombineerd; zorg ervoor dat zo'n veld door de extractie of een script wordt gevuld, anders kunnen gebruikers het document niet afronden.

## Overige bedieningselementen in deze weergave

- **Nieuwe groep maken** en **Veld maken** voegen een groep of een veld toe. Zie [Velden toevoegen en bewerken](adding-and-editing-fields.md).
- **Mastergegevensinstellingen** opent de [configuratie van stamgegevens](master-data-settings.md).
- De meest linkse selectievakjes selecteren velden. Het aangrenzende menu biedt **Veldgroep opnieuw toewijzen** voor geselecteerde velden.
- Het pictogram **info** toont veldinformatie. Het prullenbakpictogram verwijdert een veld dat u hebt aangemaakt na een bevestiging en is vergrendeld voor standaardvelden. Het vertaalpictogram opent **Update de vertaalsleutel** voor het veldlabel.
- Voor een subtype heeft de pagina een tweede tabblad dat naar het bovenliggende documenttype is genoemd en op **Fields (ReadOnly)** eindigt; het toont de velden van het bovenliggende documenttype.

Zie voor meer informatie over validatie en matching [Validatie en Match Score instellen](setting-validation-and-match-score.md).
