<!--
DRAFT CORE-7942. Text first; screenshots are placeholders (files under .gitbook/assets/approval-delegation/ must be replaced by real captures from the Local browser run).
Passages marked DRAFT-UNVERIFIED describe behaviour that is planned but not yet confirmed in code or UI. Check them in T15 before publishing and delete this block.
-->

# Approval delegation

Approval delegation lets another person decide your approvals while you are away. You choose the person and the days. DocBits checks that the person may really decide, and it records who decided for whom.

| If you are... | You can... | Go to |
| --- | --- | --- |
| An employee who approves documents | Plan your own deputy | [Plan your own deputy](approval-delegation.md#plan-your-own-deputy) |
| A team lead | See gaps in your team and set a deputy at short notice | [Cover a team member](approval-delegation.md#cover-a-team-member) |
| An administrator | Switch the feature on and manage who leads which team | [Set up delegation for your organisation](approval-delegation.md#set-up-delegation-for-your-organisation) |
| A deputy | Decide approvals for the person you cover | [Approve for someone else](approval-delegation.md#approve-for-someone-else) |

## What a deputy may do

* The deputy decides **exactly what you could decide**, no more. If you may not approve a document, your deputy may not either.
* The deputy needs **their own approval permission** for the same approval stage (first or second approval) of the document type.
* Delegation works for approvals that are **assigned to you personally**. An approval that is assigned to a group is never delegated; the members of the group keep deciding it.
* A delegation is limited to the days you choose. After the last day it ends by itself.
* Only one deputy can cover you on a given day. A second delegation for the same days is refused.
* Nobody can pass a delegation on. If your deputy is away or has a deputy, the delegation does not reach a third person.
* **Four-eyes rule:** a person who already decided a step of an approval round cannot decide another step of the same round. A deputy who decided for you cannot also decide a second step of that document directly in the same round.
* You can still decide your own approvals while a delegation is active. Nothing is reassigned; the documents stay assigned to you.

{% hint style="info" %}
Delegation does not change who the documents are assigned to and does not change the approval stages of your document types. It only allows the deputy to decide on your behalf during the chosen days.
{% endhint %}

## Plan your own deputy

You need the **Delegation** feature to be switched on for your organisation (see [Set up delegation for your organisation](approval-delegation.md#set-up-delegation-for-your-organisation)). If you do not see **My delegation** in the menu, ask your administrator.

1. Open the user menu and choose **My delegation**. You can also use the delegation button in the dashboard header.

   <figure><img src="../../.gitbook/assets/approval-delegation/approval-delegation-menu-entry-en.png" alt="User menu with the My delegation entry and the delegation button in the dashboard header"><figcaption><p>My delegation in the user menu.</p></figcaption></figure>

2. The **Delegations** page opens on the tab **My delegation**. It shows a calendar with the people who cover you and the people you cover. Choose **Set up delegation**.

   <figure><img src="../../.gitbook/assets/approval-delegation/approval-delegation-page-calendar-en.png" alt="Delegations page with the My delegation tab and a calendar showing one planned deputy"><figcaption><p>The calendar of your delegations.</p></figcaption></figure>

3. In the dialog **Set up deputy**, choose the days. Use a **Quick choice** (**Today**, **From now · 3 days**, **Next week**) or enter the **First day** and the **Last day**.

   <figure><img src="../../.gitbook/assets/approval-delegation/approval-delegation-dialog-quick-en.png" alt="Set up deputy dialog with the quick choices, first day, last day and the time zone note"><figcaption><p>Choose the days.</p></figcaption></figure>

4. Choose the **Delegate**. Search for a person by name. DocBits proposes the person you used last (**Recently used**) and marks a recommended person. People who cannot cover you are not selectable and show the reason, for example that they are away themselves.

5. Check the preview below the list. It shows how many of your days the person covers, how many approvals are open for you now, and the reason for every day that is not covered.

   <figure><img src="../../.gitbook/assets/approval-delegation/approval-delegation-dialog-preview-en.png" alt="Dialog with a chosen deputy and the preview of covered days and open approvals"><figcaption><p>The preview shows what the delegation covers before you save.</p></figcaption></figure>

6. Select **Save deputy**. If the first day is today or earlier, the button reads **Activate now**; for a later first day it reads **Schedule for** followed by the date.

You can save a delegation that covers only some of your days. You cannot save one that covers none, and you cannot save one that overlaps another delegation of yours.

### Time zone and last day

* A delegation always covers **whole days**. The last day is included.
* It starts at the beginning of the first day and ends at the beginning of the day after the last day, in the time zone shown in the dialog (**Time zone: ...**).
* Daylight-saving changes do not shift your days.

### When a person cannot be chosen

The dialog tells you why. The most common reasons:

| Message | What to do |
| --- | --- |
| This person is away for this period. | The person has their own delegation in these days. Choose someone else or other days. |
| This account is not active. | The person is no longer active in your organisation. |
| This person has no permission for this approval stage. | The person lacks the approval permission. Ask your administrator. |
| A delegation already exists for this period. | Change or cancel the existing delegation first. |
| This person cannot take over: they already approve the same step (four-eyes rule). | Choose a person who does not approve the same step. |

<figure><img src="../../.gitbook/assets/approval-delegation/approval-delegation-dialog-unavailable-en.png" alt="Delegate list with a person marked as unavailable and the reason shown"><figcaption><p>A person who cannot cover you shows the reason.</p></figcaption></figure>

### Change, extend or end a delegation

The list **My delegations** shows each delegation as **Active**, **Planned** or **Ended**.

* **Extend** moves only the last day.
* **Change** changes the days or the scope. The deputy cannot be changed: to name another person, cancel the delegation and set up a new one. Every change is recorded in the history.
* **I'm back** ends an active delegation immediately. From then on your deputy can no longer decide for you.
* **Cancel** removes a planned delegation.

<figure><img src="../../.gitbook/assets/approval-delegation/approval-delegation-my-list-en.png" alt="List of my delegations with the actions Extend, Change and I'm back"><figcaption><p>Extend, change or end a delegation.</p></figcaption></figure>

If someone else changed the same delegation in the meantime, DocBits refuses your change and asks you to reload the list.

## Cover a team member

A **team lead** is a person whom an administrator has assigned to a group or to individual members. A team lead can set and change delegations for these members. Administrators can do this for everyone.

<!-- DRAFT-UNVERIFIED: the "My team" tab exists in the UI only as a placeholder with sample data (admins only) at the time of writing. The text below describes the planned live view. The backend (GET /approval-delegations/team) returns, per member, the covered and uncovered days and the delegations, never document data. -->

1. Open **Delegations** and choose the tab **My team**. Each member has a row with their delegations. Days without a deputy are marked as a gap and counted (**Uncovered today**).

   <figure><img src="../../.gitbook/assets/approval-delegation/approval-delegation-team-calendar-en.png" alt="My team tab with one row per member and one marked gap"><figcaption><p>My team shows who is covered and where a gap is.</p></figcaption></figure>

2. Use the search, the group and the status filters (**Deputy active**, **Uncovered**) to find the people you need.

### A team member is ill: close the gap

1. In the row of the person, select **+ Deputy** on the gap.
2. In the dialog **Deputy for** the person, choose the days and a deputy. DocBits applies the same checks as for a self-planned delegation.
3. Select **Activate now**. The delegation is active immediately.

   <figure><img src="../../.gitbook/assets/approval-delegation/approval-delegation-team-activate-en.png" alt="Dialog Deputy for a team member with the Activate now button"><figcaption><p>Activate a deputy for a team member.</p></figcaption></figure>

The delegation is marked as set by the team lead. The person it covers and the deputy can both see it in their own calendar.

### Nobody can cover: take over yourself

<!-- DRAFT-UNVERIFIED: the button label "Take over myself" and the label "Delegation by team lead" are not in the UI yet. The backend supports it: POST /approval-delegations with emergency=true, source team_lead_fallback, delegate must be the caller, only for a lead or an administrator, never for oneself. -->

If no person qualifies, a team lead can take over the approvals of a team member for the period. The team lead then becomes the deputy.

1. In the row of the person, select **Take over myself**.
2. Check the preview and confirm.

The delegation is marked as **Delegation by team lead**. All checks still apply to you, including the four-eyes rule: if you already decided a step of the same document in the same round, you cannot decide another one.

<figure><img src="../../.gitbook/assets/approval-delegation/approval-delegation-team-takeover-en.png" alt="Take over myself confirmation with preview"><figcaption><p>A team lead takes over for a member.</p></figcaption></figure>

Who may change or end a delegation: the covered person, the team lead of that person as of now, and administrators. The deputy never can, not even a team lead who became the deputy.

## Set up delegation for your organisation

**Administrators** do two things.

1. **Switch the feature on.** Delegation is controlled by the organisation preference `APPROVAL_DELEGATION_ENABLED`. It is off by default. While it is off, no menu entry appears and approvals behave exactly as before. Switch it on only after you have checked the approval permissions of the people who will act as deputies.

   <!-- DRAFT-UNVERIFIED: location of the switch in the UI is not yet decided. -->

   <figure><img src="../../.gitbook/assets/approval-delegation/approval-delegation-admin-switch-en.png" alt="Organisation setting that switches approval delegation on"><figcaption><p>The organisation switch for approval delegation.</p></figcaption></figure>

2. **Assign team leads.** Who leads which team is a separate assignment: a person can lead a **group** or **individual members**, for a period. This assignment only lets the lead see and manage delegations of their team. It gives **no access to documents** and no approval permission.

   <!-- DRAFT-UNVERIFIED: at the time of writing the assignment exists in the database and the service layer but there is no screen or API route to maintain it. -->

Deputies need the approval permission for the stage they will decide. See [Groups, users and permissions](../../administration-and-setup/settings/global-settings/groups-users-and-permissions/README.md) and [Configure and test invoice approvals](../../administration-and-setup/settings/global-settings/document-types/more-settings/approval/README.md).

## Approve for someone else

<!-- DRAFT-UNVERIFIED: the inbox "For others" and the banner "You approve for ..." are not in the code of this branch (visibility of the documents for the deputy is a later work package). The decision itself works as described. -->

If you are a deputy, the approvals you cover appear in your dashboard under **For others**. You can filter them by the person you cover.

<figure><img src="../../.gitbook/assets/approval-delegation/approval-delegation-inbox-for-others-en.png" alt="Dashboard filter For others with approvals of a covered person"><figcaption><p>Approvals you cover appear under For others.</p></figcaption></figure>

1. Open the approval. A banner tells you for whom you decide and for which stage.

   <figure><img src="../../.gitbook/assets/approval-delegation/approval-delegation-approval-banner-en.png" alt="Approval screen with the banner You approve for a person"><figcaption><p>The banner names the person you decide for.</p></figcaption></figure>

2. Review the document as usual and approve, reject or put it on hold, with a note.
3. Check the approval history. It shows you as the deciding person and the covered person as the person you acted for.

   <figure><img src="../../.gitbook/assets/approval-delegation/approval-delegation-history-en.png" alt="Approval history entry showing that a deputy decided for another person"><figcaption><p>The history names both people.</p></figcaption></figure>

If DocBits refuses your decision, the message says that the delegation does not cover this step. Typical reasons are that the delegation ended, the approval is a group approval, the document type, amount or action is outside the delegation, or you already decided another step of the same round. If someone decided the same step a moment earlier, you see that the step was already decided; reload the document.

## What is recorded

* The approval keeps **you as the deciding person**. The covered person is recorded in additional fields; the field that names the approver in the approval list and in exports stays the person who decided.
* The approval entry also records the covered person, the delegation and its version, who set it up (the person themself, a team lead or an administrator), the approval round and stage.
* Every change to a delegation (created, changed, extended, ended) and every decision made under it is stored in an audit trail that cannot be edited.
* The audit trail contains no free text and no document content.

## Frequently asked questions

**Does my deputy see all my documents?** No. A deputy decides only the approvals that are assigned to you personally and that match the delegation.

**Can I delegate group approvals?** No. A group approval stays with the members of the group.

**Can I name two deputies for the same days?** No. One deputy covers a given day.

**Can my deputy pass my approvals on?** No. A delegation is never passed on.

**What happens when the last day is over?** The delegation ends by itself. You do not have to do anything.

**What if I return earlier?** Select **I'm back** in your list of delegations.

**Can a team lead read documents of the team?** No. The team view shows only who is covered and for how many days.

**I do not see My delegation.** The feature is switched off for your organisation. Ask your administrator.

## Related pages

* [Approve or reject an invoice](approve-or-reject-invoices.md)
* [Configure and test invoice approvals](../../administration-and-setup/settings/global-settings/document-types/more-settings/approval/README.md)
* [Document tasks](tasks.md)
* [User Configuration Options](user-configuration-options.md)
