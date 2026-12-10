# DocBits Company Brain

DocBits Company Brain 在 DocBits 客户端内，根据**您自己的文档**回答问题。每个答案都会注明所依据的文档，点击一下即可在答案旁边打开该文档，并定位到找到信息的位置。您无需盲目相信答案：打开来源，自行核对即可。

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/rag/overview/v2/en.mp4" %}

_使用虚构数据的演示 · 英文 · 1:23 分钟 · FullHD_

[带字幕的视频](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/rag/overview/v2/en.html) · [下载视频](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/rag/overview/v2/en.mp4)

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/knowledge-assistant/company-brain-xiaohei/v1/en.mp4" %}

_Company Brain：从共享知识到智能体自动化 · 英文 · 2:22 分钟_

[下载 Company Brain 视频](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/knowledge-assistant/company-brain-xiaohei/v1/en.mp4)

<figure><img src="../../.gitbook/assets/ka-source-preview-en.png" alt="关于变更订单的聊天答案，右侧的来源预览显示扫描文档和提示“Found on page 1”"><figcaption><p>带来源的答案：文档在聊天旁边打开。</p></figcaption></figure>

{% hint style="info" %}
本部分的所有示例均使用**虚构的演示数据**：虚构的公司、文档编号、金额和数值。它们仅用于说明助手的工作方式，并非客户数据，也不是对您的文档会得到何种结果的承诺。
{% endhint %}

## 您可以用它做什么

* **用日常语句提问。** 例如：“供货合同 LV-2607-9239 适用哪些付款条件和通知期限？”您会得到数值以及读取该数值的文档。
* **使用有效版本。** 如果某个文档有两个版本，助手会给出较新版本的数值，并告诉您它取代了哪个版本。如果两个文档相互矛盾，它会列出两个数值及其来源，而不是自行选择其一。
* **得到“文档中没有”，而不是编造的数字。** 如果信息不在您上传的文档中，助手会如实说明。这是可以据以行动的答案：缺少文档。
* **读取文档的扫描件和照片。** 扫描版 PDF 通过文字识别读取，之后即可被搜索和查询。
* **用您的语言提问。** 在我们的测试中，答案使用的是提问所用的语言（测试了德语、英语和法语），即使文档是用另一种语言撰写的。
* **从行业模板开始。** 管理员可以启用八个行业的模板，获得现成的知识库和助手。请参阅[行业模板](industry-templates/README.md)。

## 四个步骤了解其工作方式

1. **管理员为您的组织启用 Company Brain**，如有需要还可启用行业模板。请参阅[任务及其所在位置](tasks-and-where-to-find-them.md)。
2. **您将文档上传**到知识库（PDF、扫描版 PDF、Word、Excel、Markdown、文本、照片）。
3. **您在 Chat 中提问**并选择一个智能体。请参阅[选择合适的智能体](choose-the-right-agent.md)。
4. **您打开答案下方的来源**，并在文档中确认数值。

## 它不是什么

Company Brain 是**带来源的研究辅助工具**。它不能取代对原件的核对，也不会替您做决定。

* 它**不提供法律意见**，也不做审批、付款或合规方面的决定。
* 它**不是档案库**。原件仍应保存在您的档案库或文档管理系统中。
* 它**不能取代 DocBits 中的报表和看板**。针对大量文档的汇总、列表和筛选（“所有金额超过 10,000 欧元的未结发票”）来自 DocBits 看板和已提取的字段。
* 它**不是经过验证的系统**。在生命科学等受监管领域，请仅将其用作查找辅助工具。

在对重要决定依赖它之前，请阅读[它能做什么、不能做什么](what-it-can-and-cannot-do.md)。

## 本部分内容

| 页面 | 用途 |
| --- | --- |
| [任务及其所在位置](tasks-and-where-to-find-them.md) | 查找每项任务的点击位置：设置、上传、提问、核对来源、管理知识库 |
| [选择合适的智能体](choose-the-right-agent.md) | 了解内置智能体，并为您的问题选择合适的智能体 |
| [知识图谱](knowledge-graph.md) | 了解开关 **Enable Entity-Relationship Extraction** 的作用、代价以及如何使用结果 |
| [审核连接类型](review-connection-types.md) | 批准、修改或拒绝助手为知识图谱提出的连接类型，并可撤销每个决定 |
| [选择连接的来源](set-connection-source.md) | 仅允许某种连接类型或某类条目来自特定来源，例如订单只来自表格 |
| [在聊天中解释计量单位差异](uom-reconcile.md) | 询问为什么发票的数量、单位或价格与订单、收货单和提单不一致，并阅读答案 |
| [在聊天中解释发票处理时间](invoice-processing-times.md) | 询问发票为何延迟付款，并阅读按步骤列出天数的答案 |
| [设置发票处理时间](invoice-processing-times-setup.md) | 管理员：按组织启用该功能并进行检查 |
| [设置计量单位核对](uom-reconcile-setup.md) | 管理员：按组织启用该功能，检查主数据和容差 |
| [故障排除](troubleshooting.md) | 查找症状及有帮助的操作 |
| [它能做什么、不能做什么](what-it-can-and-cannot-do.md) | 了解限制以及已测试的内容 |
| [模型、限制和术语表](models-limits-glossary.md) | 了解使用哪些类型的模型、知识图谱存放在哪里、其限制以及使用的术语 |
| [在助手中使用网络搜索](web-search-use.md) | 用户：提出需要公开信息的问题，阅读来源并了解限制 |
| [启用并控制网络搜索](web-search-admin.md) | 管理员：启用可选的网络搜索，设置确认，并了解数据保护和限制 |
| [行业模板](industry-templates/README.md) | 了解适合您所在行业的模板提供什么，以及示例问题 |

{% hint style="warning" %}
我们用于测试的演示文档简短而清晰。助手处理您的文档（例如冗长的合同、手写件或质量较差的复印件）时效果如何，只有使用您自己文档的试点才能说明。
{% endhint %}
