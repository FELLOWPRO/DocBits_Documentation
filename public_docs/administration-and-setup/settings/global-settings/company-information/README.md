# Company Information

## Video tutorial: Company, subscription and audit

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/company-subscription-audit-admin/v2/en.mp4" %}
Company information, subscription plan and audit logs in DocBits
{% endembed %}

The video shows the company information and preferences, the subscription plan, the login activity and the audit logs.

<figure><img src="../../../../.gitbook/assets/company-information-page-20261207.png" alt="Company Information page with the sections Company Information, Company Preferences, E-mail domains, Release Channel, Two-factor authentication and Assistants"><figcaption><p>Settings → Organization & Access → Company Information. Only the first section is open when the page loads.</p></figcaption></figure>

**Company Information** holds the master data of your organisation and a few organisation-wide switches: how DocBits is delivered to you, whether a second sign-in factor is required, and whether the assistants are available. Open it under **Settings → Organization & Access → Company Information**. Select a section heading to expand or collapse it; only the first section is open when the page loads, and a documentation link icon in each section header leads to this page. The first two sections are available to everyone who can open the page; E-mail domains, Release Channel, Two-factor authentication and Assistants are shown to organisation administrators only. Sections with a form (Company Information, Company Preferences, Release Channel, Two-factor authentication) have their own **Save** button; E-mail domains and Assistants save each action immediately.

