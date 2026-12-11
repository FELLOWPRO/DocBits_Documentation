# 面向建筑、楼宇与能源行业的 Company Brain

以有效版本找到您需要的合同价值、变更订单或证书，并给出文档中的确切位置。当变更订单、合同罚金或质保金存在争议时，这会很有帮助。

<!-- VIDEO: rag/construction/v1/en.mp4 noch nicht veröffentlicht -->

{% hint style="info" %}
本页的示例使用**虚构的演示数据**：该行业的 30 份虚构文档。公司名称、文档编号和数值均为编造。
{% endhint %}

## 模板提供什么

管理员在 **Company Brain** → **设置** → **Organisation** → **行业模板** 下为该行业启用模板。请参阅[任务及其所在位置](../tasks-and-where-to-find-them.md)。随后卡片显示“3 代理 · 3 知识库”。

**知识库**（您将文档上传到其中）：

* Construction contracts, change orders and acceptances（德语：Bauverträge, Nachträge und Abnahmen）
* Site, safety and site diary（德语：Baustelle, Sicherheit und Bautagebuch）
* Building and energy certificates（德语：Gebäude- und Energienachweise）

**智能体**（您在聊天中选择其一）：

* Change order and contract checker（德语：Nachtrags- und Vertragsprüfer）
* Deadline watch for construction（德语：Fristenwächter Bau）
* Incoming invoice check for construction（德语：Eingangsrechnungs-Check Bau）

名称和说明随模板提供。它们以开启该模板的人所用的语言创建；此处括号中给出德语名称。相同的名称会出现在 **Knowledge Base** 下和 聊天的智能体选择中。

## 演示集中的示例问题

| 问题 | 答案 |
| --- | --- |
| 请说明变更订单 NT-2605-7869 的追加数量和单价。 | 849.3 m² 和每 m² 76.03 欧元。来源：一份扫描的变更订单报价；点击一下即可显示扫描页面。 |
| 建筑合同 BV-2611-1818 中每个工作日的罚金是否存在相互矛盾的说明？ | 是：原件中为 5.5 ‰，副本中为 7.3 ‰。两个文件均已列出，并且可以打开。 |
| 能效证书 EA-2604-2072 今天（2026 年 11 月 23 日）是否仍然有效？ | 否。该证书有效期至 2025 年 3 月 17 日。 |

您可以用德语、英语或法语提问。在我们的测试中，无论文档使用哪种语言，答案都使用提问的语言。

## 由您负责的事项

* **核对：**每个答案都注明其来源。请在采取行动之前打开来源并阅读相关段落。如果某些内容不在您的文档中，助手会说“文档中没有”。
* **控制：**在管理员启用之前，模板处于关闭状态。关闭后助手会被移除；您的文档保留。
* **隔离：**文档和答案按组织隔离。
* **决策：**助手负责查找和比较。批准、付款和评估仍由您的专业人员负责。它不提供法律意见。

## 演示集中未测试的内容

演示集中没有测试将收到的发票与合同进行核对：其中不含发票。助手在 Chat 中回答问题；它们不会自动核对每张收到的发票。

助手处理您的文档（例如冗长的合同、手写件、印章或质量较差的复印件）时效果如何，只有使用您自己文档的试点才能说明。请参阅[它能做什么、不能做什么](../what-it-can-and-cannot-do.md)。
