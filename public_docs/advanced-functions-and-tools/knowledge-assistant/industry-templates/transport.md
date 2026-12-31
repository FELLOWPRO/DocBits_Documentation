# 面向运输、海关与航空零部件行业的 Company Brain

承运人询问究竟是谁在什么时候发现了损坏。请查询货物 CMR-2602-1062 的备注。打开运单，找到“pallet tipped”。这条记录证明了损坏。责任仍未确定。

[从聊天到每周清单：借助 RAG、wiki、图谱和自定义智能体——视频与三份练习文件](../README.md)

## 关于运单的两点说明

**运单上的备注能证明什么？**

视频将运单上的备注译为“托盘倾倒”。回复承运人之前，请打开运单核对原文。仅凭这条备注无法确定责任归属。

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/episodes/knowledge-assistant/industry-transport/5bd09a58b6f5/zh.mp4" %}

[观看带中文字幕的视频](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/v3/zh/a2f5a2bc854a48c7/index.html?v=company-brain-transport) · [下载视频](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/episodes/knowledge-assistant/industry-transport/5bd09a58b6f5/zh.mp4)

[创建知识库](../set-up-a-knowledge-base.md) · [设置智能体](../agents.md) · [全部九个行业视频](README.md)

## 演示文档中的更多示例

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/rag/transport/v2/en.mp4" %}

_使用虚构数据的演示 · 英文 · 1:32 分钟 · Full HD_

[带字幕的视频](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/rag/transport/v2/en.html) · [下载视频](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/rag/transport/v2/en.mp4)

{% hint style="info" %}
本页的示例使用**虚构的演示数据**：该行业的 30 份虚构文档。公司名称、文档编号和数值均为编造。
{% endhint %}

## 模板提供什么

管理员在 **Company Brain** → **Settings** → **Organisation** → **Industry templates** 下为该行业启用模板。请参阅[任务及其所在位置](../tasks-and-where-to-find-them.md#switch-on-an-industry-template-administrator)。随后卡片显示“On · 3 agents · 3 knowledge bases”。

**知识库**（您将文档上传到其中）：

* Freight contracts and damage claims（德语：Frachtverträge und Schadensfälle）
* Customs and dangerous goods（德语：Zoll und Gefahrgut）
* Aviation: parts and releases（德语：Luftfahrt: Teile und Freigaben）

**智能体**（您在聊天中选择其一）：

* Freight damage assistant CMR（德语：Frachtschaden-Assistent CMR）
* Evidence watch（德语：Nachweis-Wächter）
* Parts provenance checker（德语：Teile-Herkunftsprüfer）

名称和说明随模板提供。它们以开启该模板的人所用的语言创建；此处括号中给出德语名称。相同的名称会出现在 **Knowledge Base** 下以及聊天中的智能体选择里。

## 演示集中的示例问题

| 问题 | 答案 |
| --- | --- |
| 货物 CMR-2602-1062 记录的车牌和损坏备注是什么？ | 车牌 XX-NR 4471，损坏备注“pallet tipped”，来源为运单。 |
| 报关单 ZA-2609-9833 的毛重是否存在相互矛盾的说明？ | 是：原件中为 17,478 kg，副本中为 8,194 kg。助手列出两个文件，并指出它们相互矛盾。 |
| 放行证书 PN-2607-5726 今天（2026 年十一月 23 日）是否仍然有效？ | 文档写明有效期至 2025 年六月 8 日。助手说明该日期，指出其与状态相冲突，并将决定留给您。 |

您可以用德语、英语或法语提问。在我们的测试中，无论文档使用哪种语言，答案都使用提问的语言。

## 由您负责的事项

* **核对：**每个答案都注明其来源。请在采取行动之前打开来源并阅读相关段落。如果某些内容不在您的文档中，助手会说“文档中没有”。
* **控制：**在管理员启用之前，模板处于关闭状态。关闭后助手会被移除；您的文档保留。
* **隔离：**文档和答案按组织隔离。
* **决策：**助手负责查找和比较。批准、付款和评估仍由您的专业人员负责。它不提供法律意见。

## 演示集中未测试的内容

演示集中没有测试起草损失索赔函，也没有测试订单、送货单和零件放行证书的比对。助手不提供法律意见，不承担责任，也不放行任何零件。

助手处理您的文档（例如冗长的合同、手写件、印章或质量较差的复印件）时效果如何，只有使用您自己文档的试点才能说明。请参阅[它能做什么、不能做什么](../what-it-can-and-cannot-do.md)。
