# Veelvoorkomende problemen oplossen

| Symptoom | Waarschijnlijke oorzaak en wat u doet |
| --- | --- |
| **Configure** slaat de identiteitsprovider niet op. | Er is geen metadatabestand geselecteerd. Selecteer eerst de XML van de identiteitsprovider met **Import**; een Tenant ID alleen is niet genoeg. |
| De configuratie wordt geaccepteerd maar de aanmelding mislukt. | Mogelijk hebt u de metadata van de DocBits-serviceprovider geüpload in plaats van de metadata van de identiteitsprovider. Exporteer de XML uit uw identiteitsprovider en importeer dat bestand. |
| De identiteitsprovider weigert het verzoek. | Vergelijk de Entity ID, SSO Url (assertion consumer-URL) en SLO Url bij de identiteitsprovider met de waarden in **SSO Service Provider Settings**. Elk adres moet volledig zijn, inclusief schema, host en pad. |
| De aanmelding werkt, maar de gebruiker belandt in de verkeerde organisatie of heeft de verkeerde toegang. | Controleer of het e-mailadres van de gebruiker in de identiteitsprovider overeenkomt met de DocBits-gebruiker en controleer de toewijzing van de gebruiker bij de identiteitsprovider. |
| SSO werkte eerder en werkt niet meer. | Het certificaat of de metadata van de identiteitsprovider is mogelijk verlopen of vernieuwd. Exporteer de actuele metadata en importeer die opnieuw. |
| Afmelden beëindigt de sessie bij andere toepassingen niet. | Single Log-Out werkt alleen als zowel de identiteitsprovider als DocBits het ondersteunen en hebben geconfigureerd. |

Kunt u de oorzaak niet vinden, houd dan uw beheerderssessie aan, noteer het tijdstip van de mislukte aanmelding en de gebruiker, en neem contact op met DocBits-support of de beheerder van uw identiteitsprovider.

Zie [Single Sign-On (SSO) configureren](configuring-single-sign-on-sso/README.md) voor de installatiehandleidingen.
