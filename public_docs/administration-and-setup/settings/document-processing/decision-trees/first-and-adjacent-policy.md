# First & Adjacent Policy

This policy is meant for approval chains based on a cost center and a requisitioner. It returns two results: the result of the first rule whose conditions are true, and the result of a second rule that is linked to the first one through the **requisitioner**.

How it works:

1. The rules are checked from top to bottom. The first rule whose conditions are all true provides the first result, typically a user.
2. DocBits then looks for a rule that has a condition on the field **requisitioner** whose value is the user returned by the first rule, and whose other conditions are also true. Its result becomes the second result, for example the next approver in the chain.
3. If no rule matches in step 1, the decision tree reports that no matching conditions were found for cost center and user.

Because the policy depends on the **requisitioner** and cost-center fields, use it only for approver-chain trees of this kind. For all other decisions, use [First](first-policy.md), [Rule Order](rule-order-policy.md) or another policy.

To get the first match and simply the rule directly below it, use the **First & Next** policy instead.
