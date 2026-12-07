# Veldeigenschappen configureren

Open **Instellingen → Documentverwerking → Documenttypen** en kies **Fields** op de kaart van het documenttype. De afbeeldingen tonen Invoice-velden in de Nederlandstalige interface; technische identifiers zoals `invoice_id` blijven ongewijzigd. Een wijziging geldt alleen voor dit documenttype.

<figure><img src="../../../../../.gitbook/assets/s150-dbdc155-field-properties-overview-nl.png" alt="Veldinstellingen voor de eigenschappen verplicht, alleen-lezen, verborgen en geforceerde validatie."><figcaption><p>Veldinstellingen voor de eigenschappen verplicht, alleen-lezen, verborgen en geforceerde validatie.</p></figcaption></figure>

## Een veld zoeken en de eigenschappen wijzigen

1. Voer in **Search by Name** de veldnaam of het label in. Hiermee wordt de lijst gefilterd; het veld zelf wordt niet gewijzigd.
2. Zoek de rij van het veld. **Invoice number** heeft bijvoorbeeld de technische naam `invoice_id`.
3. Pas de bedieningselementen in die rij aan en selecteer vervolgens **Save Settings**. Dezelfde opslaanknop is beschikbaar boven en onder de tabel.

<figure><img src="../../../../../.gitbook/assets/s150-dbdc155-field-properties-filtered-nl.png" alt="Veldinstellingen gefilterd op invoice_id, met zichtbare OCR- en Match Score-drempels."><figcaption><p>Veldinstellingen gefilterd op invoice_id, met zichtbare OCR- en Match Score-drempels.</p></figcaption></figure>

| Bedieningselement | Waarvoor u het gebruikt |
| --- | --- |
| **Required** | Markeer informatie die aanwezig moet zijn voor de validatie. Controleer het validatieresultaat van het document nadat u deze instelling hebt gewijzigd. |
| **Read Only** | Toon een veld zonder dat gebruikers de waarde kunnen bewerken. Het vergrendelt de andere selectievakjes van de rij niet. |
| **Hidden** | Houd het veld buiten de normale documentweergave. Het inschakelen schakelt ook **Required** en **Force Validation** uit en vergrendelt beide selectievakjes. |
| **Force Validation** | Vereist een expliciete controle van het veld. Het maakt geen vergelijkingsregel of reguliere expressie; stel aangepaste validatieregels afzonderlijk in. |
| **Counts as correction** | Wanneer uitgeschakeld, telt een wijziging van de waarde van dit veld niet als handmatige correctie in het touchless-percentage. |
| **Use AI** | **Default** behoudt het ingebouwde gedrag van het veld, **Yes** vraagt AI-extractie aan voor dit veld en **No** schakelt die uit, zodat het veld niet door de AI wordt gevuld. De rij toont of extractie is aangevraagd. |
| **OCR** | Voer de OCR-betrouwbaarheidsdrempel van het veld in. Dit is een getal, geen aan/uit-schakelaar en geen taalinstelling. Een nieuwe rij begint bij 50. |
| **Match Score** | Voer de matchingdrempel van het veld in. Dit is een getal, geen aan/uit-schakelaar. Een nieuwe rij begint bij 50. |

De schuifregelaars **OCR** en **Match Score** onder **Recognition Settings** schrijven hun waarde naar elke rij van de veldlijst en vervangen daarmee elke waarde per veld. De selectievakjes direct onder de kolomtitels passen **Required**, **Read Only**, **Hidden** of **Force Validation** toe op de hele lijst. Controleer de betreffende rijen voordat u **Save Settings** selecteert.

{% hint style="warning" %}
**Restore Defaults** zet alle veldinstellingen van het documenttype terug (Required, Read Only, Hidden, Force Validation, drempels, weergavenamen, Use AI en Counts as correction), onmiddellijk, zonder bevestiging en zonder **Save Settings**. Velden en groepen die u hebt aangemaakt, blijven behouden. Gebruik het alleen als u al uw wijzigingen wilt vervangen.
{% endhint %}

## Eigenschappen combineren

**Hidden** en **Required** sluiten elkaar uit: het inschakelen van **Hidden** schakelt **Required** en **Force Validation** voor de rij uit. **Read Only** kan met **Required** worden gecombineerd; zorg ervoor dat zo'n veld door de extractie of een script wordt gevuld, anders kunnen gebruikers het document niet afronden.

## Overige bedieningselementen in deze weergave

- **Create new group** en **Create field** voegen een groep of een veld toe. Zie [Velden toevoegen en bewerken](adding-and-editing-fields.md).
- **Master Data Settings** opent de [configuratie van stamgegevens](master-data-settings.md).
- De meest linkse selectievakjes selecteren velden. Het aangrenzende menu biedt **Reassign Field Group** voor geselecteerde velden.
- Het pictogram **info** toont veldinformatie. Het prullenbakpictogram verwijdert een veld dat u hebt aangemaakt na een bevestiging en is vergrendeld voor standaardvelden. Het vertaalpictogram opent **Update translation key** voor het veldlabel.
- Voor een subtype heeft de pagina een tweede tabblad dat naar het bovenliggende documenttype is genoemd en op **Fields (ReadOnly)** eindigt; het toont de velden van het bovenliggende documenttype.

Zie voor meer informatie over validatie en matching [Validatie en Match Score instellen](setting-validation-and-match-score.md).
