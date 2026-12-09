# Rule Management

Rule Management defines what DocBits does when an invoice does not match its purchase order (PO): for example when quantity, unit price, additional charges or tax differ. A rule set describes, per type of difference, whether the invoice values are accepted, whether the PO values are used instead, and how a remaining difference is passed on in the export (for example as a line charge or a debit/credit note).

Use it when you export to an ERP and your process needs defined handling of PO deviations. Rule sets are edited by administrators, usually together with whoever is responsible for the ERP export mapping. A rule set is a TOML file: it can be selected as the mapping file of an M3 export (see [Export](../export/README.md), option **Select TOML**), so it also steers what is sent to the ERP.

## Where to find it

**Settings** → **Document Processing** → **Lookup Master Data** → **Rule Management** (next to **List of Values**). If the entry is not visible, an administrator can check whether the Rule Management module is enabled under **Settings** → **Module**.

<figure><img src="../../../../.gitbook/assets/s150-rule_management.png" alt="Rule Management list with the New button; rule set names are hidden"><figcaption><p>Rule Management list. Configured names are hidden in this example.</p></figcaption></figure>

## The rule set list

| Column | Meaning |
| --- | --- |
| **Name** | Name of the rule set. Entries with an orange **Default** badge are templates supplied with DocBits. |
| **Description** | Short summary of what the rule set handles. |
| **Last Modified By** | User who last changed the rule set. |
| **Last Modified At** | Time of the last change. |
| **Actions** | The row menu (three dots) offers **Edit**, **Duplicate** and **Delete**. **Delete** is not offered for **Default** rows. |

**Name** and **Description** can be sorted and filtered; the list shows 25 rows per page.

Click **New** to create a rule set. A new rule set starts from the default template when one is available; the **Name** is required before you can save. Click a row (or choose **Edit**) to open the editor.

<figure><img src="../../../../.gitbook/assets/rule-management-row-menu-20261207.png" alt="Rule Management list with the row menu open, showing Edit, Duplicate and Delete"><figcaption><p>The row menu of a rule set: Edit, Duplicate and Delete.</p></figcaption></figure>

{% hint style="info" %}
**Default** templates are read-only: they open as "View Template", their rule checkboxes and **Save** are disabled, and they cannot be deleted. To adapt one, duplicate it. The copy is named with the suffix "(Copy)" and can be edited freely.
{% endhint %}

## The editor

<figure><img src="../../../../.gitbook/assets/rule-editor-default-20261207.png" alt="Rule editor with Name and Description fields, an Add Rule row with a Section dropdown, the rule table with Active, Name, Section and Actions columns, and the TOML file on the right"><figcaption><p>Rule editor (default template, read-only): rules on the left, the underlying TOML file on the right.</p></figcaption></figure>

* **Name** and **Description** identify the rule set in the list.
* **Add Rule**: enter a rule name, choose the **Section** it applies to (**Cost Lines**, **Tax Lines**, **Position Lines**, **Line Charges** or **Header Charges**) and click **Add Rule**. The section **Position Lines** is shown as **Receipt Lines** in the rule table.
* The rule table lists each rule with its **Active** checkbox, **Name** and **Section**, plus an **Actions** menu (three dots) with **Delete** for the rule. Rules that are not active are not applied.
* Click a rule to select it. The **Add Rule** button then changes to **Update Rule** (with **Cancel**), and the **Criteria** and **Actions** panels for that rule open (see below).
* The **TOML-File** panel shows the complete configuration of the rule set as text. Rules you add are written into it; advanced users can edit it directly.
* **Save** stores the rule set.
* **Test Export Json** opens a test panel: enter a **Document id** and click **Test**. It shows the export JSON that the document currently produces with the export configuration saved for its document type. Rule changes only show up there after the TOML is saved and assigned in the export settings (**Select TOML**); unsaved edits in the editor are not used. The button also works for **Default** templates, so you can inspect their export JSON before duplicating one.

<figure><img src="../../../../.gitbook/assets/rule-editor-test-20261207.png" alt="The test panel next to the TOML file with the Document id field and the Test button"><figcaption><p>The test panel opens next to the TOML file: enter a document id and click Test.</p></figcaption></figure>

Test with a document that represents the deviation you are configuring before you rely on a changed rule set in production.

## How rules are built

Each rule consists of criteria and actions, edited in the **Criteria** and **Actions** panels after you select a rule.

* **Criteria** decide when the rule applies. Choose the value to compare (for example quantity, unit price or charge per unit), the **Comparison Type** (**Difference** or **Value**) and the **Comparison Operator** (**Equal**, **Greater than**, **Greater than or equal**, **Less than**, **Less than or equal**, **Within tolerance**, **Outside tolerance**), then enter the **Value**. The **Approved** / **Rejected** selection is only offered for **Outside tolerance**. Individual criteria can be deleted from the criteria table.

<figure><img src="../../../../.gitbook/assets/rule-editor-criteria-20261207.png" alt="Criteria and Actions panels of a selected rule below the rule table"><figcaption><p>Criteria and Actions panels of the selected rule.</p></figcaption></figure>
* **Actions** say what to do when the criteria match: choose the **Action Type** (use the receipt line, cost line, header charge, line charge or tax line, or create the corresponding debit note or credit note entry; credit note also tax line). Depending on the action you can set values such as quantity, unit price, amount, costing element, sequence, ledger account, voucher text and **Dimension 1** to **Dimension 7**, and optionally turn on **Add condition expression** to restrict the action further.

The TOML file also contains a metadata block (version, revision, author, description, creation and update time) and an export configuration that maps DocBits fields to the fields of the export (header, tax lines, order header charges, receipt lines, order line charges, cost lines, debit note and credit note). Change the export configuration only together with the people who own the ERP export.

## Examples

The [TransactionConfig Pro Template](transactionconfig-pro-template/README.md) walks through 18 illustrative cases (quantity, unit price, charges and tax, each within or outside tolerance, approved or rejected) with worked numbers.

## Risks

* Rule sets influence PO matching results and what is exported to the ERP. A wrong rule can lead to wrong amounts or documents in the target system.
* Whether a difference becomes a debit note, credit note, line charge or nothing depends on the rule set and the export mapping. Confirm the intended accounting treatment with your finance team.
* Deleting a rule set (or a single rule) takes effect immediately; there is no confirmation prompt. Duplicate the rule set first if you may need it again.
