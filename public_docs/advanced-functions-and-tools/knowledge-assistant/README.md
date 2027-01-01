# Company Brain

[在 macOS 和 Windows 上安装 Company Brain](install-company-brain.md)

[12 个多智能体协作案例](multi-agent-use-cases.md)

[多智能体协作实战](multi-agent.md)

**当经验最丰富的同事离职时**

周五，服务主管退休了。周一，客户询问何时能收到关于“蓝色七号”的答复。新同事既不知道这个昵称指什么，也不了解服务合同中的例外条款。

[学习路径 · 知识传递](knowledge-transfer.md) · [律所与合同审查](industry-templates/legal-and-contracts.md)

{% file src="../../.gitbook/assets/Company-Brain-12-zh.zip" %}
下载练习包 · 四个文件夹中的十二份虚构 PDF
{% endfile %}

**五月份我们能拿到泵 7 的两份证书吗？**

采购部门找到一份在四月 30 日到期的证书。只搜索到期日期会漏掉第二项要求。产品数据表还列出了一种材料证书，而这种证书没有截止日期。采购员需要**申请一次续期，并澄清一个缺失的日期**。

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/episodes/knowledge-assistant/certificate-review/f1acff929bce/zh.mp4" %}

[观看带中文字幕的视频](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/v3/zh/a2f5a2bc854a48c7/index.html?v=company-brain-certificate-review) · [探索九个行业视频](industry-templates/README.md)

## 用三份文档试一试

使用 **2027 年四月 1 日** 作为测试日期。下载这些虚构文档，并将三份文档都放入同一个知识库。

* [产品数据表 P7](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/knowledge-assistant/certificate-review/v1/en/P7.pdf) 将 Demo Nord 列为供应商，并列出了两份所需的证书。
* [检验证书 Z17](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/knowledge-assistant/certificate-review/v1/en/Z17.pdf) 包含一个到期日期。
* [材料证书 Z18](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/knowledge-assistant/certificate-review/v1/en/Z18.pdf) 列出了材料，且未给出到期日期。

### 知识库如何帮助您回答这个问题

在 **Knowledge Base** 下，[创建一个基于文档的知识库](set-up-a-knowledge-base.md)，名称为“Suppliers”。在 **Advanced** 下，趁知识库仍为空时同时选择 **RAG Search** 和 **Wiki**。在本示例中，还请为您的组织启用[知识图谱](knowledge-graph.md)，并为该知识库启用关系提取。上传这些文件并等待处理完成。

| 团队问题 | Company Brain 如何提供帮助 | 需要核对什么 |
| --- | --- | --- |
| “Z17 什么时候到期？” | **RAG** 指*检索增强生成*。搜索会检索相关段落，并将它们交给语言模型，以便在[聊天](chat-with-sources.md)中回答您的问题。 | 打开 Z17 的第 1 页，读取“Valid through”。 |
| “Demo Nord 供应什么？” | **wiki** 会创建相互链接的主题页面。新同事可以了解该供应商和产品，并沿着链接找到相关文档。 | 在原始来源中确认细节。 |
| “这台泵还需要什么？” | **graph** 可以把 Demo Nord 与 P7 关联起来，也可以把 P7 与 Z17 和 Z18 关联起来。即使您只知道 Z17，也能发现第二份证书。 | 将这些关联与产品数据表进行比较。图谱可能会遗漏某个关联。 |

### 保存这项检查，让整个团队都能重复执行

聊天只能处理单个问题。为确保每个人在下一台泵上都会检查缺失的日期，请选择 **Agents → Create Agent**。将[智能体](agents.md)命名为“Certificate reviewer”，选择 Suppliers 知识库，并将这条指令保存在 **Prompts** 下。

> 仅使用 Suppliers 知识库。找出产品数据表对所需产品要求的每一份证书。按所提供的日期检查每份证书。将未来 30 天内到期的证书与缺失日期的证书分开列出。包括产品、证书编号、发现、来源文件和页码。标记缺失的文档。切勿编造日期。

在聊天中选择 **Certificate reviewer**，并提问“检查 P7 在 2027 年四月 1 日的情况”。将回答与此**预期核对清单**进行比较。

| 发现 | 依据 | 下一步 |
| --- | --- | --- |
| Z17 将在 30 天内到期 | Z17.pdf，第 1 页，有效期至 2027 年四月 30 日 | 申请五月份的续期 |
| Z18 没有截止日期 | Z18.pdf，第 1 页，无有效期 | 向供应商确认有效性。缺少日期并不代表已经过期。 |

### 每周一执行相同的审查

