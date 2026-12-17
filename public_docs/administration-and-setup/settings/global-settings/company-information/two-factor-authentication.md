# Two-Factor Authentication (Admin)

## Overview

As an organisation administrator you can **require every member to use two-factor authentication (2FA)** when they log in with a password. When the requirement is on, a member who has not yet set up a second factor is guided through enrollment before they can finish signing in.

Single sign-on (SSO) logins — Google, Microsoft, SAML — are **exempt**: their identity provider already enforces its own MFA, so the requirement only affects password logins.

This setting lives in **Settings → Organization & Access → Company Information → Two-factor authentication** and is available to organisation administrators only. Members who log in with a password are affected; members who log in through SSO are not.

## Before you switch it on

* Open the **MFA adoption** panel (below) and see how many members already have a second factor. The fewer members who have one, the more people have to enrol at their next login.
* Tell your team in advance which methods they can choose (authenticator app, email code or passkey) and when the change takes effect.
* Make sure that the administrators who manage the requirement know how to enrol their own second factor.

## Require MFA for your organisation

1. Go to **Settings → Organization & Access → Company Information**.
2. Open the **Two-factor authentication** section.
3. Turn on **Require two-factor authentication for all members** and click **Save**.

<figure><img src="../../../../.gitbook/assets/company-two-factor-20261207.png" alt="Expanded Two-factor authentication section with the requirement switch and the MFA adoption panel"><figcaption><p>The Two-factor authentication section: the requirement switch and the adoption panel.</p></figcaption></figure>

Once saved, the requirement applies to every password login. From then on:

* A member **with** a second factor is challenged for it after their password, as usual.
* A member **without** a second factor is required to enrol one before they receive a session.
* SSO / social logins are unaffected.

{% hint style="warning" %}
Turning this on blocks password logins for members who have no second factor until they finish enrollment. Communicate the change to your team, and consider enabling it outside peak hours.
{% endhint %}

## MFA adoption report

Below the toggle, the **MFA adoption** panel shows how widely 2FA is used in your organisation before you enforce it:

* the overall **adoption percentage** and a progress bar,
* how many of your members have 2FA enabled (e.g. *0 of 74 members*),
* a per-factor breakdown — **Authenticator**, **Email**, and **Passkey**.

<figure><img src="../../../../.gitbook/assets/mfa-adoption-report.png" alt="The MFA adoption report"><figcaption><p>The MFA adoption report: overall percentage, enrolled members, and a per-factor breakdown.</p></figcaption></figure>

Use it to gauge readiness: drive adoption up first, then switch the requirement on with fewer members blocked at the enrollment step.

## What members see

A member who is required to enrol is sent to the 2FA setup on their next login and picks a method (authenticator app, email code, or passkey). The end-user steps are covered in [Two-Factor Authentication (2FA)](../../../../security/two-factor-authentication.md).

## Related security controls

The requirement complements protections that always apply once a user has 2FA on, such as single-use login codes, limits on failed attempts (an account is temporarily locked after too many failures) and automatic removal of trusted devices when a member changes the password.
