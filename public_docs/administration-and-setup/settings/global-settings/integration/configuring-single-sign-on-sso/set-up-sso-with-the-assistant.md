---
description: >-
  Let the Settings Assistant guide you through the SSO set-up: values, files,
  a real test sign-in and, if you want, a stricter sign-in afterwards.
---

# Set Up SSO with the Settings Assistant

The Settings Assistant walks you through single sign-on (SSO) one step at a time. It shows the DocBits values you need at your identity provider, checks the file you get back, waits for a real test sign-in and then offers to secure the sign-in. You confirm each step you carry out at the provider. DocBits changes nothing before your click.

Prefer to do it by hand? See [Configuring Single Sign-On (SSO)](README.md).

## Before you start

* You are an administrator of your organisation in DocBits.
* You, or a colleague, have administrator access to the identity provider: Infor OS Portal V2, Infor Ming.le Portal V1, Microsoft Entra ID or another SAML 2.0 provider.
* You have a test user with the **same e-mail address** in DocBits and at the provider.

## Start the set-up

Open the Settings Assistant and ask, for example:

* "Set up SSO for us with Infor"
* "How do I connect Infor SSO?"
* "Users should only sign in with SSO"

Then click **Set up SSO step by step** below the answer.

<figure><img src="../../../../../.gitbook/assets/sso-assistant-chat-20261223.png" alt="Answer of the Settings Assistant to an SSO question with the button Set up SSO step by step"><figcaption><p>The assistant offers the guided set-up below its answer.</p></figcaption></figure>

You can also open **Settings → System & Administration → Integration & SSO** and click **Set up SSO with the assistant**. The quickest way: type `/sso` in the chat, and the set-up opens at once.

The assistant asks you to confirm what you did at the provider, and marks each finished step with a tick. Click a finished step to look at it again. You can stop at any time: the assistant continues at the step where you left off.

{% hint style="info" %}
If you see _SSO set-up is not available for this organisation yet_, use the [manual guide](README.md).
{% endhint %}

## Example: connect Infor OS Portal V2

In this example, Anna is the administrator of a demo company and Ben is the test user.

### 1. Choose the provider

Select **Infor OS Portal V2** and click **Next**. All following steps, field names and menu paths depend on this choice.

<figure><img src="../../../../../.gitbook/assets/sso-assistant-provider-20261223.png" alt="Provider selection with Infor OS Portal V2, Infor Ming.le Portal V1, Microsoft Entra ID and Another SAML provider"><figcaption><p>Choose the identity provider of your organisation.</p></figcaption></figure>

### 2. Get the values from DocBits

The assistant shows the **Entity ID**, the **SSO URL** and the **SLO URL** of your organisation, and offers the certificate and the metadata as files.

<figure><img src="../../../../../.gitbook/assets/sso-assistant-values-20261223.png" alt="DocBits values with Entity ID, SSO URL and SLO URL and the links Download certificate and Download metadata"><figcaption><p>The DocBits values and files for your provider.</p></figcaption></figure>

### 3. Create DocBits in Infor

The assistant names the menu path in Infor and lists each field with its value. Copy each value into the field with the same name and use the downloaded certificate as **Signing Certificate**. When the service provider is saved in Infor, click **Yes, created**.

<figure><img src="../../../../../.gitbook/assets/sso-assistant-register-20261223.png" alt="Table with the Infor fields, the DocBits value for each field and copy buttons, with the help text open"><figcaption><p>Each Infor field with its DocBits value. <strong>I need help</strong> opens an explanation.</p></figcaption></figure>

{% hint style="info" %}
The field names and menu paths are shown in English, as the provider uses them. Below each field you can read what it means.
{% endhint %}

### 4. Export the metadata in Infor

In Infor, open the saved service provider and choose **View → Export SAML Metadata**. Save the file and click **Yes, exported**.

### 5. Upload the metadata to DocBits

Enter the **Tenant ID** and choose the file from step 4. DocBits checks the file and shows the issuer, the sign-in address and the expiry date of the certificate. Click **Save metadata** when they are right.

<figure><img src="../../../../../.gitbook/assets/sso-assistant-upload-20261223.png" alt="Result of the file check with issuer, sign-in address and certificate expiry date, and the button Save metadata"><figcaption><p>DocBits checks the file before you save it.</p></figcaption></figure>

If you choose the wrong file, the assistant says so. The most common mix-up is the DocBits file from step 2:

