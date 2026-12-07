# Sign-ins (Activity & Audit)

The **Sign-ins** tab shows administrators when people signed in to DocBits, how they signed in, and which attempts failed. It replaces the former Login Analytics page; the old address `/settings/login-analytics` opens this tab.

> **Access:** Open **Settings → System & Administration → Activity & Audit** with an administrator account and choose the **Sign-ins** tab. For the last login of a single user, the [Users](README.md) page is enough.

<figure><img src="../../../../../.gitbook/assets/users-signins-20261207.png" alt="Activity and Audit page with the Sign-ins tab open, showing the chart Sign-ins per day and the table of sign-ins; the user names are placeholders"><figcaption><p>The Sign-ins tab with the chart and the table. The user names are placeholders.</p></figcaption></figure>

## Find sign-ins

| Control | What it does |
|---|---|
| **Search** | Finds sign-ins of a person. Enter at least two characters. |
| **Period** | Limits the list to the last 7, 30 or 90 days (default: 30). Longer periods are offered only if the environment keeps that much history. |
| **Result** | Shows only **Successful** or only **Failed** sign-ins; without a choice, both are shown. |
| **Refresh** | Loads the list again. |

## Chart and summary

Above the table, a chart shows successful and failed sign-ins over the selected period, with a sentence that sums up the period (number of sign-ins and of distinct people). If failed attempts exist, the sentence links to them so you can filter the list with one click.

## Table

| Column | Meaning |
|---|---|
| **User** | The person who signed in. |
| **When** | Date and time of the attempt. |
| **Method** | How the person signed in: password, SAML, Microsoft, Google or other. |
| **Result** | **Successful** or **Failed**. Repeated failed attempts in a row are shown as one entry with their number. |
| **Reason** | For failed attempts the reason, for example a wrong password. |
| **Browser · Device** | The browser and the kind of device (desktop, tablet or mobile). |

User, When, Method and Result can be sorted by clicking the heading. The table shows 10, 25 or 50 entries per page.

Accounts and their rights are changed on the [Users](README.md) page. For who created, changed or deleted resources, see [Access Audit](../../../log-settings/access-audit.md).
