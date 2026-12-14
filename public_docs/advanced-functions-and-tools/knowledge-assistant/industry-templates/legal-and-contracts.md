# 面向法务与合同的 Company Brain

## 面向律师的练习

[下载练习包 · 四个文件夹中的十二份虚构 PDF](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/zh/public_docs/.gitbook/assets/Company-Brain-12-zh.zip)

为给委托人的回电做准备。打开文件夹 04，其中有三份虚构文件。A 是催款函，B 是 Studio Westbogen 的报价，C 是一份内部通话记录。

在 Company Brain 中启动一个新对话。点击回形针图标并选择这三份 PDF。将文件名与图片比对，然后提出这个问题。

> 在 FL-2026-017 案中，对方提议支付多少？请区分付款要求、附条件的提议与内部意向。每行注明金额和文件名。仅依据三份 PDF 简要回答。

<figure><img src="../../../.gitbook/assets/cb-course-law-zh.png" alt="打开该问题及对应的示例文件，并检查检索到的位置。"><figcaption><p>打开该问题及对应的示例文件，并检查检索到的位置。</p></figcaption></figure>

请核对每份原件。A 中列明 12,000 欧元。Studio Westbogen 在 B 中报价 8,500 欧元，但以管理层书面同意为前提，该同意尚未取得。C 中的 9,500 欧元仅在内部讨论过。

在回电记录中写明缺少哪项同意。将其与委托人尚未给出的批准区分开来。内部谈判金额保留在卷宗中。

为做反向验证，请打开一个仅包含 A 和 C 的新对话。询问对方的报价。若没有 B，内部数字不得显示为有据可查的报价。

对于周期性检查，请按委托事项和读取权限划分知识库。智能体应对每项陈述注明当事方、日期、金额、前提条件和来源。请先手动测试该任务。之后让其汇总尚未取得的同意事项。期限监控、法律评估和文件发送仍由律所负责。

[返回练习包和步骤顺序](../knowledge-transfer.md)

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
