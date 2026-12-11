# 面向法务与合同的 Company Brain

某个当事方有哪些合同，它们何时结束，第 7 条写了什么？答案连同合同中的位置一并给出，合同部门可以在那里核对。

{% hint style="info" %}
本页的示例使用**虚构的演示数据**：十份虚构的合同。公司名称、合同编号和日期均为编造。
{% endhint %}

## 模板提供什么

管理员在 **Company Brain** → **设置** → **Organisation** → **行业模板**下启用该模板。请参阅[管理](../administration.md)。之后卡片会显示“3 代理 · 3 知识库”。

**知识库**（您把自己的文档上传到其中）：

* Contracts and amendments（德语：Verträge und Nachträge）：已签署或已批准的合同。只上传最终版本，不要上传草稿。该知识库会构建包含合同当事方、期限和通知期限的知识图谱。
* Notices and correspondence（德语：Kündigungen und Schriftverkehr）：关于合同的终止通知、催告和信函。请在文件名或第一行写上合同编号、日期和发件人。
* Contract templates and policies（德语：Vertragsmuster und Richtlinien）：模板、条款模块和内部政策，并附版本号。模板仅在合同引用它时才适用。

**智能体**（您在聊天中选择其一）：

* Contract parties（德语：Vertragsparteien-Auskunft）：谁是哪份合同的当事方，以及某个当事方有哪些合同。它使用知识图谱并显示来源。
* Clause lookup（德语：Klausel-Auskunft）：在合同和模板中查找条款，并连同章节和文档逐字引用。合同优先于模板。它不作解释。
* Contract deadline watch（德语：Fristenwächter Verträge）：仅根据合同给出期限届满日和通知期限。每周一 07:00 列出未来 90 天内结束的合同，并标出往来信函已经终止的合同。该自动化创建后处于**已暂停**状态。请参阅[自动化](../automations.md)。

名称和描述会以开启该模板的人所用的语言创建。

## 先开启知识图谱

知识库 **Contracts and amendments** 会构建知识图谱。为此，管理员必须在 **Company Brain** → **设置** → **Organisation** → **Functions** 下开启功能 **Knowledge graph**。请参阅[知识图谱](../knowledge-graph.md)。

* 图谱只根据功能开启之后读取的文档构建。已经在 DocBits 中的合同请重新上传。
* 没有该功能，智能体 **Contract parties** 就没有可供查询的图谱。请在上传合同之前开启该功能。
* 日期按年-月-日存储，以便对期限进行排序和筛选。
* 没有结束日期的合同在图谱中没有“结束于”条目。

## 演示集中的示例问题

模板附带十份虚构的合同（租赁、维护、框架供货、软件许可、服务、融资租赁、保密、保险、合作和咨询协议），以及一份预期结果文件。

| 问题 | 预期答案 |
| --- | --- |
| 哪些合同在 2027 年到期？（Contract deadline watch） | 十份中的五份：租赁、维护、软件许可、保险和合作协议。 |
| Feldmark Getränke KG 是哪些合同的当事方？（Contract parties） | 五份合同：租赁、维护、框架供货、融资租赁和保险。 |
| 合作协议 KV-2026-019 的当事方是谁？（Contract parties） | 三方：Nordlicht Lagerhaus GmbH、Rollgut Leasing AG 和 Spedition Wiesengrund GmbH。 |
| 咨询协议 BV-2026-061 何时结束？（Contract deadline watch） | 无固定期限。文档中没有结束日期。 |

这些答案是测试文档中写明的数值。对这些问题的完整验收运行尚未完成。

<!-- Belegstand: Erwartungen aus docbits/templates/recht/testdocs/erwartungen.yaml (Fragen R1 bis R4). Abnahmelauf (Parteien-Recall >= 0,9, Enddatum exakt bei >= 8 von 9) steht aus (Gate G6 der Video-Skripte). Nach der Abnahme den letzten Satz ersetzen. -->

## 哪些仍由您负责

* **核对：**每个答案都注明来源。在采取行动之前，请打开来源并阅读条款。如果您的文档中没有相关内容，智能体会说“文档中没有”。
* **控制：**该模板在管理员开启之前一直处于关闭状态。关闭后会移除智能体。您的文档和知识库保留。
* **隔离：**文档和答案按组织隔离。
* **决定：**智能体负责查找和比较。它们**不提供法律意见**。最晚的可终止日期不会被计算：智能体只根据合同指出期限届满日和通知期限，并指向合同条款。由法务部门决定。
* **期限清单：**每周清单是自动预选，并非完整的期限清单。

## 未用演示集测试的内容

该模板用于您自己的合同时效果如何，例如冗长的合同、扫描件、手写件或措辞不寻常的补充协议，只有使用您自己文档的试点才能说明。请参阅[它能做什么、不能做什么](../what-it-can-and-cannot-do.md)。
