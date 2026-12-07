# Rule Management

Rule Management defines what DocBits does when an invoice does not match its purchase order (PO): for example when quantity, unit price, additional charges or tax differ. A rule set describes, per type of difference, whether the invoice values are accepted, whether the PO values are used instead, and how a remaining difference is passed on in the export (for example as a line charge or a debit/credit note).

Use it when you export to an ERP and your process needs defined handling of PO deviations. Rule sets are edited by administrators, usually together with whoever is responsible for the ERP export mapping.

## Where to find it

**Settings** → **Document Processing** → **Lookup Master Data** → **Rule Management**. If the entry is not visible, an administrator can check whether the Rule Management module is enabled under **Settings** → **Module**.

<figure><img src="../../../../.gitbook/assets/s150-rule_management.png" alt="Rule Management list with the New button; rule set names are hidden"><figcaption><p>Rule Management list. Configured names are hidden in this example.</p></figcaption></figure>

## The rule set list

| Column | Meaning |
| --- | --- |
| **Name** | Name of the rule set. Entries tagged **default** are templates supplied with DocBits. |
| **Description** | Short summary of what the rule set handles. |
| **Last Modified By** | User who last changed the rule set. |
| **Last Modified At** | Time of the last change. |
| **Actions** | Edit, duplicate or delete a rule set. |

Click **New** to create a rule set. A new rule set starts from the default template when one is available. Click a name (or choose edit) to open the editor.

{% hint style="info" %}
**default** templates are read-only: you cannot save changes to them or delete them. To adapt one, duplicate it. The copy is named with the suffix "(Copy)" and can be edited freely.
{% endhint %}

## The editor

<figure><img src="../../../../.gitbook/assets/s150-rule_detailed_editing.png" alt="Rule editor with Name and Description fields, an Add Rule row with a Section dropdown, the rule table with Active, Name and Section columns, and the TOML file on the right"><figcaption><p>Rule editor: rules on the left, the underlying TOML file on the right.</p></figcaption></figure>

* **Name** and **Description** identify the rule set in the list.
* **Add Rule**: enter a rule name, choose the **Section** it applies to (**Cost Lines**, **Tax Lines**, **Position Lines**, **Line Charges** or **Header Charges**) and click **Add Rule**.
* The rule table lists each rule with its **Active** switch, **Name** and **Section**. Rules that are not active are not applied.
* The **TOML-File** panel shows the complete configuration of the rule set as text. Rules you add are written into it; advanced users can edit it directly.
* **Save** stores the rule set.
* **Test Export Json** opens a test panel: enter a **Document id** and click **Test** to see the export result for that document with the current rule set.

Test with a document that represents the deviation you are configuring before you rely on a changed rule set in production.

## How rules are built

Each rule consists of conditions and actions.

* **Conditions** compare the invoice value with the expected PO value using an operator (equal, greater than, greater than or equal to, less than, less than or equal to, within tolerance, outside tolerance) and an approval status (**approved**, **rejected** or **any**).
* **Actions** say what to do when the conditions match: use the receipt line, cost line, header charge, line charge or tax line, or create the corresponding debit note or credit note entry (receipt line, cost line, header charge, line charge; credit note also tax line).

The TOML file also contains a metadata block (version, revision, author, description, creation and update time) and an export configuration that maps DocBits fields to the fields of the export (header, tax lines, order header charges, receipt lines, order line charges, cost lines, debit note and credit note). Change the export configuration only together with the people who own the ERP export.

## Examples

The [TransactionConfig Pro Template](transactionconfig-pro-template/README.md) walks through 18 illustrative cases (quantity, unit price, charges and tax, each within or outside tolerance, approved or rejected) with worked numbers.

## Risks

* Rule sets influence PO matching results and what is exported to the ERP. A wrong rule can lead to wrong amounts or documents in the target system.
* Whether a difference becomes a debit note, credit note, line charge or nothing depends on the rule set and the export mapping. Confirm the intended accounting treatment with your finance team.
* Deleting a rule set removes its configuration. Duplicate it first if you may need it again.