选择 **Automations → New automation**。输入“每周一上午 7 点，让 Certificate reviewer 按运行当天的日期检查 P7。显示带有来源的未结问题。”选择团队的时区以及 **Read only**。先使用 **Run now** 进行测试，并在历史记录中查看结果，然后再启用[计划](automations.md)。

采购部门每周都可以从这些未结问题入手。当新证书到达时，团队会更新知识库。智能体始终沿用同样的审查规则。由团队决定由谁联系供应商，以及该泵是否可以批准。

## 更多入门视频

**怎样把一次提问变成每周检查？**

在聊天中提问，打开知识库中的原文核对答案。通过 Wiki 了解背景，用知识图谱查看各份文档之间的关系。让自定义智能体执行同样的检查，确认结果后再设置每周运行。

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/episodes/knowledge-assistant/company-brain-xiaohei/7464d773891d/zh.mp4" %}

_Company Brain · 中文 · 2:03_

[观看带中文字幕的视频](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/v3/zh/a2f5a2bc854a48c7/index.html?v=company-brain-overview) · [下载 Company Brain 视频](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/episodes/knowledge-assistant/company-brain-xiaohei/7464d773891d/zh.mp4)

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/rag/overview/v2/en.mp4" %}

_使用虚构数据的演示 · 英文 · 1:23 分钟 · FullHD_

[带字幕的视频](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/rag/overview/v2/en.html) · [下载视频](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/rag/overview/v2/en.mp4)

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/knowledge-assistant/company-brain-swiss/v1/en.mp4" %}

_DocBits Company Brain 78 秒：从零散的文档到带来源的答案 · 使用虚构数据的演示 · 英文 · 1:18 分钟 · FullHD_

[下载视频](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/knowledge-assistant/company-brain-swiss/v1/en.mp4)

<figure><img src="../../.gitbook/assets/cb-chat-start-zh.png" alt="Company Brain with the tabs Chat, Knowledge Base, Agents, Automations, Toolbox, Shared Space and Settings, and an empty chat with the input field"><figcaption><p>DocBits 客户端中的 Company Brain：顶部是选项卡，下方是空聊天。</p></figcaption></figure>

<figure><img src="../../.gitbook/assets/ka-source-preview-en.png" alt="Chat answer about a change order with the source preview on the right showing the scanned document and the note Found on page 1"><figcaption><p><em>图示语言 · 英语</em> — 带来源的答案：文档在聊天旁边打开。</p></figcaption></figure>

{% hint style="info" %}
本部分的所有示例均使用**虚构的演示数据**：虚构的公司、文档编号、金额和数值。它们仅用于说明助手的工作方式，并非客户数据，也不是对您的文档会得到何种结果的承诺。
{% endhint %}

## 基本构件

| 构件 | 它是什么 | 在哪里找到 |
| --- | --- | --- |
| **Knowledge base** | 存放您文档的书架。DocBits 读取这些文档（包括扫描件和照片）并使其可被搜索。 | **Knowledge Base** 选项卡，请参阅[设置知识库](set-up-a-knowledge-base.md) |
| **Chat** | 对话。您提问，智能体查找并显示每个答案的来源。 | **Chat** 选项卡，请参阅[带来源的聊天](chat-with-sources.md) |
| **Agent** | 带有固定指令和固定知识库的专家。有内置智能体，您也可以创建自己的，甚至只需一句话。 | **Agents** 选项卡，请参阅[智能体](agents.md) |
| **Automation** | 自行重复运行的任务，例如每周一 07:00 的报告。 | **Automations** 选项卡，请参阅[自动化](automations.md) |
| **Approval** | 助手在修改任何内容之前先询问。由您决定它可以行动到什么程度。 | **Settings** → **Assistant**，请参阅[审批与权限等级](approvals.md) |
| **Knowledge graph** | 一幅跨文档关联在一起的当事方、合同和日期的地图。可选。 | 知识库的 **Graph** 选项卡，请参阅[知识图谱](knowledge-graph.md) |
| **Industry template** | 为您的行业预先准备的三个知识库和三个智能体。提供九个行业。 | **Settings** → **Organisation**，请参阅[行业模板](industry-templates/README.md) |

## 您可以用它做什么

