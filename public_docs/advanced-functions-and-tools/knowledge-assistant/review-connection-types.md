# Review connection types

When the Knowledge Assistant reads your documents, it can build a **knowledge graph**: the things it finds (companies, invoices, orders, contracts) and the **connections** between them, for example "supplier issues invoice". The kind of a connection, here "issues", is called a **connection type**.

With **Find new connection types automatically** switched on, the assistant also proposes connection types that nobody listed beforehand. A proposal changes nothing until you decide: its connections stay **hidden** and are not used in search and chat. You approve, change or reject each type, and you can take your decisions back.

{% hint style="info" %}
All examples on this page use **invented demo data**: fictitious companies, document numbers and orders. They are not customer data.
{% endhint %}

## Switch it on

1. Open the knowledge base and choose its **settings** (gear symbol next to the **Documents** and **Graph** tabs).
2. Open **Knowledge Graph** and switch on **Find new connection types automatically**.

The setting applies to documents that are read **from now on**. When it is off, connections are taken over without review, as before. Connections that already exist are not changed by switching it on.

## Open the review

You need the right to **edit** the knowledge base. Open the **Graph** tab. Next to the line "Showing all … entities" a button shows **N suggestions to review**. If nothing is open, it reads **Manage connection types**, so you can still look at the approved and rejected types.

<figure><img src="../../.gitbook/assets/ka-ontology-review-list-en.png" alt="Graph tab of a knowledge base with the panel Review connection types on the right: tabs To review, Approved and Rejected, and a list of proposed connection types with the number of connections and one example each"><figcaption><p>The panel Review connection types next to the graph. Each type shows how many connections it has and one example. The screenshot shows the English interface.</p></figcaption></figure>

## Three lists

| List | What is in it | What it means for search and chat |
| --- | --- | --- |
| **To review** | Types the assistant found that nobody has decided on yet | Their connections are hidden until you decide |
| **Approved** | Types you approved, and the types already listed in the knowledge base settings | Visible everywhere |
| **Rejected** | Types you turned down | Hidden. They are not proposed again until you restore them |

Each tab shows its number. With many types a search box appears. Each list shows at most the 100 most frequent types.

## Decide on a proposed type

Click a type in **To review**. You see example connections, each with the passage of the document it was found in and the document name. Choose one of three buttons:

* **Approve.** The type joins the approved ones. Its connections become visible in search and chat.
* **Change …** Opens a small form with two ways:
  * **Give it another name.** Approves the type under a name of your choice. Future findings with the old name land under the new name automatically.
  * **It is the same as …** Says that the type means an approved type that already exists (the assistant preselects a similar one when it finds it). The connections move to that type, and future findings land there.
* **Reject.** The connections stay hidden and the type is not proposed again.

After a decision the review moves on to the next type, so you can work through the list one click at a time.

If many types are open, **Approve all found more than once** approves every type that has at least two connections in one step. The button shows how many types it covers before you click.

## Undo

After a decision a green line names what happened and offers **Undo**. You can also change your mind later from another list:

* In **Approved**, choose **Change …** to rename a type or merge it into another approved type, or choose **Take approval back**. The type goes back to **To review** and its connections are hidden again.
* In **Rejected**, choose **Restore**. The type goes back to **To review**.

<figure><img src="../../.gitbook/assets/ka-ontology-approve-undo-en.png" alt="Panel Review connection types with the message that a type was approved and is now visible in search and chat, with the link Undo"><figcaption><p>After a decision the panel names what changed and offers Undo. The screenshot shows the English interface.</p></figcaption></figure>

{% hint style="warning" %}
**A merge is not undone with one click.** After **It is the same as …** the connections are moved into the other type. If you are unsure, use **Give it another name** or **Reject**; both can be taken back.
{% endhint %}

## Delete for good

A rejected type keeps its hidden connections so that you can restore it. **Delete for good** in the **Rejected** list removes these connections for good, after a confirmation that names how many connections are deleted. The type stays rejected until you restore it. This is the only step that cannot be undone.

<figure><img src="../../.gitbook/assets/ka-ontology-rejected-en.png" alt="The Rejected tab with one rejected type, its example connection and the buttons Restore and Delete for good"><figcaption><p>A rejected type with Restore and Delete for good. The screenshot shows the English interface.</p></figcaption></figure>

## What "hidden" means

Hidden connections are not used when the assistant searches the knowledge graph, and they are not part of the answers to your questions. In the graph picture the connections of the type you are looking at are drawn as **dashed lines**, so you can see where they run. Hidden connections are kept; they are only left out until you approve them.

## Typical questions

| Question | Answer |
| --- | --- |
| I switched it on but see no suggestions. | The setting applies to documents read from now on. Upload new documents or process existing ones again. Suggestions appear when the assistant finds a connection type that is not in your list yet. |
| Two types mean the same ("issues" and "issued"). | Open one, choose **Change …** and then **It is the same as …**. |
| I approved a type by mistake. | Choose **Undo** in the green line, or **Take approval back** in the **Approved** list. |
| Can someone without the right to edit see the review? | No. The review is for people who may edit the knowledge base. |
| What happens to a rejected type when new documents arrive? | New connections of that type are not stored, and the type is not proposed again until you restore it. |

See also [Choose where a connection comes from](set-connection-source.md) to allow a connection type only from certain sources, and [Models, limits and glossary](models-limits-glossary.md).
