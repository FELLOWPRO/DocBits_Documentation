# Approval delegation

> **Preview · V2612 availability pending**

While you are away, a deputy can approve documents for you. The documents stay assigned to you. You can still approve them yourself.

## Example of planned leave

Select Monday through Friday. Your deputy can still approve on Friday. The permission ends automatically on Saturday. If you return on Thursday, revoke the rule in the calendar and check the history for completed approvals.

## Find your delegations

Open **Delegations** in the sidebar to go straight to **My delegation**. For team leads and administrators, the **Delegations** group contains two entries, **My delegation** and **My team**. In the collapsed sidebar, a single icon opens the flyout menu.

Use the sitemap search `/sitemap?q=Vertretung` to find the pages available to your role. If the entry is missing, ask your organisation administrator whether delegation is enabled.

![Delegations flyout in the collapsed sidebar](../../.gitbook/assets/approval-delegation/approval-delegation-menu-entry-en.png)

<figure><img src="../../.gitbook/assets/approval-delegation/delegation-cal-dec26-en.png" alt="My delegation in December. Each bar shows a period of cover. Select a bar to see the details."><figcaption><p>My delegation in December. Each bar shows a period of cover. Select a bar to see the details.</p></figcaption></figure>

## Plan your own deputy

1. On **My delegation**, select **Set up delegation**. The **Represented person** field is fixed to **You**.
2. Choose one **Period**. It covers whole days in the time zone shown, including the last day. The calendar stays open after you choose the last day so you can correct the period until you select another field. Open the dialog again to add another period.
3. Under **Delegate**, search by name and select an available person.
4. Check the preview. **Currently open: N** shows the number of open approvals only if the period includes today. Zero counts are omitted. The preview does not predict future counts.
5. Select **Save deputy**. Delegation ends automatically after the last day.

![New delegation with email enabled](../../.gitbook/assets/approval-delegation/approval-delegation-dialog-preview-en.png)

Only one deputy can cover you on any given day. If periods overlap, DocBits shows the existing deputy’s name and dates when the rule is available. Select **Open the existing delegation** or change the dates.

### Notices and comments

On **My delegation**, look for the **Notices** card. A dot in the sidebar indicates unread notices. There is no separate notification bell for delegations.

{% hint style="info" %}
To notify your delegate by email, select the email option before saving. It is off by default. Your delegate receives a message when you save and a reminder on the first day. Both messages can include your note. If the delegation starts today, both messages can arrive today.
{% endhint %}

### Change or revoke a delegation

Open the calendar entry. Use the pencil icon (**Edit this delegation**) to adjust the dates. For your own delegation, the copy icon (**Copy to new dates**) keeps the deputy and settings and asks only for the first and last day. If you return early, use the trash icon (**Delete this delegation**). The person being covered, their current team lead and organisation administrators can manage the rule. The deputy cannot change or revoke it.

## Approve for someone else

{% hint style="info" %}
Hover over the orange delegation icon on the dashboard to see who you are covering for. Click it to filter the list to open approvals you can act on for those people. Click again to clear the filter. If all your delegations start in the future, the icon is grey. Clicking it keeps you on the dashboard and shows an empty list until the first delegation starts. Use the sidebar to manage delegations.
{% endhint %}

![Dashboard filtered by two people](../../.gitbook/assets/approval-delegation/approval-delegation-inbox-for-others-en.png)

1. Open the document with your own account. Check the approval form for the person you cover and the approval stage.
2. Review the document. As a deputy, you can only **Approve** or **Approve And Correct**. You cannot reject, put on hold or reject with corrections.
3. Check the approval history. It records you as the decision maker and names the person you covered.

![Approval history showing the deputy and the person covered](../../.gitbook/assets/approval-delegation/approval-delegation-history-en.png)

### When delegation does not apply

* Only personally assigned steps can be delegated. A group step stays with the group even if it also names a person.
* The person you cover must be authorised to approve the step. You need permission for the same stage and document type. You cannot pass the delegation on.
* The server enforces the **four-eyes rule**. If you already decided a step in this approval round for the document, you cannot approve another as a deputy. After approving as a deputy, you cannot decide another step directly in the same round either.
* If the server cannot verify an amount limit or currency, it refuses delegated approval. The decision process currently reads neither value. Rules with either restriction therefore cover **no documents**.

{% hint style="warning" %}
A cached view may show a new delegation only after the cache expires. Reload the view then. No fixed waiting time has been confirmed.
{% endhint %}

## Cover a team member

1. Open **Delegations > My team > Calendar**. Team leads see their branch of the hierarchy. Organisation administrators see the whole organisation. The calendar shows four weeks at a time.
2. Search by name or choose a team lead under **Scope** to see that lead’s branch. Use **Status** to show, for example, people with or without a deputy.
3. Select the first day in the person’s row. Set the period and choose a deputy. Select **Activate now** or, for a future start, **Schedule for …**.

![Four-week team calendar with Scope and Status filters](../../.gitbook/assets/approval-delegation/approval-delegation-team-calendar-en.png)

{% hint style="warning" %}
**Without deputy** does not automatically mean **Uncovered today**. A gap requires a confirmed absence today and no effective cover. There is currently no absence source connected in production. Without this data, the gap view shows no cases. Check known absences against the calendar yourself.
{% endhint %}

## Set up delegation for your organisation

Only organisation administrators can turn delegation on or off. It is off by default.

1. Open **Settings > Company Information**.
2. Expand **Delegation in the approval workflow** and turn on **Enable delegations**.

![Delegation switch under Company Information](../../.gitbook/assets/approval-delegation/approval-delegation-admin-switch-en.png)

Turning the feature off hides the menu entries and pages. Saved rules remain in place. DocBits checks approvals as it did before you enabled delegation. Nobody can approve as a deputy.

### Edit the hierarchy in the org chart

As an organisation administrator, open **Delegations > My team > Org chart > Cards**. The assignment lets a lead manage delegations for their team. It grants no document access or approval rights.

If your organisation has enabled the settings assistant, you can open it as an organisation admin in your own delegation view, in My team and in the org chart. Ask how to assign a manager, use group suggestions or import a CSV file. You make the changes in the chart yourself.

* **Place a card.** Drag a person from **Without manager** onto an empty part of the chart. Drag the card to reposition it. Only your browser saves the position for your account and organisation. Drop the card onto the manager’s card to save the reporting line for the team.
* **Connect two people.** Drag a line from the bottom connection point on the manager’s card to the top point on the team member’s card. You can also start at the top of the team member’s card and drag to the manager.
* **Remove a connection.** Select the line and click **×**. Select **Undo** to restore it.
* **Assign people.** Drag a person from **Without manager** onto the manager’s card. To assign several people, select their names, choose **Assign selection** and search for the manager.

DocBits rejects assignments that create a cycle, exceed the maximum hierarchy depth or give someone more than one direct manager. Use **Import CSV** or **Suggest from groups** under **Set up organisation** as a starting point. Review the assignments before applying them.

<figure><img src="../../.gitbook/assets/approval-delegation/delegation-org-dec26-en.png" alt="My team in the org chart. Lines show who reports to whom. People without a manager are listed on the left."><figcaption><p>My team in the org chart. Lines show who reports to whom. People without a manager are listed on the left.</p></figcaption></figure>

## Related pages

* [Approve or reject an invoice](approve-or-reject-invoices.md)
* [Configure and test invoice approvals](../../administration-and-setup/settings/global-settings/document-types/more-settings/approval/README.md)
* [User Configuration Options](user-configuration-options.md)