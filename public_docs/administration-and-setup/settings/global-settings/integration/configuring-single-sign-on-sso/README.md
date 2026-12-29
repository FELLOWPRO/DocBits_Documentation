# Configuring Single Sign-On (SSO)

With single sign-on, your users sign in to DocBits with their company login instead of a separate DocBits password. DocBits acts as a SAML service provider (SP); your identity provider (IdP) vouches for the user. You configure both sides: you give your IdP the DocBits values, and you give DocBits the metadata of your IdP.

You need administrator access to DocBits and to your identity provider. Only DocBits administrators see the SSO sections.

{% hint style="warning" %}
Keep an existing administrator sign-in available until a test user has signed in through SSO successfully. A wrong configuration can prevent users from signing in.
{% endhint %}

## Choose your identity provider

| Your identity provider | Guide |
|---|---|
| Microsoft Entra ID | [Microsoft Entra SSO](sso-configuration/azure-sso.md) |
| Infor Ming.le Portal V1 (with Infor ERP / SAP or an older M3 interface) | [Infor Ming.le Portal V1](sso-configuration/v1.md) |
| Infor OS Portal V2 (the newer Infor portal) | [Infor OS Portal V2](sso-configuration/v2.md) |
| Another SAML 2.0 identity provider | Follow the general steps below and [Identity Service Provider Configuration](../identity-service-provider-configuration.md) |

If you are not sure whether your Infor tenant uses Ming.le Portal V1 or the newer Infor OS Portal V2, ask your Infor administrator before you start.

## Open the SSO settings

Sign in to DocBits as an administrator and open **Settings → System & Administration → Integration & SSO**. The page has two SSO sections: **SSO Service Provider Settings** (the DocBits values for your IdP) and **Identity Service Provider Settings** (where you upload your IdP's metadata).

<figure><img src="../../../../../.gitbook/assets/dbdc-46-sso-service-provider-en-20261103.png" alt="SSO Service Provider Settings with the read-only fields Entity ID, SLO Url and SSO Url, a copy button for each field, and the buttons Download Certificate and Download Metadata"><figcaption><p>SSO Service Provider Settings. Use the values of your own organisation.</p></figcaption></figure>

## General steps

1. **Read the DocBits service provider values.** DocBits shows **Entity ID**, **SSO Url** and **SLO Url** as read-only values. Copy them, or use the SP metadata, when you configure the DocBits application at your IdP. Do not enter replacement values into these DocBits fields. The **Entity ID** identifies the service provider; the **SSO Url** is the endpoint that receives the SAML response (the Reply or ACS URL); the **SLO Url** is the single logout endpoint. Do not mix up the SSO and SLO URLs.
2. **Download certificate and metadata if your IdP needs them.** **Download Certificate** and **Download Metadata** describe DocBits as the service provider. They are separate from the IdP metadata that you upload to DocBits in step 4.
3. **Configure the IdP.** At your IdP, configure DocBits with the values from step 1 or the downloaded SP metadata. Use the DocBits Tenant ID if your provider requires it.
4. **Upload your IdP metadata to DocBits.** Export the SAML XML metadata of the configured application from your IdP. In **Identity Service Provider Settings**, enter the **Tenant ID**, select the XML file under **Upload file** and click **Configure**. Do not upload the downloaded DocBits SP metadata in its place.
5. **Test.** Check that a test user can sign in to DocBits through the IdP. Test single logout only if both your IdP and DocBits support it and it is configured on both sides. Logging out of DocBits does not by itself log the user out of every other connected application.

## Restrict members to SSO-only sign-in

After SAML is configured you can stop members from signing in with a DocBits password, either for all new SSO users at once or for single members. Only organisation administrators see these options.

### Default for new SSO users

1. Open **Settings → Organization & Access → Company Information**.
2. Expand the **SSO-only sign-in** section. Its description reads: "Members restricted to SSO can only sign in through your identity provider. You restrict individual members in the user settings."
3. Switch **New users who sign in through SSO may only use SSO** on or off and click **Save**.

While your organisation has no SAML configuration, the switch is disabled and the section shows "Configure SAML for your organisation first."

### Restrict a single member

1. Open **Settings → Organization & Access → Users** and open the member for editing.
2. Tick **May only sign in through SSO** and click **Save**. The option only appears when SAML is configured for your organisation, and never for your own account, so you cannot lock yourself out.
3. While the option is ticked, the **Password** and **Confirm Password** fields are hidden and the dialog shows "This user signs in through SSO only and has no password sign-in."

In the user list such a member carries the **SSO only** badge next to the name. Clear the option first if you want to give the member a DocBits password again.

### What the member sees at sign-in

When a restricted member tries to sign in with an e-mail address and password, DocBits refuses the attempt and shows "Your account can only sign in through SSO." together with a **Sign in with SSO** button that starts the sign-in at your identity provider.

## Recommendations

* **Keep a working administrator sign-in** while you configure and test SSO, and test with one assigned user before switching everybody.
* **Watch the certificate and metadata expiry** at your identity provider. When the certificate is renewed, export the new metadata and import it again under Identity Service Provider Settings.
* **Treat certificates and metadata as confidential** and store them where only administrators can reach them.
* **Write down changes** to the SSO settings (who, when, which metadata file) so that you can return to the previous configuration if necessary.

## Related pages

* [Identity Service Provider Configuration](../identity-service-provider-configuration.md)
* [Troubleshooting Common Issues](../troubleshooting-common-issues.md)
