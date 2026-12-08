# 规则严重级别

每条验证规则都有一个严重级别。您可以为所在组织更改每条规则的严重级别，例如容忍优质供应商的轻微格式问题。本页面属于[电子发票验证](./)。只有组织管理员可以更改严重级别。

<figure><img src="../../../../../.gitbook/assets/einvoice-rule-table-zh.png" alt="完整的规则表，可按规则设置严重级别"><figcaption><p>完整的规则表，可按规则设置严重级别</p></figcaption></figure>

## 规则表

**规则和政策**选项卡底部的规则表列出了每条验证规则（超过 1,600 条）。可使用筛选器缩小范围：

| 筛选器 | 用途 |
| --- | --- |
| **Check level** | 规则所属的检查组，例如 _PDF format L0_。 |
| **Profile** | 规则适用的电子发票规范配置。 |
| **Version** | 规则适用的标准版本。 |
| **Search code or field** | 按规则代码或其检查的发票字段查找规则。 |

每行显示 **Check Level**、**Code**、**Profile**、**Version**、**Field** 和 **Severity**。打开行首的 **Details** 箭头，可阅读该规则检查的内容。

## 更改严重级别

在规则的 **Severity** 下拉列表中选择新值。选项有 **Fatal error**、**Error**、**Warning** 和 **Information**。下拉列表下方，表格会显示该规则的 **Default** 严重级别，因此您始终知道可以恢复到什么。

* **用途：**根据您的流程和供应商调整单条规则的严格程度。
* **效果：**更改仅适用于您的组织，并且仅对新的检查生效。例如，将规则从 **Error** 调低为 **Warning**，意味着该规则的问题不再使文档停止；它只会出现在验证报告中。已保存的报告不会改变。
* **最低级别：**某些规则不能低于 **Fatal error** 或 **Error**。此时表格会显示提示“Minimum level Fatal error/Error: a lower level would let an unchecked document count as valid.”。这些规则会使检查本身停止，因此较低的级别会让未经检查的文档通过。
* **默认：**标准所定义的严重级别。每条被更改的规则都会记录在[变更日志](validation-change-log.md)中。

## 重置

表格上方的红色链接 **Reset all rule adjustments (n)** 会将所有已更改的规则恢复为默认值。`n` 是您更改过的规则数量。如果设置变得混乱，请使用它。被移除的调整会在[变更日志](validation-change-log.md)中以操作 **Override removed** 显示。

{% hint style="warning" %}
只有在确定该问题对您的流程无害时，才调低规则的严重级别。这些规则源自官方标准。如果降低某条规则的严重级别，违反标准的发票也会被接受，当发票必须具有法律效力（例如用于税务目的）时，这一点可能很重要。
{% endhint %}

## 严重级别的含义

**Fatal error**、**Error**、**Warning** 和 **Information** 的含义，请参阅[验证设置和接受的版本](validation-setup.md#severities)以及页面上的 **What do these severities mean?** 卡片。更改后的严重级别也会显示在[验证报告](validation-report.md)的 **Your organisation** 列中。

注意：再次运行设置向导会[替换所有手动更改的严重级别](validation-setup.md#validation-setup)。