<figure><img src="../../../../../.gitbook/assets/sso-assistant-wrong-file-20261223.png" alt="Message that the chosen file is the DocBits file from step 2 and that the provider's metadata is needed"><figcaption><p>The DocBits file was chosen instead of the Infor file.</p></figcaption></figure>

You can undo the upload for 15 minutes with **Undo**.

### 6. SSO domain

The SSO domain is the part of your users' e-mail addresses after the @, for example _company.com_. **DocBits enters and confirms it**, so this step does not hold you up. If the domain is missing, contact DocBits support.

### 7. Assign the test user

Give Ben access to DocBits in Infor and click **Yes, assigned**.

### 8. Test the sign-in

Copy the sign-in link and open it in a **private window**, so that your own session stays open. Ben signs in with the company login. The assistant notices the sign-in by itself.

<figure><img src="../../../../../.gitbook/assets/sso-assistant-test-20261223.png" alt="Test step with the sign-in link and the message that the assistant is waiting for the test sign-in"><figcaption><p>The assistant waits for a real sign-in.</p></figcaption></figure>

If no sign-in arrives within five minutes, the assistant lists the usual causes. See [If the test does not work](#if-the-test-does-not-work).

### 9. Add the portal tile (optional)

Only for Infor OS Portal V2: add DocBits as a tile. Use the normal DocBits address, not the SSO URL. If you do not need a tile, click **Continue (added or not needed)**.

### 10. Confirm the result

The assistant shows who signed in and when. If that is right, click **Yes, that fits**. SSO is now set up.

<figure><img src="../../../../../.gitbook/assets/sso-assistant-confirm-20261223.png" alt="Confirmation that SSO works, with the name of the test user and the time of the sign-in"><figcaption><p>The test sign-in arrived.</p></figcaption></figure>

## Secure the sign-in

After the confirmation, the assistant offers four points. Each one is optional.

| Point | What it does |
|---|---|
| **Emergency admins** | Shows which administrators can still sign in with a password. At least one must remain, so that you can reach DocBits if your provider is unavailable. |
| **Only SSO** | The selected users can no longer use a password. |
| **New users** | New users who sign in with SSO may only use SSO from the start. |
| **Two-factor requirement** | Users must set up two-factor sign-in. |

**Example.** Anna wants everybody except the emergency admins to use SSO only:

1. Under **Only SSO** she clicks **Switch**. The emergency admins are already ticked: a tick means that the user **keeps** the password.
2. She clicks **Preview**. The assistant lists every user who will be switched, and says why a user cannot be switched, for example because the user also belongs to another organisation.
3. She clicks **Yes, carry it out**.

<figure><img src="../../../../../.gitbook/assets/sso-assistant-secure-20261223.png" alt="The four points for a secure sign-in with a preview that switches two users to SSO only"><figcaption><p>The preview names each user before anything changes.</p></figcaption></figure>

{% hint style="warning" %}
Users you switch to SSO only are signed out at once. They then sign in through your identity provider.
{% endhint %}

You can take the change back for 15 minutes with **Undo**. After that, change single users as described in [SSO-Only Sign-In](../../company-information/sso-only-sign-in.md).

At the end, the assistant shows a summary of what is active and what is still open.

<figure><img src="../../../../../.gitbook/assets/sso-assistant-summary-20261223.png" alt="SSO summary with the number of SSO-only users, the emergency admins and the setting for new users"><figcaption><p>The summary at the end of the set-up.</p></figcaption></figure>

## Differences for other providers

| Provider | What is different |
|---|---|
| Infor Ming.le Portal V1 | The menu path in step 3 is **User Management → Security Administration → Service Provider**. There is no tile step. |
| Microsoft Entra ID | You create an enterprise application with SAML sign-in. In step 4 you download **Federation Metadata XML**. There is no tile step. |
| Another SAML provider | Field names can differ. Look for "IdP metadata" or "SAML metadata" to get the file for step 5. |

## If the test does not work

| Cause | What to do |
|---|---|
| The SSO URL and the SLO URL are swapped | Compare both fields at the provider with step 3. |
| The wrong file was uploaded | Click **Upload another metadata file** and choose the file from the provider. |
| The e-mail address is different | Use the same address for the user in DocBits and at the provider. |
| The user is not assigned | Give the user access to DocBits at the provider. |

## Related pages

* [Configuring Single Sign-On (SSO)](README.md)
* [SSO-Only Sign-In](../../company-information/sso-only-sign-in.md)
* [Settings Assistant: What the Chat Can Do](../../../settings-assistant/settings-assistant-chat.md)
