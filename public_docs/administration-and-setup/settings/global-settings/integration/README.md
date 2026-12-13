# Integration & SSO

The **Integration & SSO** page is where administrators let other systems and identity providers connect to DocBits: **API keys** give scripts, your ERP or partner applications access without a user logging in, and **single sign-on (SSO)** lets your users sign in with the company login. Open it under **Settings → System & Administration → Integration & SSO**.

<figure><img src="../../../../.gitbook/assets/prior-t010-en.png" alt="Integration and SSO page with the sections API Key, ID, SSO Service Provider Settings and Identity Service Provider Settings"><figcaption><p>The Integration & SSO page.</p></figcaption></figure>

| Section on the page | What it is for | Details |
|---|---|---|
| **API Key** | Create, name, edit, revoke and delete the keys that other systems use to call the DocBits API | [API Key Management](api-key-management.md), [API Calls and Examples](api-calls-and-examples.md) |
| **ID** | Shows your **Org ID** and the **Sub Org ID** of the sub-organization you are working in. You need them when you contact support or when an integration asks for your organization | below |
| **SSO Service Provider Settings** | The DocBits values (Entity ID, SSO Url, SLO Url, certificate, metadata) that you give to your identity provider. Visible to administrators | [Configuring Single Sign-On (SSO)](configuring-single-sign-on-sso/README.md) |
| **Identity Service Provider Settings** | Where you enter the Tenant ID and upload the metadata XML of your identity provider. Visible to administrators | [Identity Service Provider Configuration](identity-service-provider-configuration.md) |

## ID

| Field | Description |
|-------|-------------|
| **Org ID** | Your organization's unique identifier. |
| **Sub Org ID** | The ID of the sub-organization that is currently selected. It changes when you switch the sub-organization. |

## Plan an integration

Before you configure an integration, identify which systems need to exchange data and which workflows you want to automate. Use one API key per system, so that you can switch one off without disturbing the others. See [API key management](api-key-management.md) and [Troubleshooting Common Issues](troubleshooting-common-issues.md).
