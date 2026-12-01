# Choose where a connection comes from

A knowledge graph can get its connections from different kinds of sources. Sometimes one kind should be the only truth. Example: **orders** should come only from the order table that your purchasing department exports, not from a sentence in an e-mail or an invoice that mentions an order number. You can tell the assistant that, per connection type or per kind of entry.

{% hint style="info" %}
All examples on this page use **invented demo data**. They are not customer data and not a promise of results with your documents.
{% endhint %}

## The four sources

| Source | What it is |
| --- | --- |
| **Documents** | Files you uploaded: PDF, Word, text, Markdown, photos read as text |
| **DocBits documents** | Documents that were copied into the knowledge base from DocBits (import or automatic import) |
| **Tables** | Excel and CSV files (xlsx, xls, csv) |
| **Wiki** | Pages of a wiki knowledge base |

## Set a rule for a connection type

1. Open the **Graph** tab and then the review (**N suggestions to review** or **Manage connection types**).
2. Click a connection type in **To review** or **Approved**.
3. Under **Where may this connection come from?** click the sources this type may be taken from. A chosen source is highlighted.
4. Click **Save source**.

If all four sources are chosen, the type has **no restriction**. At least one source is needed to save. A line under the type name, for example **Only Tables**, shows that a rule is set. After saving, a green line names the type and offers **Undo**.

<figure><img src="../../.gitbook/assets/ka-source-badges-en.png" alt="A connection type with the note Only Tables and example connections, each with a badge Document or Table and the file name"><figcaption><p>Each example connection shows where it was found: a badge for Document or Table and the file name. The type carries the note Only Tables. The screenshot shows the English interface.</p></figcaption></figure>

## The rule applies to new connections

{% hint style="warning" %}
A rule applies to connections found **after** you saved it. Connections that already exist stay as they are. In the screenshot the first example, found in a document, is older than the rule. To apply a rule to existing documents, process them again.
{% endhint %}

Connections found in a source that the rule does not allow are **not stored**. Entries that only such a connection used are left out as well. A rule is kept when you change the knowledge base settings, and it follows when you rename the type.

## A rule for a kind of entry

Sometimes it is easier to say it for a whole **kind of entry**, for example "Order", than for each connection type.

1. In the review, open the section **Source by kind of entry** (button **Show**).
2. Type the kind, for example **Order**.
3. Choose the sources and click **Save rule**.

From then on the assistant is asked to name the kind of each entry it finds. Entries of that kind that come from a source the rule does not allow, and the connections that touch them, are dropped. To change a rule, click its name in the list, change the sources and save again. **Remove** deletes the rule. Up to 30 rules by kind of entry can be saved.

{% hint style="warning" %}
The kind is named by the language model. It can leave a kind out or name it differently, so the rule does not catch every entry. Check the result after new documents were read. A rule on a connection type is more reliable than a rule on a kind of entry.
{% endhint %}

## Worked example: orders only from the table

Purchasing exports **Orders.csv** with the columns order number, supplier, article and quantity. Invoices and e-mails mention orders in sentences such as "The order PO-7781 is placed with Mueller GmbH".

1. Open the review and the connection type **placed with**. In a German document the assistant may call it "bestellt bei".
2. Choose **Tables** only and click **Save source**.
3. Read the documents (new ones, or process existing ones again).

In our test with invented data, all three connections of this type that were found afterwards came from the table **Orders.csv**. The same sentence in the invoices and e-mails produced no connection of this type. Each example connection shows the badge **Table** and the file name, so you can check it.

## Typical questions

| Question | Answer |
| --- | --- |
| I saved a rule but old connections are still there. | A rule applies to new connections. Process the documents again to apply it. |
| I want to remove a restriction. | Choose all sources and save. |
| Where do I see where a connection comes from? | In the review. Each example connection shows its source as a badge, with the file name. |
| Are entries missing in the graph picture after a rule? | Entries that were found only through connections the rule dropped are not stored. All others stay. |

See also [Review connection types](review-connection-types.md).
