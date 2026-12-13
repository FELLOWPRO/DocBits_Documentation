# Any Policy

Several rules may match, but only if they all return the same result. If the matching rules return different results, the decision tree gives no result and reports that two or more matching lines gave different outputs. Use this policy when overlapping rules are fine as long as they agree.

**Example:**

| Rule | Condition            | Return Group |
| ---- | -------------------- | ------------ |
| 1    | Total Amount <= 1000 | GROUP_1     |
| 2    | Total Amount <= 2000 | GROUP_2     |
| 3    | Total Amount <= 3000 | GROUP_3     |
| 4    | Total Amount <= 4000 | GROUP_4     |
| 5    | Total Amount <= 5000 | GROUP_5     |

If the total amount is **2500**, the rules evaluated will be:

* **Rule 1**: Total Amount <= 1000 (does not match)
* **Rule 2**: Total Amount <= 2000 (does not match)
* **Rule 3**: Total Amount <= 3000 (matches)
* **Rule 4**: Total Amount <= 4000 (matches)
* **Rule 5**: Total Amount <= 5000 (matches)

For **Any** to apply, all matching rules must return the same **Return Group**. Since the groups do not match across the different rules, **Any** returns no result (the tree reports a failure).

**Example where the policy succeeds:**

| Rule | Condition            | Return Group |
| ---- | -------------------- | ------------ |
| 1    | Total Amount <= 1000 | GROUP_A     |
| 2    | Total Amount <= 2000 | GROUP_A     |
| 3    | Total Amount <= 3000 | GROUP_B     |

If the total amount is **800**, rules 1 and 2 match. Both return **GROUP_A**, so the result is **GROUP_A**. Rule 3 does not match, because only the rules whose conditions are true count.

**Related guides** · [Decision Trees](README.md) · [P1: Trace a decision table through to assignment](../../../workflow/workflow-learning-path/decision-table-routing.md)
