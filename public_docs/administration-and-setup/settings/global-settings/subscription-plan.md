# Subscription Plan

<figure><img src="../../../.gitbook/assets/subscriptions_overview.png" alt="Subscription Plan"><figcaption><p>Subscription Plan page</p></figcaption></figure>

The **Subscription Plan** page gives administrators a complete overview of the DocBits subscription in one place: the plan itself, the app and feature subscriptions enabled for your organization, and your token usage. Open it from **Settings → Organization & Access → Subscription Plan**.

> **Access:** The page is available to administrators only.

The page has four collapsible sections. **Feature Subscriptions** and **Usage analytics** are open when you arrive; **Subscription Plan** and **Subscription Usage** start collapsed. Two sections show consumption: **Usage analytics** compares your consumption with the included allowance and warns you before it runs out, and **Subscription Usage** lists the consumption per period in detail.

## Subscription Plan

This section starts collapsed. It shows one card per core subscription. The card header is the plan name of the subscription (for example **DocBits**) with the number of days left and the start and end dates. Without a subscription, the card reads **No Subscription**. Below it are three cards with live figures for your organization, each with a **Count** row:

| Card                 | Description                                                                 |
| -------------------- | --------------------------------------------------------------------------- |
| **Users**            | The number of users in your organization.                                   |
| **Sub Organization** | The number of sub-organizations.                                            |
| **Suppliers**        | The number of suppliers (supplier organizations that are released to you).  |

## Feature Subscriptions

<figure><img src="../../../.gitbook/assets/subscriptions_feature_subscriptions.png" alt="Feature Subscriptions"><figcaption></figcaption></figure>

This section is open by default. It lists a fixed set of 11 DocBits apps and features and shows whether each one is subscribed for your organization: AI Workforce, Operator, DocFlow, DocFlow Advanced, AI Search, AI Warehouse, BOD Ingestion, Integration 3rd Party, Supplier Portal, SQL BI Connector and DocScan.

| Column                    | Description                                                                                                    |
| ------------------------- | -------------------------------------------------------------------------------------------------------------- |
| **App**                   | The DocBits app or feature.                                                                                    |
| **Subscription**          | The subscribed plan for that app, or **Not subscribed**.                                                       |
| **Status**                | See the status table below.                                                                                    |
| **Start Date / End Date** | The subscription period (two columns).                                                                         |
| **Days Left**             | Days remaining until the end date.                                                                             |
| **Actions**               | Row menu (three dots). The entries depend on the status of the app, see below.                                 |

| Status         | Meaning                                                                                      |
| -------------- | -------------------------------------------------------------------------------------------- |
| **Active**     | The subscription is running and renews automatically.                                        |
| **Cancelling** | The subscription is still active but automatic renewal is switched off, so it ends on the end date. |
| **Expired**    | The subscription is no longer active.                                                        |
| **None**       | The app has never been subscribed.                                                           |

### Actions per app

| Action | Shown when | What it does |
|---|---|---|
| **Subscribe** | The status is **None** or **Expired** | Opens the **Choose your plan** dialog. |
| **Manage** | The status is **Active** | Opens the same dialog to change the plan of this app. |
| **Resume subscription** | The status is **Cancelling** | Reactivates the subscription immediately, so that it continues instead of ending. |
| **Change contract start** | The app has a subscription, and only for DocBits global administrators | Changes the date from which remaining tokens are counted per contract year. |

The **Choose your plan** dialog shows one card per available plan with its name and term in days. A badge marks the plan that is currently **Active** and the plan that is **Recommended**. Use **Cancel** to leave without changes.

> **Warning:** **Confirm** in this dialog creates or changes a real subscription for your organization. Do not use it to explore the page.

<figure><img src="../../../.gitbook/assets/subscriptions-actions-menu-20261207.png" alt="Feature Subscriptions with the Actions menu of an app opened"><figcaption><p>The Actions menu of an app. Do not use Confirm in the plan dialog just to explore.</p></figcaption></figure>

A cancelling subscription stays active until its end date. Check the end date before you cancel an app that your processes depend on.

## Usage analytics

<figure><img src="../../../.gitbook/assets/subscriptions_usage_analytics.png" alt="Usage analytics"><figcaption><p>Usage analytics card</p></figcaption></figure>

This section is open by default. It shows how much of the included token allowance your subscribed apps have used in the current billing period. The header line names that period, for example `Current billing period: Jan 1, 2026 – Dec 31, 2026`. The period is your contract year: it runs from one anniversary of the subscription start to the next, so it is a calendar year only if the contract starts on 1 January. Only your organization's own subscriptions that have not expired are included.

Each app with a token allowance has one row:

| Element                | Description                                                                                                       |
| ---------------------- | ----------------------------------------------------------------------------------------------------------------- |
| **App** and plan       | The app and the subscription the allowance belongs to (e.g. AI Workforce, DocNet).                                |
| Progress bar           | Share of the included tokens already used.                                                                        |
| Usage text             | Tokens used out of the included amount, with the percentage, e.g. `5,040,000 of 12,000,000 tokens used (42%)`.     |
| Status                 | **Within limit**, **Approaching limit** from 80% of the included amount, or **Over limit** from 100%.             |

When a row is over the limit, it adds the line **Over the included amount by N tokens**. If usage has not been calculated yet for a subscription, the row reads **Usage is not available yet for this subscription**, and if loading fails the card shows **Usage data could not be loaded. Please try again later.** The footnote of the card states the thresholds: warning from 80% of the included amount, over limit from 100%.

The page reports the status only. This documentation makes no statement about what happens to processing once a limit is exceeded; ask your DocBits contact if the contract defines consequences.

### Usage over the last six months

The chart below the rows shows the monthly token consumption of a single app, for the current month and the five months before it. Choose the app in the **App** list above the chart.

If no subscription carries a token allowance, the card shows **No active subscription with a token allowance** and the chart shows **No usage recorded in the last six months**.

## Subscription Usage

The **Subscription Usage** section (subtitle: Monitor your token and workflow usage) starts collapsed. Open it to see what your organization consumed in a period.

<figure><img src="../../../.gitbook/assets/subscriptions-usage-20261207.png" alt="Subscription Usage section opened with the usage table per type, period and tokens"><figcaption><p>The opened Subscription Usage section.</p></figcaption></figure>

| Column | Description |
| --- | --- |
| **Type** | The usage category. **Document** is always listed. **Workflow**, **Advanced Workflow** and **DocNet** are listed only when the respective function is switched on for your organization. |
| **From / To** | The period the usage is reported for. |
| **Tokens Used** | Tokens consumed in the period. |
| **Remaining tokens** | The remaining credit of your active subscription. This value does not depend on the selected period and can be negative when more tokens were used than were included. |

By default the table covers the current calendar month. Use **Select** to open a calendar and choose another range, then confirm with **OK** (or leave with **Close**). Selecting a single day reports that day only. To sort, click the small up or down arrow beside the label of **Type**, **From**, **To** or **Remaining tokens**; clicking the label itself does not sort.

<figure><img src="../../../.gitbook/assets/subscriptions-usage-calendar-20261207.png" alt="Subscription Usage table with the Select calendar open"><figcaption><p>The Select calendar for choosing another period.</p></figcaption></figure>

**Related guides** · [Global Settings](README.md)
