# Email Notification

<figure><img src="../../../../.gitbook/assets/email_notification.png" alt="Email Notification"><figcaption><p>The Email Notification page lists all notification rules of the organization.</p></figcaption></figure>

Email notifications tell people when a document has reached a certain status and stays there, for example when a document is ready for validation and nobody has picked it up. Each notification is a **rule** that connects a document type and a document status to an email template and a recipient.

You find the page under **Settings → Communication & Notifications → Email Notification**.

## How it works

1. Create an [email template](../e-mail-templates.md) for the document type. The template provides the subject and the message.
2. [Configure a notification rule](configuring-notifications.md): choose the document type, the template, the status, the delay and the recipient.
3. [Manage the rule](managing-notifications.md): activate, edit, deactivate, delete it or open its logs.

The email is sent after the selected delay if the document status has not changed in the meantime. The minimum delay is five minutes.

## In this section

* [Configuring Notifications](configuring-notifications.md): the fields of a rule, with tips for good rules.
* [Managing Notifications](managing-notifications.md): an example, and how to edit, activate and check rules.
* [Troubleshooting](troubleshooting.md): what to check if an email does not arrive.
