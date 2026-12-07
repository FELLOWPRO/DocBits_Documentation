# Managing Notifications

Open **Settings → Communication & Notifications → Email Notification** to see the rules of your organization. A rule connects a document status to an email template and a recipient. The example below shows a rule for invoices.

## Example: an invoice is ready for validation

Before creating a rule, prepare an email template for **Invoice** under **Settings → Communication & Notifications → Email Templates**. The template supplies the email subject and message.

1. Select **+ New** on the **Email Notification** page.
2. Enter a name such as **Invoice ready for validation**, select **Invoice** as the document type, and choose the prepared email template.
3. Choose **Ready for validation** as the status and **Medium** as the priority. Set **Time Unit** to **MINUTES** and **Delay** to **10**. The minimum delay for minutes is five.
4. Select **Send Email to Assigned User/Group**. Turn on **Do not Repeat** if the message should be sent only once. Review the recipient and timing, then select **Save**.

<figure><img src="../../../../.gitbook/assets/dbdc-164-example-form-en-20260930.png" alt="Filled notification rule for Invoice, Ready for validation, a ten minute delay, and the assigned user or group"><figcaption><p>The example rule opened for editing. Its values show when and to whom the notification is sent.</p></figcaption></figure>

The rule now appears in the list. Check the name, document type, status, delay, and recipient before you activate a rule. A rule that is not active shows **Activate** in its **Actions** menu.

<figure><img src="../../../../.gitbook/assets/dbdc-164-example-list-en-20260930.png" alt="Email Notification list with the example rule for Invoice"><figcaption><p>The rule appears in the list.</p></figcaption></figure>

## Edit, activate, or delete a rule

Open the row's **Actions** menu. **Edit** opens the rule and its current values. **Activate** enables an inactive rule; an active rule offers **Deactivate** instead. **Logs** opens the notification history of the rule: for each notification it lists the document name, the time it was triggered, the recipient and the status, so that you can check whether and when an email was sent for a document. **Delete** removes the rule after confirmation. Check recipients and timing before activating or changing a rule: a short delay combined with **Repeat** can lead to many emails for the same document.

<figure><img src="../../../../.gitbook/assets/dbdc-164-example-actions-en-20260930.png" alt="Actions menu of an inactive notification rule with Edit, Activate, Logs, and Delete"><figcaption><p>The available actions depend on whether the rule is active.</p></figcaption></figure>

If the list says **No Record Found!**, create a rule first. If the **Document Type** or email template list is empty, configure an active document type and a matching template before returning to this form.

For more on the initial setup, see [Configuring Notifications](configuring-notifications.md). If emails do not arrive as expected, see [Troubleshooting](troubleshooting.md).
