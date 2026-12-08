# Gebruikers

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/users/v1/nl.mp4" %}

<figure><img src="../../../../../.gitbook/assets/users-list-20261207-nl.png" alt="Gebruikerslijst in Instellingen met de kolommen Naam, E-mail, Laatste aanmelding, Beheerder, Systeembeheerder, Actief en Acties; namen en e-mailadressen zijn plaatsaanduidingen"><figcaption><p>Instellingen → Organisatie &#x26; toegang → Gebruikers. Namen en e-mailadressen zijn plaatsaanduidingen.</p></figcaption></figure>

Op de pagina Gebruikers beheren beheerders de mensen die in uw DocBits-organisatie werken: een gebruiker toevoegen, beheerdersrechten geven of intrekken en accounts uitschakelen wanneer iemand vertrekt. U opent de pagina onder **Settings → Organization & Access → Users**. Wie welke documenten mag zien, wordt hier niet bepaald, maar door [Groepen en machtigingen](../groups-and-permissions/README.md).

## Gebruikerslijst

De gebruikerstabel toont de volgende kolommen:

| Kolom | Beschrijving |
|--------|-------------|
| **Naam** | De volledige naam van de gebruiker. |
| **E-mail** | Het e-mailadres van de gebruiker, dat wordt gebruikt om in te loggen. |
| **Laatste aanmelding** | Datum en tijd van de meest recente aanmelding van de gebruiker. De kolom kan niet worden gesorteerd. |
| **Beheerder** | Selectievakje voor beheerdersrechten. Admins hebben toegang tot alle instellingen en kunnen andere gebruikers beheren. U kunt het rechtstreeks in de lijst aan- of uitvinken; de wijziging wordt **direct** opgeslagen, zonder bevestigingsvraag (een korte melding bevestigt het). |
| **Systeembeheerder** | Selectievakje dat de enige System Admin van de organisatie aangeeft — het account dat DocBits gebruikt voor automatische acties op de achtergrond (zoals automatische imports en exports). Een System Admin heeft altijd ook Admin-rechten. Alleen-lezen in de lijst. Zie [Admin- en System Admin-rollen](admin-privileges.md#admin-vs-system-admin) voor het verschil tussen Admin en System Admin. |
| **Actief** | Toont of het gebruikersaccount momenteel actief is (alleen-lezen in de lijst). Inactieve gebruikers kunnen niet inloggen. Wijzig dit met **Account Active** in het bewerkvenster. |
| **Acties** | Rijmenu met **Edit** en **Delete**. Een klik op een rij opent de detailpagina van de gebruiker, waar ook **Resend set-password email** beschikbaar is. Zie [Gebruikersgegevens wijzigen](modifying-user-details.md). |

Gebruik de **Zoekbalk** bovenaan om gebruikers te vinden op voornaam, achternaam of e-mailadres (niet op ID). De lijst wordt bijgewerkt na een korte pauze in het typen, of direct wanneer u op Enter drukt. De overige kolommen kunt u sorteren door op de kop te klikken en herschikken door te slepen; DocBits onthoudt de volgorde in uw browser. De lijst heeft geen paginering.

## Aanmeldingsgeschiedenis

De pagina Gebruikers zelf toont alleen de datum van de laatste aanmelding. Voor de volledige geschiedenis van geslaagde en mislukte aanmeldingen opent u **Settings → System & Administration → Activity & Audit** en kiest u het tabblad **Sign-ins**. Zie [Aanmeldingen (Activity & Audit)](login-analytics.md).

## Een nieuwe gebruiker toevoegen

1. Klik op de knop **Gebruiker toevoegen** rechtsboven.
2. Vul het venster in:
   * **First Name** en **Last Name**: De volledige naam van de gebruiker. De achternaam is verplicht.
   * **E-Mail**: Wordt gebruikt als inlogidentificatie en voor meldingen. Het moet een geldig e-mailadres zijn en kan later niet worden gewijzigd. Is het adres al in gebruik, dan toont DocBits een foutmelding.
   * **Admin** en **System Admin**: Vink **Admin** aan om beheerdersrechten te geven. Laat beide uitgevinkt voor een standaardgebruiker. Als u **System Admin** aanvinkt, worden ook Admin-rechten toegekend.
3. Klik op **Opslaan** om het gebruikersaccount aan te maken. De nieuwe gebruiker ontvangt een e-mail met een koppeling om het eerste wachtwoord in te stellen op de pagina Stel een wachtwoord in. Komt de e-mail niet aan, open dan de gebruiker en gebruik **Resend set-password email**. Zie [Toegang verkrijgen en inloggen](../../../../../end-user-and-partner-section/end-user-section/getting-access-and-signing-in.md#eerste-wachtwoord-voor-door-de-beheerder-aangemaakte-accounts).

<figure><img src="../../../../../.gitbook/assets/users-add-dialog-20261207-nl.png" alt="Venster Gebruiker toevoegen met de velden Voornaam, Achternaam en E-mail en de opties Beheerder en Systeembeheerder"><figcaption><p>Het venster Gebruiker toevoegen.</p></figcaption></figure>

Er is geen veld voor een gebruikersnaam of een wachtwoord: de gebruiker meldt zich aan met het e-mailadres en stelt het wachtwoord in via de koppeling in de e-mail.

> **Let op:** Elke organisatie kan slechts één System Admin hebben, en bij het kiezen ervan worden automatisch ook Admin-rechten toegekend. U kunt dit later ook instellen of verwijderen in het venster **Edit User**, maar niet voor uw eigen account. Zie [Admin- en System Admin-rollen](admin-privileges.md#admin-vs-system-admin) om te leren wanneer u deze rol gebruikt.

## Volgende stappen

* Een gebruiker wijzigen of verwijderen: [Gebruikersgegevens wijzigen](modifying-user-details.md).
* Bepalen wat de gebruiker mag zien en doen: [Groepen en machtigingen](../groups-and-permissions/README.md).
* De rollen begrijpen: [Admin- en System Admin-rollen](admin-privileges.md).
