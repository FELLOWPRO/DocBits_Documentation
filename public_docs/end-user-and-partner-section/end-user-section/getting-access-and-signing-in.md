# Toegang verkrijgen en inloggen

Deze pagina legt uit hoe u een DocBits-account krijgt en hoe u inlogt:

* [Inloggen met een bestaand account](#inloggen-met-een-bestaand-account) — de velden op het inlogscherm en de regiokeuze.
* [Registratie](#registratie) — maak zelf een DocBits-account aan.
* [Wachtwoord vergeten](#wachtwoord-vergeten) — stel uw wachtwoord opnieuw in met een herstellink.
* [Eerste wachtwoord voor door de beheerder aangemaakte accounts](#eerste-wachtwoord-voor-door-de-beheerder-aangemaakte-accounts) — stel het eerste wachtwoord in voor een account dat uw beheerder voor u heeft aangemaakt.

Tweefactorauthenticatie, passkeys en de tweede inlogstap worden behandeld in [Tweefactorauthenticatie (2FA)](../../security/two-factor-authentication.md). Gebruik het taalmenu rechtsboven op deze formulieren als u een andere weergavetaal nodig heeft.

## Inloggen met een bestaand account

Open het DocBits-webadres dat uw organisatie heeft gekregen — bijvoorbeeld `https://app.docbits.com` — en log in op het inlogscherm.

<figure><img src="https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/refs/heads/main/public_docs/.gitbook/assets/getting-access-login-en-20261107.png" alt="Engels DocBits-inlogscherm met lege velden E-Mail en Password, Remember me, de Auth region-keuze op Europe, Log In, Sign in with a passkey, Sign in with Google en Sign in with Microsoft"><figcaption><p><em>Afbeelding · Engels</em> — Het inlogscherm: e-mail en wachtwoord, Remember me, de Auth region-keuze, Log In, passkey en de inlogknoppen van Google en Microsoft.</p></figcaption></figure>

<!-- Shared English screenshot, do not re-shoot: public_docs/.gitbook/assets/getting-access-login-en-20261107.png -->

1. **E-Mail** — het adres waarmee uw DocBits-account is aangemaakt.
2. **Password** — uw DocBits-wachtwoord. Het oogpictogram in het veld toont of verbergt wat u heeft getypt.
3. **Remember me** — vult uw e-mailadres in de volgende keer dat u het inlogscherm opent.
4. **Auth region** — DocBits draait in twee regio's, **Europe** en **United States**, en elke regio heeft een eigen inlogdienst. De keuze wordt getoond in implementaties die beide gebruiken (production, dev en sandbox). DocBits selecteert uw laatste keuze voor, anders de regio die bij de tijdzone van uw computer past, anders Europe. Is uw account in de andere regio aangemaakt, selecteer die dan hier voordat u op **Log In** klikt.
5. Klik op **Log In**.

Onder de wachtwoordvelden:

* **Sign in with a passkey** — verschijnt wanneer uw browser passkeys ondersteunt. U logt dan in zonder wachtwoord. Zie [Inloggen zonder wachtwoord](../../security/two-factor-authentication.md).
* **Sign in with Google** en **Sign in with Microsoft** — voor organisaties die single sign-on met deze aanbieders gebruiken. De identiteitsaanbieder regelt het inloggen, dus het DocBits-wachtwoord en de tweefactorvereiste van DocBits gelden niet.
* **Forgot password?** — zie [Wachtwoord vergeten](#wachtwoord-vergeten) hieronder.
* **Register** — zie [Registratie](#registratie) hieronder.

{% hint style="info" %}
Kies de **Auth region** die uw organisatie gebruikt voordat u op **Log In** klikt: de keuze bepaalt welke inlogdienst van de regio uw inloggegevens ontvangt. Weet u het niet zeker, vraag het dan aan uw beheerder.
{% endhint %}

## Registratie

U kunt zelf een DocBits-account aanmaken op de registratiepagina. Open deze via de koppeling **Register** op het inlogscherm, of ga naar `https://app.docbits.com/register` (gebruik het webadres dat uw organisatie heeft gekregen).

<figure><img src="../../.gitbook/assets/dbdc-8-register-native-nl-20261101.png" alt="Nederlands DocBits-registratieformulier met vijf lege velden, niet-aangevinkte reCAPTCHA, algemene voorwaarden, Aan de slag, Google, Microsoft en Login"><figcaption><p>Registratie: vul Voornaam, Achternaam, E-mail, Wachtwoord en Bevestig wachtwoord in. Voltooi reCAPTCHA als deze verschijnt, accepteer de algemene voorwaarden en kies Aan de slag. Login brengt u terug naar de inlogpagina.</p></figcaption></figure>

Vul het formulier in:

1. **First name** en **Last name** — uw naam zoals deze in DocBits moet verschijnen.
2. **E-Mail** — uw zakelijke e-mailadres. Dit is uw inlognaam.
3. **Password** en **Confirm password** — zie de wachtwoordregels hieronder. Een checklist onder het wachtwoordveld toont aan welke regels uw wachtwoord al voldoet.
4. Als de pagina een **reCAPTCHA**-widget toont, voltooi deze dan. De widget verschijnt alleen wanneer uw DocBits-implementatie botbeveiliging heeft ingeschakeld.
5. Vink het selectievakje aan om te bevestigen dat u akkoord gaat met de **Terms and Conditions**.
6. Klik op **Get Started**. Als u al een account heeft, klik dan onderaan op **Login** om terug te keren naar de inlogpagina. **Visit website** opent de DocBits-website voor productinformatie.

Gebruik het oogpictogram naast een wachtwoordveld om de ingevoerde tekens te tonen of te verbergen.

### Wachtwoordregels

Uw wachtwoord moet:

* tussen **8 en 20 tekens** lang zijn,
* minstens één **hoofdletter** en één **kleine letter** bevatten,
* minstens één **cijfer** bevatten,
* minstens één **speciaal teken** bevatten (`!@#$%^&*()_+=\[{]\};:,.<>?/\|~-`).

Alleen letters, cijfers en deze speciale tekens zijn toegestaan.

### Aanmelden met Google of Microsoft

In plaats van een wachtwoord kunt u op de knop **Google** of **Microsoft** klikken onder **Or sign up with**. DocBits maakt uw account aan via uw identiteitsprovider en u logt later op dezelfde manier in.

### Bevestig uw e-mailadres

Nadat u het formulier heeft verzonden, toont DocBits een bevestigingspagina en stuurt een **verificatie-e-mail** naar het door u ingevoerde adres. Open de e-mail en klik op de koppeling erin — deze brengt u naar een bevestigingspagina die uw adres verifieert. Als de e-mail niet aankomt, biedt de bevestigingspagina een optie om **opnieuw te verzenden**. Zodra het adres is geverifieerd, klikt u op **Sign in** en logt u in met uw e-mailadres en wachtwoord.

## Wachtwoord vergeten

DocBits slaat inlogwachtwoorden op als eenrichtingshashes met salt. Een bestaand wachtwoord kan niet uit de hash worden teruggehaald, dus met deze procedure stelt u een nieuw wachtwoord in. Zie [Veilige opslag van inloggegevens](../../security/secure-storage-of-credentials.md).

Als u uw wachtwoord bent vergeten:

1. Klik op het inlogscherm op **Forgot password?**.
2. Voer op de pagina **Forgot Password** uw **E-Mail** in en klik op **Reset Password**. Als er een reCAPTCHA-widget wordt getoond, voltooi deze dan eerst.

   <figure><img src="../../.gitbook/assets/dbdc-8-forget-password-native-nl-20261101.png" alt="Nederlands formulier Wachtwoord vergeten met een leeg E-mail-veld, niet-aangevinkte reCAPTCHA, Wachtwoord opnieuw instellen en Terug naar Inloggen"><figcaption><p>Vul uw E-mail in en kies Wachtwoord opnieuw instellen om een herstellink aan te vragen, of gebruik Terug naar Inloggen. Voltooi reCAPTCHA wanneer deze verschijnt.</p></figcaption></figure>

   Als u uw wachtwoord niet opnieuw wilt instellen, klik dan op **Back to Login** om terug te keren naar de inlogpagina.

3. DocBits e-mailt u een **koppeling om uw wachtwoord opnieuw in te stellen**. Open de e-mail en klik op de koppeling — deze opent de pagina voor het opnieuw instellen.
4. Voer uw **nieuwe wachtwoord twee keer** in. Dezelfde wachtwoordregels als bij de [registratie](#wachtwoordregels) gelden, en een checklist toont welke regels worden voldaan.
5. Klik op **Reset Password**. DocBits bevestigt de wijziging en brengt u terug naar het inlogscherm, waar u kunt inloggen met het nieuwe wachtwoord.

{% hint style="info" %}
Herstellinks verlopen na korte tijd. Als de koppeling niet meer werkt, herhaal dan de bovenstaande stappen om een nieuwe aan te vragen.
{% endhint %}

## Eerste wachtwoord voor door de beheerder aangemaakte accounts

Wanneer uw beheerder u als gebruiker toevoegt (zie [Gebruikers](../../administration-and-setup/settings/global-settings/groups-users-and-permissions/users/README.md)), ontvangt u een e-mail met uw inloggegevens en een koppeling om uw **eerste wachtwoord** in te stellen. De koppeling opent de pagina **Set Password**:

<figure><img src="../../.gitbook/assets/dbdc-8-set-password-native-nl-20261101.png" alt="Nederlands formulier Stel een wachtwoord in met de welkomsttekst, lege velden Wachtwoord en Bevestig wachtwoord, oogpictogrammen, Stel een wachtwoord in en Ga naar Inloggen"><figcaption><p>Eerste wachtwoord voor een door de beheerder aangemaakt account: vul Wachtwoord en Bevestig wachtwoord in en kies Stel een wachtwoord in. Ga naar Inloggen brengt u terug naar de inlogpagina.</p></figcaption></figure>

1. Klik op de koppeling in de uitnodigings-e-mail. De pagina begroet u met "Welkom bij DocBits! Je account is aangemaakt. Stel je wachtwoord in om te beginnen."
2. Voer uw wachtwoord twee keer in — dezelfde [wachtwoordregels](#wachtwoordregels) gelden.
3. Klik op **Set Password**. Daarna kunt u inloggen met uw e-mailadres en dit wachtwoord.

De oogpictogrammen tonen of verbergen wat u heeft ingevoerd. Als u stopt voordat u een wachtwoord instelt, brengt **Go to Login** u terug naar de inlogpagina.

De koppeling is gekoppeld aan uw account en werkt slechts één keer. Als deze verloopt voordat u deze gebruikt, vraag uw beheerder dan de uitnodiging opnieuw te versturen of gebruik **Forgot password?** met uw e-mailadres.
