# Troubleshooting

If an expected email does not arrive, work through the following table. Check the rule first, then the document, then the recipient.

| Symptom | Likely cause | What to do |
| --- | --- | --- |
| No email at all | The rule is not active. | In **Settings → Communication & Notifications → Email Notification**, open the **Actions** menu of the rule and select **Activate**. |
| No email for a document | The document never reached the status of the rule, or its type differs from the type of the rule. | Check the status and document type of the document against the rule. |
| Email arrives later than expected | The delay of the rule has not elapsed yet. The minimum delay is five minutes. | Check **Time Unit** and **Delay** of the rule. |
| No email although the delay has elapsed | The document status changed before the delay ended. The email is sent only if the status is unchanged after the delay. | Open the **Logs** of the rule to see which notifications were triggered. |
| The template cannot be selected in the rule | There is no email template for the document type. | Create a template for the document type under **Settings → Communication & Notifications → Email Templates**, then return to the rule. See [Email Templates](../e-mail-templates.md). |
| The recipient does not get the email | **Send Email to Assigned User/Group** is on, but nobody is assigned to the document, or the fixed email address is wrong. | Check the assignment of the document or the **Email Address** of the rule. Also ask the recipient to check the spam folder. |
| Too many emails | **Repeat** is on with a short delay. | Switch to **Do not Repeat** or lengthen the delay. |

## Check the logs

Open the **Actions** menu of the rule and select **Logs**. The log lists document name, trigger time, recipient and status of each notification. If the document does not appear in the log, the rule was not triggered for it. If it appears, the email was triggered, and the next step is to check the recipient address and the spam folder.
