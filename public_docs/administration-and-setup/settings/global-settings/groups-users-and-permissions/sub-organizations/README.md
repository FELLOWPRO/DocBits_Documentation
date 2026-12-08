# Suborganisaties

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/sub_organizations/v1/nl.mp4" %}

<figure><img src="../../../../../.gitbook/assets/sub_organizations.png" alt="Suborganisaties"><figcaption><p>Pagina Suborganisaties</p></figcaption></figure>

Met suborganisaties verdeelt u één DocBits-organisatie in delen, bijvoorbeeld per afdeling, locatie of bedrijfsonderdeel, zodat gebruikers en documenten gescheiden blijven. Gebruik ze voor opstellingen met meerdere entiteiten waarin elke eenheid alleen met de eigen documenten moet werken. U opent ze onder **Settings → Organization & Access → Sub-Organizations**. De pagina is alleen beschikbaar voor beheerders.

## Suborganisaties of groepen?

| Gebruik... | Wanneer u wilt... |
|---|---|
| **Suborganisaties** | Personen en documenten scheiden per bedrijfsonderdeel. Een gebruiker werkt telkens in één suborganisatie en ziet de documenten van die eenheid. |
| **[Groepen en machtigingen](../groups-and-permissions/README.md)** | Bepalen wat gebruikers binnen de organisatie mogen doen (bekijken, bewerken, goedkeuren, verwijderen) en tot welke documenten ze toegang hebben. |

Beide kunnen worden gecombineerd. Maak geen suborganisatie alleen om te beperken wat een rol mag doen; gebruik daarvoor een groep.

## Belangrijkste voordelen

* **Gestructureerde organisatie**: groepeer gebruikers en documenten per afdeling, locatie of bedrijfsonderdeel.
* **Duidelijke toewijzing**: een gebruiker ziet de documenten van de suborganisatie waaraan hij is toegewezen. Suborganisaties hebben geen eigen rechten; wat een gebruiker mag doen, stelt u in met [Groepen en machtigingen](../groups-and-permissions/README.md).

## Lijst met suborganisaties

De tabel toont alle bestaande suborganisaties met:

| Kolom | Beschrijving |
|--------|-------------|
| **Naam** | De naam van de suborganisatie. |
| **Beschrijving** | Een korte beschrijving van het doel van de suborganisatie; "-" als die leeg is. |
| **Acties** | Rijmenu met **Gebruikers beheren**, **Bewerken** en **Verwijderen**. |

<figure><img src="../../../../../.gitbook/assets/sub-organizations-row-menu-20261207-nl.png" alt="Lijst met suborganisaties met het geopende rijmenu Acties met Gebruikers beheren, Bewerking en Verwijderen"><figcaption><p>Het menu **Acties** van de rij met **Gebruikers beheren**, **Bewerking** en **Verwijderen**. Sommige namen en beschrijvingen zijn plaatsaanduidingen.</p></figcaption></figure>

Gebruik de balk **Search Sub-Organization** om suborganisaties te vinden; de lijst filtert tijdens het typen. De kolommen zijn te sorteren en door slepen te herschikken; DocBits onthoudt uw sorteervolgorde.

## Een suborganisatie aanmaken

1. Klik rechtsboven op de knop **+ Nieuw**.
2. Voer de **Field Name** (de naam van de suborganisatie, verplicht) en een optionele **Beschrijving** in.
3. Klik op **Opslaan**.

Regels voor de naam:

* DocBits slaat de naam in **hoofdletters** op, ongeacht wat u typt ("noord" wordt NOORD).
* Het formulier accepteert letters, cijfers, onderstrepingstekens en spaties; andere tekens, zoals een koppelteken, worden geweigerd.
* De naam moet uniek zijn binnen uw organisatie; anders meldt DocBits dat er al een andere suborganisatie met deze naam bestaat.
* De naam mag maximaal 80 tekens bevatten en de beschrijving maximaal 255.

Bij het aanmaken van een suborganisatie worden alleen de naam en de beschrijving toegevoegd; er worden geen instellingen of documenten van een andere eenheid gekopieerd.

