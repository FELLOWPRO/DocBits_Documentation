# Rule Execution Logs

**Rule Execution Logs** show what your rules did with a document. For every evaluation of a rule that records its execution, the log keeps the outcome, the document, the rule and the reason. Use it to find out why a validation rule fired or stayed silent, why a transformation rule changed a value or was skipped, and why a layout selection rule picked a layout or not.

The same page serves three kinds of rules:

* [Custom Validation Rules](custom-validation-rules.md)
* [Transformation Rules](transformation-rules/README.md)
* [Layout Selection Rules](layout-manager/layout-selection-rules.md)

## When a rule is logged

A rule writes log entries only if its **Log execution** option is switched on. The option is set per rule and is **off by default**, so a new rule leaves no trace until you switch it on. Once it is on, every evaluation of that rule is recorded, including the evaluations in which the rule did not apply. For rules that run per table row, one entry can be written per row.

{% hint style="warning" %}
Switch **Log execution** on while you analyse a rule and switch it off again afterwards. The log table keeps growing with every evaluation. We found no automatic retention or cleanup for these entries, and the page offers no way to delete them. A rule that is logged permanently on a document type with a high volume produces a large number of entries.
{% endhint %}

## Open the logs

1. Open **Settings → Document Processing → Document Types**.
2. On the card of the document type, select **Logs**.

The **Logs** link appears on the card only when at least one of the rule features is active for the document type: Manage Layouts, Custom Validation Rules or Transformation Rules. Switch them on in the **More Settings** of the document type (gear icon). The logs always belong to one document type: every search is limited to the document type of the page.

Administrators have a second way in from the **Dashboard**. The row action **Rule Execution Logs** of a document opens the same list in a full-screen dialog. The document and its document type are already filled in, the search is set to **Document** and the rule type to **Validation**; change the rule type to see the other rules for the same document. The action is shown only when one of the rule features is active for the document type.

<figure><img src="../../../../.gitbook/assets/rule-execution-logs-dashboard-dialog-20261207.png" alt="The Rule Execution Logs dialog opened from a document in the Dashboard with the filters filled in"><figcaption><p>The same list as a full-screen dialog, opened from the Dashboard row action of a document.</p></figcaption></figure>

The page is read-only. It does not allow you to export, change or delete entries.

## Search and filter

<figure><img src="../../../../.gitbook/assets/rule-execution-logs-page-20261207.png" alt="The Rule Execution Logs page with the search filters Find by, Rule Type, Outcome, Executed, From Date and To Date above the table of log entries"><figcaption><p>The Rule Execution Logs page: filters on top, one row per evaluation below. Until you search, the table tells you what to enter.</p></figcaption></figure>

The header shows the title, the document type and, after a valid search, the number of log entries. The refresh button reloads the list.

DocBits does not list all entries of a document type at once. You first say what to look for.

| Filter | What it does |
| --- | --- |
| **Find by** | Chooses how you search: **Rule key**, **Rule ID** or **Document**. |
| Search field | Enter the value. Its label follows **Find by** (rule key, rule ID or document ID). The search starts shortly after you stop typing. A value is required. |
| **Rule Type** | **All**, **Validation**, **Transformation** or **Layout selection**. When you search by **Document**, **Rule Type** is required. |
| **Outcome** | Limits the list to one result, for example **failed**. See the table of outcomes below. |
| **Executed** | **All**, **Executed** or **Not executed**. |
| **From Date** / **To Date** | Limits the list by the time of the evaluation. Both days are included in full, from 00:00:00 to 23:59:59 UTC. If **From Date** is after **To Date**, the page shows an error. |

Until you have entered a value, the table shows what is missing, for example *Search for a rule key, rule ID or document* or *Choose a rule type*. If nothing matches, it shows *No rule execution logs found*.

## Outcomes

The **Outcome** depends on the kind of rule. The filter offers all values, whatever the rule type.

| Rule type | Outcomes |
| --- | --- |
| Validation | **passed**, **failed**, **skipped** |
| Transformation | **applied**, **no_change**, **skipped** |
| Layout selection | **matched**, **not_matched** |

**Executed** tells you whether the logic of the rule ran. A rule whose **Applies when** condition excludes the document is logged as not executed.

## The table

The newest entries come first. The table is not sortable and has no column filters. You can show 10, 25 (default) or 50 entries per page.

| Column | Meaning |
| --- | --- |
| **Executed At** | When the rule was evaluated. |
| **Outcome** | The result, shown as a coloured label. |
| **Rule** | The rule key and the rule type. |
| **Scope** | Where the rule works, for example a header field or a table column. |
| **Document ID** | The document and its document type. Hidden when you search by document, because every row belongs to the same document. |
| **Row** | The table row, for rules that run per row. |
| **Severity** | The severity of the rule, for validation rules. |

## Entry details

Select a row to open the details at the right of the page.

<figure><img src="../../../../.gitbook/assets/rule-execution-log-detail.png" alt="The details of a log entry of a skipped transformation rule, with the condition trace in the Log Details"><figcaption><p>The details of an entry. The trace shows that the rule expected <code>abcd</code> and found <code>911892112</code> in the document.</p></figcaption></figure>

The details list these fields: **outcome**, **executed**, **rule_type**, **rule_key**, **rule_id**, **doc_id**, **doc_type**, **scope**, **target_field**, **row_index**, **severity**, **created_on** and **created_by**. Entries that the rule engine wrote itself show **Rule engine** as the creator.

**Log Details** shows the full record as JSON. If the rule has an **Applies when** condition, the record contains the **condition trace**: one item per condition line with the operator, the field, the expected value, the actual value of the document and whether the line passed. How to read it is described under [Read the condition trace in the logs](rule-conditions-applies-when.md#read-the-condition-trace-in-the-logs).

## Typical questions

| Question | How to find the answer |
| --- | --- |
| Why was a validation error shown on a document? | Search by **Document**, choose **Rule Type** **Validation**, filter the **Outcome** to **failed** and open the entry. |
| Why did a rule not apply? | Filter **Executed** to **Not executed** or **Outcome** to **skipped** and read the condition trace. |
| Did my transformation change anything? | Search by **Rule key** and compare **applied** and **no_change**. |
| Which layout was chosen? | Choose **Rule Type** **Layout selection** and check which rule shows **matched**. |

## Related pages

* [Custom Validation Rules](custom-validation-rules.md)
* [Transformation Rules](transformation-rules/README.md)
* [Rule Conditions (Applies when)](rule-conditions-applies-when.md)
* [Layout Selection Rules](layout-manager/layout-selection-rules.md)

**Which rule flagged the field?** · [Troubleshooting](../../../../practice/50-cases.md#set-6) · [Senior consultant · trace a rule](../../../../practice/50-cases.md#chat-3)
