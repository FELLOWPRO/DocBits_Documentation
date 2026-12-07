# Rule Order Policy

This policy checks every rule and returns the results of **all** rules that match, as a list in the order in which the rules appear in the decision tree. In contrast to the [First Policy](first-policy.md), it does not stop at the first match.

Use it when a document can legitimately qualify for several results at once, for example when you want to collect every group that applies and let a follow-up step decide how to use the list.

**Example:**

| Rule | Condition            | Return Group |
| ---- | -------------------- | ------------ |
| 1    | Total Amount <= 1000 | GROUP_1     |
| 2    | Total Amount <= 2000 | GROUP_2     |
| 3    | Total Amount <= 3000 | GROUP_3     |
| 4    | Total Amount <= 4000 | GROUP_4     |
| 5    | Total Amount <= 5000 | GROUP_5     |

Given that the input value is **Total Amount = 2500**, the evaluation of the rules would be:

* **Rule 1**: Total Amount <= 1000 (does not match)
* **Rule 2**: Total Amount <= 2000 (does not match)
* **Rule 3**: Total Amount <= 3000 (matches)
* **Rule 4**: Total Amount <= 4000 (matches)
* **Rule 5**: Total Amount <= 5000 (matches)

Under **Rule Order**, all matching rules are returned in the order in which they are listed:

* **Rule 3**: GROUP_3
* **Rule 4**: GROUP_4
* **Rule 5**: GROUP_5

**Result**: **GROUP_3**, **GROUP_4**, **GROUP_5**

If no rule matches, no result is returned.
