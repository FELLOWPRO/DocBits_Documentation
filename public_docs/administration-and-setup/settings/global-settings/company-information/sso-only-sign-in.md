# SSO-Only Sign-In

## Overview

You can restrict individual users to **single sign-on (SSO)**. A restricted user signs in through your organisation's identity provider and can no longer use a DocBits password, a passkey, or a Microsoft, Google or LinkedIn sign-in.

You decide this per user. All other users keep their current ways to sign in, so at least one administrator can still reach DocBits if your identity provider is unavailable.

## Before you start

* Set up SAML for your organisation and test it with one user. See [Configuring Single Sign-On (SSO)](../integration/configuring-single-sign-on-sso/README.md). Without a SAML configuration, DocBits refuses the restriction.
* Prefer to be guided? The assistant takes you through the set-up and can switch several users at once: [Set Up SSO with the Settings Assistant](../integration/configuring-single-sign-on-sso/set-up-sso-with-the-assistant.md).
* Keep at least one administrator who can sign in without SSO. DocBits does not let you restrict the last one.
* You cannot restrict your own account, or a user who also belongs to another organisation. Sub-organisations of your own organisation do not count as another organisation.

## Restrict a user to SSO

1. Go to **Settings → Organization & Access → Users**.
2. Find the user and choose **Edit** in the row menu.
3. Tick **May only sign in through SSO** and click **Save**.

<figure><img src="../../../../.gitbook/assets/users-sso-only-dialog-20261223.png" alt="Edit User dialog with the option May only sign in through SSO ticked"><figcaption><p>The Edit User dialog with <strong>May only sign in through SSO</strong> ticked.</p></figcaption></figure>

{% hint style="warning" %}
Saving ends the user's current sessions. The user has to sign in again, through your identity provider.
{% endhint %}

The user list marks restricted users with **SSO only**.

<figure><img src="../../../../.gitbook/assets/users-sso-only-list-20261223.png" alt="User list with the SSO only label next to a user's name"><figcaption><p>The <strong>SSO only</strong> label in the user list.</p></figcaption></figure>

To lift the restriction, clear the option and save. The user can then sign in with a password again.

## Restrict new users automatically

DocBits can create an account when someone signs in through your identity provider for the first time. To restrict these new accounts to SSO from the start:

1. Go to **Settings → Organization & Access → Company Information**.
2. Open the **SSO-only sign-in** section.
3. Turn on **New users who sign in through SSO may only use SSO** and click **Save**.

<figure><img src="../../../../.gitbook/assets/company-sso-policy-20261223.png" alt="SSO-only sign-in section with the switch New users who sign in through SSO may only use SSO"><figcaption><p>The SSO-only sign-in section in Company Information.</p></figcaption></figure>

The switch does not change existing users.

## What restricted users see

* They click **Sign in with SSO** on the sign-in page and enter their work e-mail address. DocBits takes them to your identity provider.
* If they try to sign in with a password, DocBits tells them to use SSO.
* If they request a password reset, they receive an e-mail with a link to the SSO sign-in instead.

## Related pages

* [Modifying User Details](../groups-users-and-permissions/users/modifying-user-details.md)
* [Two-Factor Authentication (Admin)](two-factor-authentication.md)
