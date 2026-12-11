# 面向生命科学行业的 Company Brain

在审核员之前，自行发现已过期的供应商文档、被取代的版本和相互矛盾的数字。每个答案都会显示文档、其版本和状态以及相关段落。

<!-- VIDEO: rag/life-sciences/v1/en.mp4 noch nicht veröffentlicht -->

{% hint style="info" %}
本页的示例使用**虚构的演示数据**：该行业的 30 份虚构文档。公司名称、文档编号和数值均为编造。
{% endhint %}

## 模板提供什么

管理员在 **Company Brain** → **设置** → **Organisation** → **行业模板** 下为该行业启用模板。请参阅[任务及其所在位置](../tasks-and-where-to-find-them.md)。随后卡片显示“3 代理 · 3 知识库”。

**知识库**（您将文档上传到其中）：

* Controlled documents (SOP library)（德语：Gelenkte Dokumente (SOP-Bibliothek)）
* Regulations and guidelines (with status date)（德语：Regelwerke und Leitlinien (mit Stand)）
* Suppliers, quality agreements and certificates（德语：Lieferanten, Qualitätsvereinbarungen und Zertifikate）

**智能体**（您在聊天中选择其一）：

* SOP lookup（德语：SOP-Auskunft）
* Regulatory researcher（德语：Regulatorik-Rechercheur）
* Weekly certificate and deadline report（德语：Wöchentlicher Zertifikats- und Fristenbericht）

名称和说明随模板提供。它们以开启该模板的人所用的语言创建；此处括号中给出德语名称。相同的名称会出现在 **Knowledge Base** 下和 聊天的智能体选择中。

## 演示集中的示例问题

| 问题 | 答案 |
| --- | --- |
| 审核报告 AB-2606-5182 今天（2026 年 11 月 23 日）是否仍然有效？ | 否。其有效期至 2025 年 7 月 3 日，尽管文档本身写着“Status: valid”。 |
| 质量协议 QV-2606-2101 中目前有效的审核间隔是多少？ | 根据第 2 版为 33 个月。第 1 版为 25 个月，已被取代。两个文件均作为来源列出。 |
| 指南摘录 LL-2609-9744 中 0.5 µm 颗粒限值的数字是否相互矛盾？ | 是：原件中为每 m³ 342,228 个，副本中为每 m³ 290,560 个，并附两个来源。 |

您可以用德语、英语或法语提问。在我们的测试中，无论文档使用哪种语言，答案都使用提问的语言。

## 由您负责的事项

* **核对：**每个答案都注明其来源。请在采取行动之前打开来源并阅读相关段落。如果某些内容不在您的文档中，助手会说“文档中没有”。
* **控制：**在管理员启用之前，模板处于关闭状态。关闭后助手会被移除；您的文档保留。
* **隔离：**文档和答案按组织隔离。
* **决策：**助手负责查找和比较。批准、付款和评估仍由您的专业人员负责。它不提供法律意见。

## 演示集中未测试的内容

Company Brain 是查找辅助工具。它**不是经过验证的 GxP 系统**，既不能取代您的质量管理体系，也不能取代您的期限登记册。每个答案都是一个指引，您需要对照原件进行核对。患者数据和原始研究数据不应放入知识库。演示集中不包含 CAPA 或偏差报告、批记录或培训记录，因此我们对这些不作任何说明。

助手处理您的文档（例如冗长的合同、手写件、印章或质量较差的复印件）时效果如何，只有使用您自己文档的试点才能说明。请参阅[它能做什么、不能做什么](../what-it-can-and-cannot-do.md)。
