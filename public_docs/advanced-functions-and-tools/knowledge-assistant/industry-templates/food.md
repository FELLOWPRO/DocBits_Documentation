# 面向食品与饮料行业的 Company Brain

在审核之前，您可以有针对性地核对数字和文档版本，并将原始文档放在一旁：例如供应商证书、规格或 CCP 记录，前提是这些文档已在您的知识库中。

*视频语言 · 英语*

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/rag/food/v3/en.mp4" %}

_使用虚构数据的演示 · 英文 · 1:55 分钟 · Full HD_

[带字幕的视频](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/rag/food/v3/en.html) · [下载视频](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/rag/food/v3/en.mp4)

{% hint style="info" %}
本页的示例使用**虚构的演示数据**：该行业的 30 份虚构文档。公司名称、文档编号和数值均为编造。
{% endhint %}

## 模板提供什么

管理员在 **Company Brain** → **设置** → **Organisation** → **行业模板** 下为该行业启用模板。请参阅[任务及其所在位置](../tasks-and-where-to-find-them.md)。随后卡片显示“3 代理 · 3 知识库”。

**知识库**（您将文档上传到其中）：

* Suppliers and traceability（德语：Lieferanten und Rückverfolgung）
* Specifications and labelling（德语：Spezifikationen und Kennzeichnung）
* Quality system and HACCP（德语：Qualitätssystem und HACCP）

**智能体**（您在聊天中选择其一）：

* Recall and traceability assistant（德语：Rückruf- und Rückverfolgungs-Assistent）
* Specification and allergen assistant（德语：Spezifikations- und Allergen-Assistent）
* Weekly certificate and audit deadlines（德语：Wöchentliche Zertifikats- und Auditfristen）

名称和说明随模板提供。它们以开启该模板的人所用的语言创建；此处括号中给出德语名称。相同的名称会出现在 **Knowledge Base** 下和 聊天的智能体选择中。

## 演示集中的示例问题

| 问题 | 答案 |
| --- | --- |
| 证书 IFS-2606-4336 目前有效的审核结果是多少？ | 根据第 2 版为 78.6 %。它取代了结果为 97.5 % 的第 1 版。 |
| 规格 RS-2605-5290 的保质期是否存在相互矛盾的说明？ | 是：原件中为 269 天，副本中为 464 天。两个文件均已链接。 |
| 请给出 CCP 记录 CCP-2610-4258 的关键限值和偏差。 | 67 °C 和 2 次偏差，读取自一份扫描记录。 |

您可以用德语、英语或法语提问。在我们的测试中，无论文档使用哪种语言，答案都使用提问的语言。

## 由您负责的事项

* **核对：**每个答案都注明其来源。请在采取行动之前打开来源并阅读相关段落。如果某些内容不在您的文档中，助手会说“文档中没有”。
* **控制：**在管理员启用之前，模板处于关闭状态。关闭后助手会被移除；您的文档保留。
* **隔离：**文档和答案按组织隔离。
* **决策：**助手负责查找和比较。批准、付款和评估仍由您的专业人员负责。它不提供法律意见。

## 演示集中未测试的内容

助手不批准标签，不决定是否召回，也不封锁供应商。它显示您的文档所写的内容。针对大量文档的列表和合计仍来自您的 DocBits 看板或 ERP。

助手处理您的文档（例如冗长的合同、手写件、印章或质量较差的复印件）时效果如何，只有使用您自己文档的试点才能说明。请参阅[它能做什么、不能做什么](../what-it-can-and-cannot-do.md)。
