# Identity Service Provider Configuration

The **Identity Service Provider Settings** tell DocBits which identity provider (IdP) signs your users in. Configure them after you have registered DocBits at your IdP, because the IdP metadata file you need here is only available then. The section applies to every SAML provider, for example Microsoft Entra ID or Infor OS Portal.

**Where:** Settings → System & Administration → Integration & SSO → Identity Service Provider Settings. You need administrator access.

<figure><img src="../../../../.gitbook/assets/image (199).png" alt="Identity Service Provider Settings with the Tenant ID field, the Upload file row with Import button and the Configure button"><figcaption><p>Identity Service Provider Settings: Tenant ID, metadata file and Configure.</p></figcaption></figure>

## Fields

| Field | What to enter |
| --- | --- |
| **Tenant ID** | The tenant identifier of your identity provider, for example the Microsoft tenant ID or the Infor tenant ID. |
| **Upload file** | The SAML metadata XML exported from your identity provider. Use **Import** to select the file. |
| **Configure** | Uploads the file together with the Tenant ID and saves the configuration. |

## Steps

1. Register DocBits at your identity provider with the values from **SSO Service Provider Settings** (Entity ID, SSO Url, SLO Url, or the downloaded service provider metadata).
2. Export the SAML metadata XML of the identity provider.
3. In DocBits, enter the **Tenant ID**, select the XML file with **Import** and select **Configure**. A Tenant ID alone is not enough; select the file before you choose **Configure**.
4. Test the sign-in with one assigned user.

Do not upload the DocBits service provider metadata here. It describes DocBits, not your identity provider.

{% hint style="warning" %}
A wrong Tenant ID or metadata file can stop users from signing in through SSO. Keep an administrator session open while you configure and test, and test with one user before you inform everybody.
{% endhint %}

For the complete procedures see [Microsoft Entra SSO](configuring-single-sign-on-sso/sso-configuration/azure-sso.md) and [Infor OS Portal V2](configuring-single-sign-on-sso/sso-configuration/v2.md). General notes are in [Configuring Single Sign-On (SSO)](configuring-single-sign-on-sso/README.md) and [Troubleshooting Common Issues](troubleshooting-common-issues.md).
