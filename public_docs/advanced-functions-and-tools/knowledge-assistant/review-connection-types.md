# 审核连接类型

Company Brain 读取您的文档时，可以构建一个**知识图谱**：包括它找到的各个条目（公司、发票、订单、合同）以及条目之间的**连接**，例如“供应商开具发票”。连接的种类（这里是“开具”）称为**连接类型**。

启用 **Find new connection types automatically** 后，助手还会提出事先没有人列出的连接类型。在您做出决定之前，提议不会改变任何内容：这些连接保持**隐藏**，不会用于搜索和聊天。您可以批准、修改或拒绝每一种类型，也可以撤销您的决定。

{% hint style="info" %}
本页所有示例均使用**虚构的演示数据**：虚构的公司、文档编号和订单。它们不是客户数据。
{% endhint %}

## 启用

1. 打开知识库，选择其**设置**（位于 **Documents** 和 **Graph** 标签页旁边的齿轮图标）。
2. 打开 **Knowledge Graph**，启用 **Find new connection types automatically**。

该设置适用于**从现在起**读取的文档。关闭时，连接会像以前一样不经审核直接采用。启用该设置不会更改已有的连接。

## 打开审核

您需要拥有该知识库的**编辑**权限。打开 **Graph** 标签页。在“Showing all … entities”一行旁边，有一个显示 **N suggestions to review** 的按钮。如果没有待处理的内容，按钮显示 **Manage connection types**，这样您仍可查看已批准和已拒绝的类型。

<figure><img src="../../.gitbook/assets/ka-ontology-review-list-en.png" alt="知识库的 Graph 标签页，右侧是 Review connection types 面板：To review、Approved 和 Rejected 标签页，以及提议的连接类型列表，每个类型显示连接数量和一个示例"><figcaption><p><em>图示语言 · 英语</em> — 图谱旁边的 Review connection types 面板。每种类型显示其连接数量和一个示例。截图显示的是英文界面。</p></figcaption></figure>

## 三个列表

| 列表 | 内容 | 对搜索和聊天的意义 |
| --- | --- | --- |
| **To review** | 助手找到、但尚无人做出决定的类型 | 在您做出决定之前，其连接保持隐藏 |
| **Approved** | 您已批准的类型，以及知识库设置中已列出的类型 | 处处可见 |
| **Rejected** | 您已拒绝的类型 | 隐藏。在您恢复之前不会再次被提出 |

每个标签页都显示其数量。类型较多时会出现搜索框。每个列表最多显示最常见的 100 个类型。

## 对提议的类型做出决定

在 **To review** 中点击一个类型。您会看到示例连接，每个示例都带有找到它的文档段落和文档名称。请选择三个按钮之一：

* **Approve。** 该类型加入已批准的类型。其连接会在搜索和聊天中变得可见。
* **Change …** 打开一个小表单，有两种方式：
  * **Give it another name。** 以您选择的名称批准该类型。今后以旧名称找到的内容会自动归入新名称。
  * **It is the same as …** 表示该类型与已有的某个已批准类型含义相同（助手找到相似的类型时会预先选中）。连接会转移到该类型，今后的发现也会归入其中。
* **Reject。** 连接保持隐藏，且该类型不会再次被提出。

做出决定后，审核会自动转到下一个类型，因此您可以每个类型点击一次，逐个处理完列表。

如果待处理的类型很多，**Approve all found more than once** 会一次性批准所有至少有两条连接的类型。点击之前，按钮会显示它涵盖多少个类型。

## 撤销

做出决定后，一行绿色提示会说明发生了什么，并提供 **Undo**。您以后也可以在另一个列表中改变主意：

* 在 **Approved** 中，选择 **Change …** 可以重命名某个类型，或将其合并到另一个已批准的类型，也可以选择 **Take approval back**。该类型会回到 **To review**，其连接再次被隐藏。
* 在 **Rejected** 中，选择 **Restore**。该类型会回到 **To review**。

<figure><img src="../../.gitbook/assets/ka-ontology-approve-undo-en.png" alt="Review connection types 面板，显示某个类型已被批准并且现在在搜索和聊天中可见的消息，以及 Undo 链接"><figcaption><p><em>图示语言 · 英语</em> — 做出决定后，面板会说明发生了什么变化，并提供 Undo。截图显示的是英文界面。</p></figcaption></figure>

{% hint style="warning" %}
**合并无法一键撤销。** 选择 **It is the same as …** 之后，连接会被移到另一个类型中。如果拿不准，请使用 **Give it another name** 或 **Reject**；这两种操作都可以撤回。
{% endhint %}

## 永久删除

被拒绝的类型会保留其隐藏的连接，以便您恢复它。在 **Rejected** 列表中使用 **Delete for good** 会永久删除这些连接，删除前会有一次确认，并说明将删除多少条连接。在您恢复之前，该类型仍保持拒绝状态。这是唯一无法撤销的步骤。

<figure><img src="../../.gitbook/assets/ka-ontology-rejected-en.png" alt="Rejected 标签页，显示一个被拒绝的类型、它的示例连接以及 Restore 和 Delete for good 按钮"><figcaption><p><em>图示语言 · 英语</em> — 被拒绝的类型，带有 Restore 和 Delete for good。截图显示的是英文界面。</p></figcaption></figure>

## “隐藏”是什么意思

助手搜索知识图谱时不会使用被隐藏的连接，它们也不会出现在对您问题的回答中。在图谱图像中，您正在查看的类型的连接以**虚线**绘制，方便您看到它们的走向。被隐藏的连接会被保留，只是在您批准之前被排除在外。

## 常见问题

| 问题 | 回答 |
| --- | --- |
| 我已启用该设置，但没有看到任何建议。 | 该设置适用于从现在起读取的文档。请上传新文档，或重新处理已有文档。当助手发现您的列表中尚没有的连接类型时，就会出现建议。 |
| 两个类型含义相同（“开具”和“已开具”）。 | 打开其中一个，选择 **Change …**，然后选择 **It is the same as …**。 |
| 我误批准了一个类型。 | 在绿色提示行中选择 **Undo**，或在 **Approved** 列表中选择 **Take approval back**。 |
| 没有编辑权限的人能看到审核吗？ | 不能。审核仅面向有权编辑该知识库的人。 |
| 新文档到来时，被拒绝的类型会怎样？ | 该类型的新连接不会被保存，在您恢复之前也不会再次提出该类型。 |

另请参阅 [选择连接的来源](set-connection-source.md)，了解如何仅允许某种连接类型来自特定来源，以及 [模型、限制和术语表](models-limits-glossary.md)。
