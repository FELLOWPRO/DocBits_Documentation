# Configuratie van identiteitsserviceprovider

De **Identity Service Provider Settings** vertellen DocBits welke identiteitsprovider (IdP) uw gebruikers aanmeldt. Configureer ze nadat u DocBits bij uw IdP hebt geregistreerd, omdat het IdP-metadatabestand dat u hier nodig hebt pas dan beschikbaar is. De sectie geldt voor elke SAML-provider, bijvoorbeeld Microsoft Entra ID of Infor OS Portal.

**Waar:** Settings → System & Administration → Integration & SSO → Identity Service Provider Settings. U hebt beheerderstoegang nodig.

<figure><img src="../../../../.gitbook/assets/docbits_edit_menu_option.png" alt="Identity Service Provider Settings met het veld Tenant ID, de rij Upload file met de knop Import en de knop Configure"><figcaption><p>Identity Service Provider Settings: Tenant ID, metadatabestand en Configure.</p></figcaption></figure>

## Velden

| Veld | Wat u invoert |
| --- | --- |
| **Tenant ID** | De tenant-identificatie van uw identiteitsprovider, bijvoorbeeld de Microsoft-tenant-ID of de Infor-tenant-ID. |
| **Upload file** | De SAML-metadata-XML die uit uw identiteitsprovider is geëxporteerd. Gebruik **Import** om het bestand te selecteren. |
| **Configure** | Uploadt het bestand samen met de Tenant ID en slaat de configuratie op. |

## Stappen

1. Registreer DocBits bij uw identiteitsprovider met de waarden uit **SSO Service Provider Settings** (Entity ID, SSO Url, SLO Url, of de gedownloade metadata van de serviceprovider).
2. Exporteer de SAML-metadata-XML van de identiteitsprovider.
3. Voer in DocBits de **Tenant ID** in, selecteer het XML-bestand met **Import** en selecteer **Configure**. Een Tenant ID alleen is niet genoeg; selecteer het bestand voordat u **Configure** kiest.
4. Test de aanmelding met één toegewezen gebruiker.

Upload hier niet de metadata van de DocBits-serviceprovider. Die beschrijft DocBits, niet uw identiteitsprovider.

{% hint style="warning" %}
Een onjuiste Tenant ID of een verkeerd metadatabestand kan verhinderen dat gebruikers zich via SSO aanmelden. Houd een beheerderssessie open terwijl u configureert en test, en test met één gebruiker voordat u iedereen informeert.
{% endhint %}

Voor de volledige procedures zie [Microsoft Entra SSO](configuring-single-sign-on-sso/sso-configuration/azure-sso.md) en [Infor OS Portal V2](configuring-single-sign-on-sso/sso-configuration/v2.md). Algemene opmerkingen staan in [Single Sign-On (SSO) configureren](configuring-single-sign-on-sso/README.md) en [Veelvoorkomende problemen oplossen](troubleshooting-common-issues.md).
