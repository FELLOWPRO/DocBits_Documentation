# Aanmelden alleen via SSO

## Overzicht

U kunt afzonderlijke gebruikers beperken tot **single sign-on (SSO)**. Een beperkte gebruiker meldt zich aan via de identiteitsprovider van uw organisatie en kan geen DocBits-wachtwoord, passkey of aanmelding via Microsoft, Google of LinkedIn meer gebruiken.

U bepaalt dit per gebruiker. Alle andere gebruikers houden hun huidige aanmeldmethoden, zodat ten minste één beheerder DocBits kan bereiken als uw identiteitsprovider niet beschikbaar is.

## Voordat u begint

* Stel SAML in voor uw organisatie en test het met één gebruiker. Zie [Single Sign-On (SSO) configureren](../integration/configuring-single-sign-on-sso/README.md). Zonder SAML-configuratie weigert DocBits de beperking.
* Liever begeleiding? De assistent leidt u door de configuratie en kan meerdere gebruikers tegelijk omzetten: [SSO instellen met de Instellingenassistent](../integration/configuring-single-sign-on-sso/set-up-sso-with-the-assistant.md).
* Houd ten minste één beheerder die zich zonder SSO kan aanmelden. De laatste kunt u in DocBits niet beperken.
* U kunt uw eigen account niet beperken, en ook geen gebruiker die tevens bij een andere organisatie hoort. Suborganisaties van uw eigen organisatie tellen niet als een andere organisatie.

## Een gebruiker beperken tot SSO

1. Ga naar **Instellingen → Organisatie & Toegang → Gebruikers**.
2. Zoek de gebruiker en kies **Bewerken** in het rijmenu.
3. Vink **Aanmelden is alleen mogelijk via SSO.** aan en klik op **Opslaan**.

<figure><img src="../../../../.gitbook/assets/users-sso-only-dialog-20261223-nl.png" alt="Venster Gebruiker bewerken met de optie voor aanmelden alleen via SSO aangevinkt"><figcaption><p>Het venster Gebruiker bewerken met de optie voor aanmelden alleen via SSO aangevinkt.</p></figcaption></figure>

{% hint style="warning" %}
Opslaan beëindigt de lopende sessies van de gebruiker. De gebruiker moet zich opnieuw aanmelden, via uw identiteitsprovider.
{% endhint %}

De gebruikerslijst markeert beperkte gebruikers met **alleen SSO**.

<figure><img src="../../../../.gitbook/assets/users-sso-only-list-20261223-nl.png" alt="Gebruikerslijst met het label alleen SSO naast de naam van een gebruiker"><figcaption><p>Het label <strong>alleen SSO</strong> in de gebruikerslijst.</p></figcaption></figure>

Om de beperking op te heffen, vinkt u de optie uit en slaat u op. De gebruiker kan zich daarna weer met een wachtwoord aanmelden.

## Nieuwe gebruikers automatisch beperken

DocBits kan een account aanmaken wanneer iemand zich voor het eerst via uw identiteitsprovider aanmeldt. Zo beperkt u deze nieuwe accounts vanaf het begin tot SSO:

1. Ga naar **Instellingen → Organisatie & Toegang → Bedrijfsinformatie**.
2. Open de sectie **Aanmelden alleen via SSO**.
3. Schakel **Nieuwe gebruikers die zich aanmelden via SSO kunnen alleen SSO gebruiken.** in en klik op **Opslaan**.

<figure><img src="../../../../.gitbook/assets/company-sso-policy-20261223-nl.png" alt="Sectie Aanmelden alleen via SSO met de schakelaar voor nieuwe gebruikers"><figcaption><p>De sectie Aanmelden alleen via SSO in Bedrijfsinformatie.</p></figcaption></figure>

De schakelaar wijzigt niets voor bestaande gebruikers.

## Wat beperkte gebruikers zien

* Ze klikken op de aanmeldpagina op **Aanmelden met SSO** en voeren hun zakelijke e-mailadres in. DocBits stuurt hen door naar uw identiteitsprovider.
* Als ze zich met een wachtwoord proberen aan te melden, verwijst DocBits hen naar SSO.
* Als ze een nieuw wachtwoord aanvragen, ontvangen ze in plaats daarvan een e-mail met een link naar de SSO-aanmelding.

## Gerelateerde pagina's

* [Gebruikersgegevens wijzigen](../groups-users-and-permissions/users/modifying-user-details.md)
* [Twee-factor-authenticatie (Admin)](two-factor-authentication.md)
