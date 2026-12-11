# 面向化工行业的 Company Brain

在有人依据旧版本、相互矛盾的证书或已过期的规格采取行动之前，只需一个问题就能显示哪个数值适用以及它写在哪里。

<!-- VIDEO: rag/chemicals/v1/en.mp4 noch nicht veröffentlicht -->

{% hint style="info" %}
本页的示例使用**虚构的演示数据**：该行业的 30 份虚构文档。公司名称、文档编号和数值均为编造。
{% endhint %}

## 模板提供什么

管理员在 **Company Brain** → **设置** → **Organisation** → **行业模板** 下为该行业启用模板。请参阅[任务及其所在位置](../tasks-and-where-to-find-them.md)。随后卡片显示“3 代理 · 3 知识库”。

**知识库**（您将文档上传到其中）：

* Safety data sheets and substance data（德语：Sicherheitsdatenblätter und Stoffdaten）
* Batches and certificates（德语：Chargen und Zertifikate）
* Compliance and deadlines（德语：Compliance und Fristen）

**智能体**（您在聊天中选择其一）：

* Safety data sheet checker（德语：SDB-Prüfer）
* Invoice reconciliation for chemicals（德语：Rechnungsabgleich Chemie）
* Weekly report of deadlines and certificates（德语：Wochenbericht Fristen und Zertifikate）

名称和说明随模板提供。它们以开启该模板的人所用的语言创建；此处括号中给出德语名称。相同的名称会出现在 **Knowledge Base** 下和 聊天的智能体选择中。

## 演示集中的示例问题

| 问题 | 答案 |
| --- | --- |
| 检验报告 PB-2601-4654 中的数量阈值目前适用哪个数值？ | 根据第 2 版为 161 t。第 1 版为 285 t，已不再有效。两个文件均已链接。 |
| 批次 CH-2601-6586 的含水量是否存在相互矛盾的说明？ | 是：原件中为 0.93 %，副本中为 1.36 %，并各自附有文件名。 |
| 规格 SP-2601-6995 今天（2026 年 11 月 23 日）是否仍然有效？ | 否。文档注明“valid until 27.05.2025”。 |

您可以用德语、英语或法语提问。在我们的测试中，无论文档使用哪种语言，答案都使用提问的语言。

## 由您负责的事项

* **核对：**每个答案都注明其来源。请在采取行动之前打开来源并阅读相关段落。如果某些内容不在您的文档中，助手会说“文档中没有”。
* **控制：**在管理员启用之前，模板处于关闭状态。关闭后助手会被移除；您的文档保留。
* **隔离：**文档和答案按组织隔离。
* **决策：**助手负责查找和比较。批准、付款和评估仍由您的专业人员负责。它不提供法律意见。

## 演示集中未测试的内容

演示集中没有测试发票核对，也没有测试按章节（第 1 至 16 节）阅读安全数据表。助手是查找辅助工具：它不能取代安全数据表或风险评估，也不提供法律意见。

助手处理您的文档（例如冗长的合同、手写件、印章或质量较差的复印件）时效果如何，只有使用您自己文档的试点才能说明。请参阅[它能做什么、不能做什么](../what-it-can-and-cannot-do.md)。
