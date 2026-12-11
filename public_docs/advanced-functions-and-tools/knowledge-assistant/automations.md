# Automations

An automation runs a task on a schedule, as you. You describe what to do and when, and the DocBits assistant runs it. The result and any pending approval reach you as notifications at the top right.

Typical uses: a weekly report on expiring certificates, a Monday list of contracts that end in the next 90 days, a digest of new documents in a knowledge base.

## The automation list

Open **Company Brain** → **Automations**. Each card shows the name, the schedule, for example "Every Mon at 07:00", and the status:

| Status | Meaning |
| --- | --- |
| **Paused** | The automation does not run on its own. |
| **Next** with a time | The next scheduled run. |
| **Ended** | A one-time schedule that has run. Run it now, or change the run time before you resume it. |

<figure><img src="../../.gitbook/assets/cb-automations-en.png" alt="Automations tab with cards of weekly schedules, each Every Mon at 07:00 and marked Paused, and a card New automation"><figcaption><p>The automation list. The weekly schedules of industry templates start as Paused.</p></figcaption></figure>

Each card has three icons: **run now** (play), **edit** (pencil) and **delete** (waste bin). **Run now** asks for confirmation and starts one extra run without changing the schedule.

## Create an automation from a sentence

1. Choose **New automation**.
2. Write what to do and when, for example: every Friday at 5 PM, summarize this week's updates to the product knowledge base.
3. Choose **Continue with assistant**. The assistant turns the text into an automation. Choose **Configure manually** to fill in the fields yourself.

<figure><img src="../../.gitbook/assets/cb-automation-describe-en.png" alt="Dialog Create a task with the assistant with the field Task description and the buttons Configure manually and Continue with assistant"><figcaption><p>The dialog "Create a task with the assistant".</p></figcaption></figure>

## The fields of an automation

| Field | What it does |
| --- | --- |
| **Name** | Shown in the list and in notifications. |
| **Task** | Say what to do, which sources to use and how to present the result. Name the agents that should do parts of it and their assignments. Nobody watches a run, so the assistant cannot ask you questions. |
| **Schedule** | **Hourly**, **Daily**, **Weekdays**, **Weekly**, **Monthly**, **Once** or a **Custom cron** with five fields. Runs are at least 5 minutes apart. The next runs are previewed. |
| **Timezone** | The schedule follows the clock of this time zone, including daylight saving time. |
| **Access** | **Read only**, **Ask first** or **Auto**. See [Approvals and access levels](approvals.md). |
| **Conversation** | Each run starts a new conversation, or all runs share one conversation so that the assistant sees earlier runs. |
| **Include the last successful result** | Starts each new conversation with the last result, for incremental summaries. |
| **If the last run is still going** | What happens when the next run is due while the previous one has not finished. |
| **Missed runs** | What to do with runs missed while the service was down. |
| **Approval wait** | A run that waits for an approval longer than this fails. |
| **Max run time** | A run that goes on longer is stopped. |
| **Enabled** | Switches the schedule on or off. |
| **Notify on success** | Also notify when a run succeeds. Failures, pending approvals and automatic pauses always notify you. |
| **Run model** | The built-in DocBits assistant runs every automation. You can choose another chat model or keep the default. |

## Automations of industry templates

Every industry template brings one weekly automation, for example a deadline report, with the schedule "Every Mon at 07:00". It starts as **Paused**. You switch it on with the field **Enabled** in the editor. The result appears in the history of the assistant. There is no e-mail delivery.

## Delete an automation

The waste bin stops a run in progress and deletes the runs, the conversations and the standing approvals of the automation. This cannot be undone.

## Limits

* An automation asks nobody questions while it runs. Changes that need approval pause it and notify you.
* The weekly reports of the templates are an automatic preselection, not a complete deadline list. Check the sources.
* In our tests the weekly overview ran successfully on manual start in eight of the nine industry templates. We checked the result for success and form, not every line for correctness.
