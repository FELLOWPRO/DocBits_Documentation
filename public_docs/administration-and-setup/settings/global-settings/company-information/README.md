# Company Information

## Video tutorial: Company, subscription and audit

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/company-subscription-audit-admin/v2/en.mp4" %}
Company information, subscription plan and audit logs in DocBits
{% endembed %}

The video shows the company information and preferences, the subscription plan, the login activity and the audit logs.

<figure><img src="../../../../.gitbook/assets/prior-i001-en.png" alt="Company Information page with the company identity, address, legal information and contact fields"><figcaption><p>Settings → Organization & Access → Company Information.</p></figcaption></figure>

**Company Information** holds the master data of your organisation and a few organisation-wide switches: how DocBits is delivered to you, whether a second sign-in factor is required, and whether the assistants are available. Open it under **Settings → Organization & Access → Company Information**. Select a section heading to expand or collapse it. Most sections can be changed by organisation administrators only, and every section with a form has its own **Save** button.

| Section | What it controls | Where it is described |
|---|---|---|
| Company Information | Name, address, legal identifiers, contact data | below |
| Company Preferences | How dates and amounts are displayed | [Company Preferences](company-preferences.md) |
| E-mail domains | Which sign-ins are assigned to this organisation automatically | below |
| Release Channel | Hotfixes only (Vesta) or new features after every release (Nova) | below |
| Two-factor authentication | Require a second sign-in factor for all members | [Two-Factor Authentication (Admin)](two-factor-authentication.md) |
| Assistants | Switches for the Settings assistant, the Validation assistant and the explainer voice-over | [Settings Assistant](../../settings-assistant/README.md) |

## Company information

This section contains your core company data, grouped into four areas. Only **Name** is required.

### Company Identity

* **Name** *(required)*: The legal name of your company.

### Address

* **Street + Number**: Your company's street address.
* **Postal Code**: ZIP or postal code.
* **City**: City name.
* **Country**: Select your country from the dropdown.

### Legal Information

* **Company ID**: A unique identifier for your company, used for integrations and internal reference.
* **Tax ID**: Your tax identification number for financial reporting.
* **Commercial Register ID**: Your commercial register number for legal documentation.

### Contact

* **Official Company Phone Number**: The primary phone number for your company.
* **E-Mail**: The main email address used for official communications.

After entering or updating any fields, click **Save** to apply your changes. The **?** icons beside the legal identifiers show extra field guidance.

## E-mail domains

Organization admins can open **Settings → Company Information → E-mail domains** to manage the domains used for automatic organization assignment. When someone signs in with Microsoft or Google and is not yet a member of an organization, DocBits can assign them to this organization if their e-mail address uses one of its listed domains. A domain can belong to only one organization.

<figure><img src="../../../../.gitbook/assets/company_email_domains_en.png" alt="Expanded E-mail domains section with an empty domain list, input field and Add domain button"><figcaption><p>The English E-mail domains section before a domain is added. Enter a company domain, then select Add domain.</p></figcaption></figure>

Enter the domain only, such as `example.com`, in the input and select **Add domain** or press Enter. The first domain becomes the primary domain. If more domains are listed, use **Make primary** on another row to change it, or the trash icon to remove a domain. Errors such as an invalid domain, a personal e-mail provider or a domain already assigned elsewhere appear under the input. **No domains assigned yet** means this organization has no domain rule.

Before adding a domain, check which organization should receive new sign-ins. To manage existing memberships, continue with [Users](../groups-users-and-permissions/users/README.md).

## Release Channel

The **Release Channel** section controls how this organization receives DocBits updates.

<figure><img src="../../../../.gitbook/assets/company_release_channel_en-20261010.png" alt="Expanded Release Channel section with the Vesta and Nova options"><figcaption><p>The Release Channel section. Vesta delivers hotfixes only, Nova delivers new features after every release (default).</p></figcaption></figure>

| Channel | You receive | Choose it when |
|---|---|---|
| **Vesta** | Hotfixes only | The organization should stay on a proven version for maximum stability |
| **Nova** (default) | New features after every release | You want new functionality with each release |

Only one channel is active at a time. The choice decides which updates reach the whole organization, so agree it with the people who run your DocBits processes before you change it. See [Release Notes](../../../../overview-and-basics/release-notes/README.md) for what each release contains.

## Two-factor authentication

The **Two-factor authentication** section lets an organisation administrator require every member to confirm a password sign-in with a second factor. Single sign-on (SSO) logins are exempt because the identity provider already enforces MFA. The **MFA adoption** panel shows how many members already use a second factor. Turning the requirement on blocks password logins for members without a second factor until they have enrolled one, so read [Two-Factor Authentication (Admin)](two-factor-authentication.md) first.

## Assistants

The **Assistants** section switches the assistants on or off for the whole organisation: the **Settings assistant** (a chat panel that answers questions about your settings), the **Validation assistant** (explains blocking fields inside a document and cannot change any setting) and the **Explainer voice-over** of the validation assistant, which is available only while the validation assistant is on. See [Settings Assistant](../../settings-assistant/README.md).

<figure><img src="../../../../.gitbook/assets/company_settings_assistant_en-20261010.png" alt="Expanded Assistants section with the Enable the settings assistant switch"><figcaption><p>The Assistants section with the switch for the settings assistant.</p></figcaption></figure>

## Related settings

* **Company Preferences** (date pattern and amount format): [Company Preferences](company-preferences.md).
* **App-Color** (the primary colour of the interface) is part of **Settings → Organization & Access → Appearance**: [Defining App Color](defining-app-color-in-company-settings.md) and [Appearance](../../appearance.md).
* **Subscription Plan and usage**: [Subscription Plan](../subscription-plan.md).