* **用日常语句提问。** 例如：“供货合同 LV-2607-9239 适用哪些付款条件和通知期限？”您会得到数值以及读取该数值的文档。
* **使用有效版本。** 如果某个文档有两个版本，助手会给出较新版本的数值，并告诉您它取代了哪个版本。如果两个文档相互矛盾，它会列出两个数值及其来源，而不是自行选择其一。
* **得到“文档中没有”，而不是编造的数字。** 如果信息不在您上传的文档中，助手会如实说明。这是可以据以行动的答案：缺少文档。
* **读取文档的扫描件和照片。** 扫描版 PDF 通过文字识别读取，之后即可被搜索和查询。
* **用您的语言提问。** 在我们的测试中，答案使用的是提问所用的语言（测试了德语、英语和法语），即使文档是用另一种语言撰写的。
* **用一句话描述智能体。** Company Brain 会提出知识库和指令。请参阅[智能体](agents.md)。
* **让问题按计划运行。** 请参阅[自动化](automations.md)。
* **从行业模板开始。** 管理员可以启用九个行业之一的模板，获得现成的知识库和智能体。请参阅[行业模板](industry-templates/README.md)。

## 四个步骤了解其工作方式

1. **管理员为您的组织启用 Company Brain**，如有需要还可启用行业模板。请参阅[管理](administration.md)。
2. **您将文档上传**到知识库（PDF、扫描版 PDF、Word、Excel、Markdown、文本、照片）。
3. **您在聊天中提问**并选择一个智能体。请参阅[带来源的聊天](chat-with-sources.md)。
4. **您打开答案下方的来源**，并在文档中确认数值。

当一个问题值得重复提出时，请为它创建一个智能体，再创建一个按计划运行它的自动化。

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
| [什么是 DocBits 知识库？](what-is-the-knowledge-base.md) | 把知识库理解为存放您文档的书架 |
| [设置知识库](set-up-a-knowledge-base.md) | 创建知识库时选择类型、索引、描述和文档类型 |
| [带来源的聊天](chat-with-sources.md) | 提问、选择智能体、打开来源，并读懂每个答案所显示的内容 |
| [智能体](agents.md) | 选择内置智能体、用一句话描述新智能体，或让多个智能体分担一项任务 |
| [自动化](automations.md) | 按计划运行一个问题并阅读结果 |
| [审批与权限等级](approvals.md) | 决定助手可以行动到什么程度，并批准或拒绝它的修改 |
| [知识图谱](knowledge-graph.md) | 开启当事方、合同和日期的地图，并提出跨文档的问题 |
| [行业模板](industry-templates/README.md) | 了解适合您所在行业的模板提供什么，以及示例问题 |
| [积分与计费](credits-and-billing.md) | 了解导入文档如何使用积分 |
| [管理](administration.md) | 管理员：启用 Company Brain、模板、功能和子组织 |
| [任务及其所在位置](tasks-and-where-to-find-them.md) | 查找每项任务的点击位置 |
| [选择合适的智能体](choose-the-right-agent.md) | 了解内置智能体，并为您的问题选择合适的智能体 |
| [审核连接类型](review-connection-types.md) | 批准、修改或拒绝助手为知识图谱提出的连接类型，并可撤销每个决定 |
| [选择连接的来源](set-connection-source.md) | 仅允许某种连接类型或某类条目来自特定来源 |
| [在聊天中解释计量单位差异](uom-reconcile.md) | 询问为什么发票的数量、单位或价格与订单、收货单和提单不一致 |
| [在聊天中解释发票处理时间](invoice-processing-times.md) | 询问发票为何延迟付款，并阅读按步骤列出天数的答案 |
| [设置发票处理时间](invoice-processing-times-setup.md) | 管理员：按组织启用该功能并进行检查 |
| [设置计量单位核对](uom-reconcile-setup.md) | 管理员：按组织启用该功能，检查主数据和容差 |
| [知识库：读取什么以及如何提问](knowledge-bases-and-search.md) | 了解 DocBits 从文档中读取什么，以及如何询问确切的数值 |
| [故障排除](troubleshooting.md) | 查找症状及有帮助的操作 |
| [它能做什么、不能做什么](what-it-can-and-cannot-do.md) | 了解限制以及已测试的内容 |
| [模型、限制和术语表](models-limits-glossary.md) | 了解使用哪些类型的模型、知识图谱存放在哪里、其限制以及使用的术语 |
| [在助手中使用网络搜索](web-search-use.md) | 用户：提出需要公开信息的问题并了解限制 |
| [启用并控制网络搜索](web-search-admin.md) | 管理员：启用可选的网络搜索并了解数据保护和限制 |

{% hint style="warning" %}
我们用于测试的演示文档简短而清晰。请用少量您自己的文档开展试点，尤其是冗长的合同、手写笔记或质量较差的复印件。请将答案与原件核对。
{% endhint %}
