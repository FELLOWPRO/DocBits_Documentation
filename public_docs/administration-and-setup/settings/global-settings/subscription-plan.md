# Subscription Plan

<figure><img src="../../../.gitbook/assets/subscriptions_overview.png" alt="Subscription Plan"><figcaption><p>Subscription Plan page</p></figcaption></figure>

The **Subscription Plan** page gives you a complete overview of your DocBits subscription in one place: the plan itself, the app and feature subscriptions enabled for your organization, and your token usage. Open it from **Settings → Organization & Access → Subscription Plan**. There are two places that show consumption: the **Usage analytics** card compares your consumption with the included allowance and warns you before it runs out; the **Usage** panel at the bottom lists the consumption per period in detail.

## Subscription Plan

The first card shows your DocBits subscription — the number of days remaining and the start and end dates — alongside live counts for your organization:

| Card                 | Description                                                      |
| -------------------- | ---------------------------------------------------------------- |
| **DocBits**          | Remaining days plus the start and end date of your subscription. |
| **Users**            | The number of users in your organization.                        |
| **Sub Organization** | The number of sub-organizations.                                 |
| **Suppliers**        | The number of suppliers.                                         |

## Feature Subscriptions

<figure><img src="../../../.gitbook/assets/subscriptions_feature_subscriptions.png" alt="Feature Subscriptions"><figcaption></figcaption></figure>

This section lists every DocBits app and feature and whether it is enabled for your organization.

| Column                    | Description                                                                                                    |
| ------------------------- | -------------------------------------------------------------------------------------------------------------- |
| **App**                   | The DocBits app or feature (e.g. AI Workforce, Operator, DocFlow, AI Search, BOD Ingestion, SQL BI Connector). |
| **Subscription**          | The subscribed plan for that app.                                                                              |
| **Status**                | **Active**, **Cancelling** (active until the end date, then ends), or **None** when the app is not subscribed. |
| **Start Date / End Date** | The subscription period.                                                                                       |
| **Days Left**             | Days remaining until the end date.                                                                             |
| **Actions**               | Row menu. The entries depend on the status of the app, see below.                                              |

### Actions per app

| Action | Shown when | What it does |
|---|---|---|
| **Subscribe** | The app has no subscription (status **None**, or the subscription has expired) | Opens a dialog to subscribe to the app. |
| **Manage** | The subscription is **Active** | Opens a dialog to manage the subscription of this app. |
| **Resume subscription** | The status is **Cancelling** | Cancels the pending end, so that the subscription continues. |
| **Change contract start** | The app has a subscription, and only for DocBits global administrators | Changes the date from which remaining tokens are counted per contract year. |

A cancelling subscription stays active until its end date. Check the end date before you cancel an app that your processes depend on.

## Usage analytics

<figure><img src="../../../.gitbook/assets/subscriptions_usage_analytics.png" alt="Usage analytics"><figcaption><p>Usage analytics card</p></figcaption></figure>

The **Usage analytics** card shows how much of the included token allowance your subscribed apps have used in the current billing period. Its header line names that period, for example `Current billing period: Jan 1, 2026 – Dec 31, 2026`.

Each app with a token allowance has one row:

| Element                | Description                                                                                                       |
| ---------------------- | ----------------------------------------------------------------------------------------------------------------- |
| **App** and plan       | The app and the subscription the allowance belongs to (e.g. AI Workforce, DocNet).                                |
| Progress bar           | Share of the included tokens already used.                                                                        |
| Usage text             | Tokens used out of the included amount, with the percentage, e.g. `5,040,000 of 12,000,000 tokens used (42%)`.     |
| Status                 | **Within limit**, **Approaching limit** from 80% of the included amount, or **Over limit** from 100%.             |

The card states the thresholds itself: warning from 80% of the included amount, over limit from 100%.

### Usage over the last six months

The chart below the rows shows the monthly token consumption of a single app — the current month and the five months before it. Choose the app in the **App** list above the chart.

If no subscription carries a token allowance, the card shows **No active subscription with a token allowance** and the chart shows **No usage recorded in the last six months**.

## Usage

The **Usage** panel under the card starts collapsed. Open it to see what your organisation consumed per period.

| Column | Description |
| --- | --- |
| **Type** | The usage category: Document, Workflow, Advanced Workflow or DocNet. |
| **From / To** | The period the usage is reported for. |
| **Tokens used** | Tokens consumed in the period. |
| **Remaining tokens** | Tokens left for the period. |

Use **Select** to choose the date range the table covers. To sort, click the small up or down arrow beside the label of **Type**, **From**, **To** or **Remaining tokens**; clicking the label itself does not sort.

A **DocNet** row appears only when DocNet is active for your organisation.