The colour of the interface (App-Color) and the subscription plan are **not** part of this page any more: see [Related settings](#related-settings).

| Section | What it controls | Where it is described |
|---|---|---|
| Company Information | Name, address, legal identifiers, contact data | below |
| Company Preferences | How dates and amounts are displayed | [Company Preferences](company-preferences.md) |
| E-mail domains | Which sign-ins are assigned to this organisation automatically | below |
| Release Channel | Hotfixes only (Vesta) or new features after every release (Nova) | below |
| Two-factor authentication | Require a second sign-in factor for all members | [Two-Factor Authentication (Admin)](two-factor-authentication.md) |
| SSO-only sign-in | Restrict new SSO users to single sign-on | [SSO-Only Sign-In](sso-only-sign-in.md) |
| Assistants | Switches for the Settings assistant, the Validation assistant and the explainer voice-over | [Settings Assistant](../../settings-assistant/README.md) |

## Company information

This section contains your core company data, grouped into four areas. Only **Name** is required; leaving it empty shows "This field is required".

### Company Identity

* **Name** *(required)*: The legal name of your company.

### Address

* **Street + Number**: Your company's street address.
* **Postal Code**: ZIP or postal code.
* **City**: City name.
* **Country**: Select your country from the dropdown.

If you select **United States**, the address fields change to **City**, **State** and **Zip Code** instead of **Postal Code** and **City**.

### Legal Information

* **Company ID**: An internal identifier for your company (the **?** tooltip reads "Internal company identifier").
* **Tax ID**: Your tax identification number.
* **Commercial register ID**: Your commercial register identification number.

### Contact

* **Official Company phonenumber**: The primary phone number for your company.
* **E-Mail**: The main email address used for official communications. DocBits checks the format and shows "Email is invalid" if it does not look like an e-mail address.

After entering or updating any fields, click **Save** to apply your changes. A message confirms "Company information updated successfully". The **?** icons beside the legal identifiers show short field guidance.

## E-mail domains

Organisation administrators can open **Settings → Organization & Access → Company Information → E-mail domains** to manage the domains used for automatic organization assignment. When someone signs in with Microsoft or Google and is not yet a member of an organization, DocBits can assign them to this organization if their e-mail address uses one of its listed domains. A domain can belong to only one organization.

<figure><img src="../../../../.gitbook/assets/company_email_domains_en.png" alt="Expanded E-mail domains section with an empty domain list, input field and Add domain button"><figcaption><p>The English E-mail domains section before a domain is added. Enter a company domain, then select Add domain.</p></figcaption></figure>

Enter the domain only, such as `example.com`, in the input and select **Add domain** or press Enter. The first domain you add becomes the primary domain (marked with a **Primary** badge). If more domains are listed, use **Make primary** on another row to change it, or the trash icon (**Remove domain**) to remove a domain. There is no Save button: every add, change and removal takes effect immediately. Errors appear under the input: "This is not a valid domain.", "Public e-mail domains (e.g. gmail.com) cannot be assigned." and "This domain is already assigned to an organisation." **No domains assigned yet** means this organization has no domain rule.

Before adding a domain, check which organization should receive new sign-ins. To manage existing memberships, continue with [Users](../groups-users-and-permissions/users/README.md).

## Release Channel

The **Release Channel** section (organisation administrators only) controls how this organisation receives DocBits updates. At the top it shows the version your organisation currently runs ("This organisation currently runs API v…") together with its channel badge.

<figure><img src="../../../../.gitbook/assets/company-release-channel-20261207.png" alt="Expanded Release Channel section with the current version banner and the Vesta and Nova options"><figcaption><p>The Release Channel section with the version banner. Vesta delivers hotfixes only, Nova delivers new features after every release.</p></figcaption></figure>

| Channel | You receive | Choose it when |
|---|---|---|
| **Vesta** | Hotfixes only | The organisation should stay on a proven version for maximum stability |
| **Nova** | New features after every release | You want new functionality with each release |

Select a channel and click **Save**. The change takes effect within a minute, and DocBits reloads the application (including your other open tabs) so that it uses the new channel. The choice applies to the whole organisation, so agree it with the people who run your DocBits processes before you change it. See [Release Notes](../../../../overview-and-basics/release-notes/README.md) for what each release contains.

{% hint style="warning" %}
In some environments the channel is locked. Both options are then greyed out, **Save** is disabled and the section shows "The release channel is locked for this environment right now. Contact support if you need to switch." Contact DocBits support in that case.
{% endhint %}

Some Appearance features (organisation themes) are only available on the Nova channel; see [Appearance](../../appearance.md).

## Two-factor authentication

The **Two-factor authentication** section lets an organisation administrator require every member to confirm a password sign-in with a second factor. Single sign-on (SSO) logins are exempt because the identity provider already enforces MFA. The **MFA adoption** panel shows how many members already use a second factor. Turning the requirement on blocks password logins for members without a second factor until they have set one up; they are guided through the enrolment at their next login. Read [Two-Factor Authentication (Admin)](two-factor-authentication.md) first.

## Assistants

The **Assistants** section (organisation administrators only) has three switches. Each switch saves immediately when you change it and shows a confirmation message; there is no Save button.

| Switch | What it does | Default |
|---|---|---|
| **Settings assistant** (*Enable the settings assistant*) | A chat in the settings area that reads your organisation's configuration and answers questions about it. A change is only made after an administrator has confirmed a preview. | Off |
| **Validation assistant** (*Enable the validation assistant*) | A chat in the document validation that explains which fields block the open document and why. Every user who can open a document can use it; it cannot change settings or values. | Off |
| **Explainer voice-over** (*Voice-over for explainer videos*) | Lets the explanations of the validation assistant play spoken narration. When off, explanations play silently with captions. | On, but the switch can only be changed while the validation assistant is on ("Enable the validation assistant to change this preference.") |

See [Settings Assistant](../../settings-assistant/README.md).

<figure><img src="../../../../.gitbook/assets/company-assistants-20261207.png" alt="Expanded Assistants section with the Settings assistant, Validation assistant and Explainer voice-over switches"><figcaption><p>The Assistants section with its three switches.</p></figcaption></figure>

## Related settings

* **Company Preferences** (date pattern and amount format): [Company Preferences](company-preferences.md).
* **App-Color** (the primary colour of the interface) is part of **Settings → Organization & Access → Appearance**: [Defining the App-Color](defining-app-color-in-company-settings.md) and [Appearance](../../appearance.md).
* **Subscription Plan and usage** have their own page under **Settings → Subscription Plan** (`/settings/subscriptions`): [Subscription Plan](../subscription-plan.md).

**Which organisation is active?** · [Operations and handover](../../../../practice/50-cases.md#set-9)
