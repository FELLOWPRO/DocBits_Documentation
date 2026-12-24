# Single Sign-On (SSO) configureren

Met single sign-on melden uw gebruikers zich bij DocBits aan met hun bedrijfsaccount in plaats van met een apart DocBits-wachtwoord. DocBits fungeert als SAML-serviceprovider (SP); uw identiteitsprovider (IdP) staat borg voor de gebruiker. U configureert beide kanten: u geeft uw IdP de DocBits-waarden en u geeft DocBits de metadata van uw IdP.

U hebt beheerderstoegang nodig tot DocBits en tot uw identiteitsprovider. Alleen DocBits-beheerders zien de SSO-secties.

{% hint style="warning" %}
Houd een bestaande beheerdersaanmelding beschikbaar totdat een testgebruiker zich succesvol via SSO heeft aangemeld. Een onjuiste configuratie kan verhinderen dat gebruikers zich kunnen aanmelden.
{% endhint %}

{% hint style="success" %}
**Aanbevolen:** laat u begeleiden door de assistent. Die toont elke waarde, controleert het bestand van de provider, wacht op een testaanmelding en helpt u de aanmelding te beveiligen: [SSO instellen met de Instellingenassistent](set-up-sso-with-the-assistant.md).
{% endhint %}

## Kies uw identiteitsprovider

| Uw identiteitsprovider | Handleiding |
|---|---|
| Microsoft Entra ID | [Microsoft Entra SSO](sso-configuration/azure-sso.md) |
| Infor Ming.le Portal V1 (met Infor ERP / SAP of een oudere M3-interface) | [Infor Ming.le Portal V1](sso-configuration/v1.md) |
| Infor OS Portal V2 (het nieuwere Infor-portaal) | [Infor OS Portal V2](sso-configuration/v2.md) |
| Een andere SAML 2.0-identiteitsprovider | Volg de algemene stappen hieronder en [Configuratie van de identiteitsserviceprovider](../identity-service-provider-configuration.md) |

Als u niet zeker weet of uw Infor-tenant Ming.le Portal V1 of het nieuwere Infor OS Portal V2 gebruikt, vraag dit dan aan uw Infor-beheerder voordat u begint.

## De SSO-instellingen openen

Meld u als beheerder aan bij DocBits en open **Settings → System & Administration → Integration & SSO**. De pagina heeft twee SSO-secties: **SSO Service Provider Settings** (de DocBits-waarden voor uw IdP) en **Identity Service Provider Settings** (waar u de metadata van uw IdP uploadt).

<figure><img src="../../../../../.gitbook/assets/site-extra-sso-settings-nl.png" alt="SSO Service Provider Settings met de alleen-lezen velden Entity ID, SLO Url en SSO Url, een kopieerknop bij elk veld en de knoppen Download Certificate en Download Metadata"><figcaption><p>SSO Service Provider Settings. Gebruik de waarden van uw eigen organisatie.</p></figcaption></figure>

## Algemene stappen

1. **Lees de waarden van de DocBits-serviceprovider.** DocBits toont **Entity ID**, **SSO Url** en **SLO Url** als alleen-lezen waarden. Kopieer ze, of gebruik de SP-metadata, wanneer u de DocBits-toepassing bij uw IdP configureert. Vul geen vervangende waarden in deze DocBits-velden in. De **Entity ID** identificeert de serviceprovider; de **SSO Url** is het eindpunt dat het SAML-antwoord ontvangt (de Reply- of ACS-URL); de **SLO Url** is het eindpunt voor single logout. Verwar de SSO- en SLO-URL's niet.
2. **Download certificaat en metadata als uw IdP die nodig heeft.** **Download Certificate** en **Download Metadata** beschrijven DocBits als serviceprovider. Ze staan los van de IdP-metadata die u in stap 4 naar DocBits uploadt.
3. **Configureer de IdP.** Configureer DocBits bij uw IdP met de waarden uit stap 1 of de gedownloade SP-metadata. Gebruik de DocBits Tenant ID als uw provider die vereist.
4. **Upload uw IdP-metadata naar DocBits.** Exporteer de SAML-XML-metadata van de geconfigureerde toepassing uit uw IdP. Voer in **Identity Service Provider Settings** de **Tenant ID** in, selecteer het XML-bestand onder **Upload file** en klik op **Configure**. Upload hiervoor niet de gedownloade DocBits-SP-metadata.
5. **Test.** Controleer of een testgebruiker zich via de IdP bij DocBits kan aanmelden. Test single logout alleen als zowel uw IdP als DocBits dit ondersteunen en het aan beide kanten is geconfigureerd. Afmelden bij DocBits meldt de gebruiker op zichzelf niet af bij alle andere gekoppelde toepassingen.

## Aanbevelingen

* **Houd een werkende beheerdersaanmelding beschikbaar** terwijl u SSO configureert en test, en test met één toegewezen gebruiker voordat u iedereen overzet.
* **Beperk gebruikers tot SSO** zodra het werkt, als ze geen DocBits-wachtwoord meer mogen gebruiken. Zie [Aanmelden alleen via SSO](../../company-information/sso-only-sign-in.md).
* **Let op de vervaldatum van certificaat en metadata** bij uw identiteitsprovider. Exporteer na vernieuwing van het certificaat de nieuwe metadata en importeer die opnieuw onder Identity Service Provider Settings.
* **Behandel certificaten en metadata als vertrouwelijk** en bewaar ze op een plek die alleen beheerders kunnen bereiken.
* **Leg wijzigingen vast** aan de SSO-instellingen (wie, wanneer, welk metadatabestand), zodat u zo nodig kunt terugkeren naar de vorige configuratie.

## Gerelateerde pagina's

* [Configuratie van de identiteitsserviceprovider](../identity-service-provider-configuration.md)
* [Veelvoorkomende problemen oplossen](../troubleshooting-common-issues.md)