<figure><img src="../../../../../.gitbook/assets/sub-organization-create-error-20261207-nl.png" alt="Venster Nieuwe suborganisatie maken met een koppelteken in de naam en de melding Veld mag alleen tekens bevatten"><figcaption><p>Een naam met een niet toegestaan teken, hier een koppelteken, wordt geweigerd met een melding onder het veld.</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/s150-edit_user_in_sub_organization-nl.png" alt="Venster om een suborganisatie te maken, met de velden Naam en Beschrijving."><figcaption><p>Het venster om een suborganisatie te maken.</p></figcaption></figure>

## Gebruikers van een suborganisatie beheren

Kies **Gebruikers beheren** in het menu **Acties** van de rij om de gebruikers van de suborganisatie te zien. Het venster heeft een zoekveld voor de gebruikersnaam en een knop **Add User**.

<figure><img src="../../../../../.gitbook/assets/manage_users_in_sub_organization.png" alt="Gebruikers beheren in een suborganisatie" width="375"><figcaption><p>De gebruikers van een suborganisatie.</p></figcaption></figure>

Selecteer om een gebruiker toe te voegen de gebruiker in het venster **Add user**. De optie **Remove From Other Sub-Organizations** bepaalt of de gebruiker tegelijkertijd uit zijn andere suborganisaties wordt verwijderd; laat die uit als de gebruiker in meerdere eenheden moet werken.

<figure><img src="../../../../../.gitbook/assets/sub-organization-add-user-20261207-nl.png" alt="Venster Gebruiker toevoegen boven de gebruikerslijst van een suborganisatie, met het veld Selecteer gebruiker en het selectievakje Verwijderen uit andere suborganisaties"><figcaption><p>Een gebruiker aan een suborganisatie toevoegen. De namen in de lijst achter het venster zijn plaatsaanduidingen.</p></figcaption></figure>

Om een gebruiker uit de suborganisatie te halen, opent u in het venster het rijmenu van de gebruiker en kiest u **Verwijderen**. Daarmee verdwijnt alleen de toewijzing; het gebruikersaccount blijft bestaan. De gebruikersaccounts zelf (naam, rechten, actieve status) bewerkt u op de pagina [Gebruikers](../users/README.md).

## Een suborganisatie bewerken of verwijderen

* **Bewerken** in het menu **Acties** van de rij wijzigt de **Naam** en de **Beschrijving**.
* **Verwijderen** vraagt om bevestiging voordat de suborganisatie wordt verwijderd. De suborganisatie wordt als verwijderd gemarkeerd en verdwijnt uit de lijst, maar er wordt niets mee verplaatst of verwijderd: gebruikerstoewijzingen, documenten en configuratie worden niet gemigreerd. Een gebruiker die op dat moment in de verwijderde suborganisatie werkt, wordt teruggezet naar de hoofdorganisatie. U kunt de verwijdering op deze pagina niet ongedaan maken; controleer dus welke gebruikers en documenten bij de eenheid horen voordat u verwijdert.

## Optie "Cross-organisatie weergeven" (Cross)

Deze instelling is een schakelaar boven aan de pagina Suborganisaties. Ze geldt voor de hele organisatie en wordt direct opgeslagen. Is ze ingeschakeld, dan kunt u **CROSS** selecteren in de organisatieschakelaar (die verschijnt zodra er suborganisaties bestaan) en toont het dashboard documenten uit alle suborganisaties in één gecombineerde weergave in plaats van slechts één.

### Cross gebruiken

1. Ga naar het **dashboard**.
2. Selecteer rechtsboven, waar tussen suborganisaties kan worden gewisseld, **CROSS**.
3. De pagina wordt opnieuw geladen en toont documenten uit alle suborganisaties.
4. Om terug te keren naar één suborganisatie, selecteert u één suborganisatie in de schakelaar.

<figure><img src="../../../../../.gitbook/assets/cross_org_switcher.png" alt="Cross-suborganisaties-schakelaar"><figcaption><p>Cross selecteren in de organisatieschakelaar rechtsboven</p></figcaption></figure>

Dit is handig voor beheerders die een centraal overzicht van alle documenten in de organisatie nodig hebben.
