# Gebruikersgegevens wijzigen

Gebruik deze pagina om de gegevens of rechten van een gebruiker te wijzigen, een account uit te schakelen wanneer iemand vertrekt of een gebruiker definitief te verwijderen. U hebt beheerdersrechten nodig. Open **Settings → Organization & Access → Users**.

<figure><img src="../../../../../.gitbook/assets/users-row-menu-20261207-nl.png" alt="Gebruikerslijst met het geopende rijmenu Acties met Bewerking en Verwijderen"><figcaption><p>Settings → Organization &#x26; Access → Users. Klik op een rij om de gebruiker te openen, of gebruik het menu Acties van de rij met Bewerking en Verwijderen.</p></figcaption></figure>

## Een gebruiker bewerken

1. Open **Settings → Organization & Access → Users**.
2. Zoek de gebruiker (gebruik bij een lange lijst de **Zoekbalk**, die op naam en e-mailadres zoekt) en kies **Edit** in het rijmenu, of klik op de rij en gebruik **Edit** op de detailpagina.
3. Wijzig de velden in het venster **Edit User**:

   | Veld | Wat het doet |
   |---|---|
   | **First Name**, **Last Name** | De naam van de gebruiker zoals getoond in DocBits. De achternaam is verplicht. |
   | **E-Mail** | Alleen-lezen. Het e-mailadres kan niet worden gewijzigd. |
   | **Password** en **Confirm Password** | Optioneel. Vul ze alleen in als u een nieuw wachtwoord voor de gebruiker wilt instellen. Het wachtwoord moet minimaal 8 tekens bevatten, met een kleine letter, een hoofdletter, een cijfer en een speciaal teken; het venster toont welke regels zijn vervuld en waarschuwt als de twee invoeren niet overeenkomen. Een hier ingesteld nieuw wachtwoord beëindigt de huidige sessies van de gebruiker. |
   | **Account Active** | Schakel het uit om de gebruiker te blokkeren zonder het account te verwijderen. |
   | **Aanmelden is alleen mogelijk via SSO.** | Beperkt de gebruiker tot uw identiteitsprovider en schakelt de aanmelding met wachtwoord uit. Zie [Aanmelden alleen via SSO](../../company-information/sso-only-sign-in.md). |
   | **Admin** | Geeft beheerdersrechten: toegang tot alle instellingen en het gebruikersbeheer. Als u **System Admin** aanvinkt, wordt dit automatisch ingesteld. |
   | **System Admin** | Het enige account dat DocBits voor automatische acties gebruikt. Heeft de organisatie er al een, dan weigert DocBits een tweede. U kunt dit voor uw eigen account niet wijzigen. Zie [Admin- en System Admin-rollen](admin-privileges.md#admin-vs-system-admin). |

   <figure><img src="../../../../../.gitbook/assets/prior-u002-nl.png" alt="Venster Edit User met naam, e-mail, wachtwoord, Account Active en rolvelden"><figcaption><p>Het venster Edit User.</p></figcaption></figure>

4. Klik op **Opslaan**.

Een rolwijziging geldt voor wat de gebruiker in Settings mag doen. Als u **Admin**-rechten geeft of intrekt, controleer dan daarna of de gebruiker zijn werk nog kan doen. Welke documenten de gebruiker ziet, wordt apart geregeld door [Groepen en machtigingen](../groups-and-permissions/README.md).

## De detailpagina van de gebruiker

Klik op een rij om de detailpagina te openen. Deze toont de naam, een badge **Active** of **Inactive**, het e-mailadres en de laatste aanmelding, en biedt de knoppen **Resend set-password email**, **Edit** en **Delete User**. Daaronder tonen kaarten de accountgegevens (aanmaakdatum, bedrijf, rol, of de gebruiker Admin of System Admin is), de groepen en suborganisaties waartoe de gebruiker behoort en recente activiteit (laatste aanmelding, wie het account het laatst heeft bewerkt, aanmeldingsgeschiedenis).

<figure><img src="../../../../../.gitbook/assets/users-detail-20261207-nl.png" alt="Detailpagina van een gebruiker met de knoppen E-mail met wachtwoordherstel opnieuw verzenden, Bewerking en Gebruiker verwijderen en de kaarten Accountgegevens, Toegang &#x26; Lidmaatschap en Recente activiteit; naam en e-mailadres zijn plaatsaanduidingen"><figcaption><p>De detailpagina van een gebruiker. De naam en het e-mailadres zijn plaatsaanduidingen.</p></figcaption></figure>

**Resend set-password email** verstuurt na een bevestiging een nieuwe koppeling. De koppeling is 24 uur geldig; een eerdere koppeling blijft geldig. DocBits staat één e-mail per gebruiker per minuut toe en verstuurt de e-mail niet voor gedeactiveerde accounts.

## Een gebruiker deactiveren in plaats van verwijderen

Wanneer iemand het bedrijf verlaat of langere tijd afwezig is, schakelt u **Account Active** uit. De gebruiker kan zich dan niet meer aanmelden en het account blijft in de lijst staan (met het vakje **Active** uitgevinkt), zodat u het later weer kunt inschakelen. Lidmaatschappen van suborganisaties blijven behouden. Geef hieraan de voorkeur boven verwijderen.

## Een gebruiker verwijderen

Verwijderen is permanent en verwijdert de gebruiker uit uw organisatie en uit al haar suborganisaties. U kunt uw eigen account niet verwijderen. DocBits waarschuwt u: *This will permanently remove the user and all assigned permissions. This action cannot be undone.*

1. Controleer voordat u verwijdert welke taken of documenten aan de gebruiker zijn toegewezen en draag ze over aan een collega, zodat er niets onafgemaakt blijft.
2. Kies **Delete** in het rijmenu van de gebruiker (of **Delete User** op de detailpagina).
3. Bevestig met **Delete User**.
