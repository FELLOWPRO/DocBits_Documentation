# 面向电气与工业产品行业的 Company Brain

在证书交给客户或您承诺支付质保费用之前，一个答案就能显示哪个版本适用、文档是否已过期，以及两份副本是否相互矛盾。

<!-- VIDEO: rag/electrical/v1/en.mp4 noch nicht veröffentlicht -->

{% hint style="info" %}
本页的示例使用**虚构的演示数据**：该行业的 30 份虚构文档。公司名称、文档编号和数值均为编造。
{% endhint %}

## 模板提供什么

管理员在 **Company Brain** → **设置** → **Organisation** → **行业模板** 下为该行业启用模板。请参阅[任务及其所在位置](../tasks-and-where-to-find-them.md)。随后卡片显示“3 代理 · 3 知识库”。

**知识库**（您将文档上传到其中）：

* Product documentation and conformity（德语：Produktdokumentation und Konformität）
* Suppliers and certificates（德语：Lieferanten und Zeugnisse）
* Service, spare parts and warranty（德语：Service, Ersatzteile und Gewährleistung）

**智能体**（您在聊天中选择其一）：

* Conformity assistant（德语：Konformitäts-Assistent）
* Invoice checker for industrial goods（德语：Rechnungsprüfer Industriegüter）
* Weekly report: expiring certificates, declarations and contracts（德语：Wochenbericht: ablaufende Zeugnisse, Erklärungen und Verträge）

名称和说明随模板提供。它们以开启该模板的人所用的语言创建；此处括号中给出德语名称。相同的名称会出现在 **Knowledge Base** 下和 聊天的智能体选择中。

## 演示集中的示例问题

| 问题 | 答案 |
| --- | --- |
| 炉号 SZ-2609-7050 的抗拉强度是否存在相互矛盾的数据？ | 是：原始检验证书中为 399 N/mm²，副本中为 625 N/mm²。两个文件均已列出。 |
| 质保 GB-2610-4566 今天（2026 年 11 月 23 日）是否仍然有效？ | 否。条款写明“valid until 07.02.2025”，尽管文档带有“status: valid”的注记。 |
| 服务报告 SB-2611-4115 目前适用哪个工时？ | 根据第 2 版为 2.6 小时。第 1 版的 9.1 小时不再适用。 |

您可以用德语、英语或法语提问。在我们的测试中，无论文档使用哪种语言，答案都使用提问的语言。

## 由您负责的事项

* **核对：**每个答案都注明其来源。请在采取行动之前打开来源并阅读相关段落。如果某些内容不在您的文档中，助手会说“文档中没有”。
* **控制：**在管理员启用之前，模板处于关闭状态。关闭后助手会被移除；您的文档保留。
* **隔离：**文档和答案按组织隔离。
* **决策：**助手负责查找和比较。批准、付款和评估仍由您的专业人员负责。它不提供法律意见。

## 演示集中未测试的内容

演示集中没有展示将发票与订单进行核对。助手不会放行符合性，也不评估标准；放行和付款仍由您负责。

助手处理您的文档（例如冗长的合同、手写件、印章或质量较差的复印件）时效果如何，只有使用您自己文档的试点才能说明。请参阅[它能做什么、不能做什么](../what-it-can-and-cannot-do.md)。
