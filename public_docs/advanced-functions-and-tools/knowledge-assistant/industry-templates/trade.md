# 面向贸易与批发行业的 Company Brain

在您批准发票、对交货提出投诉或续签合同之前，约定的条款及其在文档中的位置就摆在您面前。

<!-- VIDEO: rag/trade/v1/en.mp4 noch nicht veröffentlicht -->

{% hint style="info" %}
本页的示例使用**虚构的演示数据**：该行业的 30 份虚构文档。公司名称、文档编号和数值均为编造。
{% endhint %}

## 模板提供什么

管理员在 **Company Brain** → **设置** → **Organisation** → **行业模板** 下为该行业启用模板。请参阅[任务及其所在位置](../tasks-and-where-to-find-them.md)。随后卡片显示“3 代理 · 3 知识库”。

**知识库**（您将文档上传到其中）：

* Supplier contracts and terms（德语：Lieferantenverträge und Konditionen）
* Article and product documentation（德语：Artikel- und Produktdokumentation）
* Supplier compliance and certificates（德语：Lieferanten-Compliance und Zertifikate）

**智能体**（您在聊天中选择其一）：

* Terms checker（德语：Konditionen-Prüfer）
* Complaints assistant（德语：Reklamations-Assistent）
* Weekly deadline report（德语：Wöchentlicher Fristenbericht）

名称和说明随模板提供。它们以开启该模板的人所用的语言创建；此处括号中给出德语名称。相同的名称会出现在 **Knowledge Base** 下和 聊天的智能体选择中。

## 演示集中的示例问题

| 问题 | 答案 |
| --- | --- |
| 请说明供货合同 LV-2607-9239 的付款期限和通知期限。 | 16 天和 11 个月。来源：一份扫描的合同。 |
| 物品 AR-2605-3582 的包装单位是否存在相互矛盾的说明？ | 是：原件中为 123 件，副本中为 84 件。两个文件均已列出。 |
| 投诉记录 RK-2604-5870 今天（2026 年 11 月 23 日）是否仍然有效？ | 否。其有效期至 2025 年 5 月 9 日，并提示文档仍写着“status: valid”。 |

您可以用德语、英语或法语提问。在我们的测试中，无论文档使用哪种语言，答案都使用提问的语言。

## 由您负责的事项

* **核对：**每个答案都注明其来源。请在采取行动之前打开来源并阅读相关段落。如果某些内容不在您的文档中，助手会说“文档中没有”。
* **控制：**在管理员启用之前，模板处于关闭状态。关闭后助手会被移除；您的文档保留。
* **隔离：**文档和答案按组织隔离。
* **决策：**助手负责查找和比较。批准、付款和评估仍由您的专业人员负责。它不提供法律意见。

## 演示集中未测试的内容

演示集中没有测试将发票与框架合同进行核对以及起草投诉，因为其中不含发票。助手不会付款、终止合同或发送任何内容。

助手处理您的文档（例如冗长的合同、手写件、印章或质量较差的复印件）时效果如何，只有使用您自己文档的试点才能说明。请参阅[它能做什么、不能做什么](../what-it-can-and-cannot-do.md)。
