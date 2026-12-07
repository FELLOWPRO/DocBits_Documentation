# Twee-factor-authenticatie (Admin)

## Overzicht

Als organisatiebeheerder kunt u **elk lid verplichten om twee-factor-authenticatie (2FA) te gebruiken** wanneer ze met een wachtwoord inloggen. Wanneer de verplichting is ingeschakeld, wordt een lid dat nog geen tweede factor heeft ingesteld door de registratie geleid voordat het de aanmelding kan voltooien.

Single sign-on (SSO)-aanmeldingen — Google, Microsoft, SAML — zijn **vrijgesteld**: hun identiteitsprovider dwingt al zijn eigen MFA af, dus de verplichting geldt alleen voor wachtwoordaanmeldingen.

Deze instelling bevindt zich in **Instellingen → Organisatie & Toegang → Bedrijfsinformatie → Tweefactorauthenticatie** en is alleen beschikbaar voor organisatiebeheerders. Leden die met een wachtwoord inloggen worden erdoor getroffen; leden die via SSO inloggen niet.

## Voordat u het inschakelt

* Open het paneel **MFA-adoptie** (hieronder) en kijk hoeveel leden al een tweede factor hebben. Hoe minder leden er een hebben, hoe meer mensen zich bij hun volgende aanmelding moeten registreren.
* Vertel uw team vooraf welke methoden ze kunnen kiezen (authenticator-app, e-mailcode of passkey) en wanneer de wijziging ingaat.
* Zorg ervoor dat de beheerders die de verplichting beheren weten hoe ze hun eigen tweede factor registreren.

## MFA verplicht stellen voor uw organisatie

1. Ga naar **Instellingen → Organisatie & Toegang → Bedrijfsinformatie**.
2. Open de sectie **Tweefactorauthenticatie**.
3. Schakel **Vereis tweefactorauthenticatie voor alle leden.** in en klik op **Opslaan**.

<figure><img src="../../../../.gitbook/assets/prior-t001-nl.png" alt="Vereiste voor tweefactorauthenticatie binnen de organisatie. Het product gebruikt Wachtwoord bij de passkey-teller; deze teller gaat over geregistreerde passkeys."><figcaption><p>Vereiste voor tweefactorauthenticatie binnen de organisatie. Het product gebruikt Wachtwoord bij de passkey-teller; deze teller gaat over geregistreerde passkeys.</p></figcaption></figure>

Na het opslaan geldt de verplichting voor elke wachtwoordaanmelding. Vanaf dan:

* Een lid **met** een tweede factor wordt daar na het wachtwoord om gevraagd, zoals gebruikelijk.
* Een lid **zonder** een tweede factor moet er een registreren voordat het een sessie ontvangt.
* SSO-/social-aanmeldingen worden niet beïnvloed.

{% hint style="warning" %}
Door dit in te schakelen worden wachtwoordaanmeldingen geblokkeerd voor leden die geen tweede factor hebben, totdat ze de registratie voltooien. Communiceer de wijziging naar uw team en overweeg om deze buiten piekuren in te schakelen.
{% endhint %}

## MFA-acceptatierapport

Onder de schakelaar toont het paneel **MFA-adoptie** hoe breed 2FA in uw organisatie wordt gebruikt voordat u het afdwingt:

* het algehele **acceptatiepercentage** en een voortgangsbalk,
* hoeveel van uw leden 2FA hebben ingeschakeld (bijv. *0 van 74 leden*),
* een uitsplitsing per factor — **Authenticator**, **E-mail**, en **Passkey**.

<figure><img src="../../../../.gitbook/assets/mfa-adoption-report.png" alt="The MFA adoption report"><figcaption><p>Het MFA-acceptatierapport: algeheel percentage, geregistreerde leden, en een uitsplitsing per factor.</p></figcaption></figure>

Gebruik het om de gereedheid in te schatten: verhoog eerst de acceptatie en schakel daarna de verplichting in, zodat er minder leden bij de registratiestap worden geblokkeerd.

## Wat leden zien

Een lid dat zich moet registreren, wordt bij de volgende aanmelding naar de 2FA-instellingen gestuurd en kiest een methode (authenticator-app, e-mailcode, of passkey). De stappen voor de eindgebruiker worden beschreven in [Twee-factor-authenticatie (2FA)](../../../../security/two-factor-authentication.md).

## Gerelateerde beveiligingsmaatregelen

De verplichting vormt een aanvulling op beveiligingen die altijd gelden zodra een gebruiker 2FA heeft ingeschakeld, zoals eenmalige inlogcodes, limieten op mislukte pogingen (een account wordt tijdelijk vergrendeld na te veel mislukte pogingen) en automatische verwijdering van vertrouwde apparaten wanneer een lid het wachtwoord wijzigt.
