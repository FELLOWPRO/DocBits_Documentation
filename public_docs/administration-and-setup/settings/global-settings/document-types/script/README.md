# 脚本

<figure><img src="../../../../../.gitbook/assets/s150-bildschirmfoto-2024-05-08-um-09-43-25-zh.png" alt="文档类型的脚本列表，显示脚本卡片、搜索和筛选控件以及 New 按钮"><figcaption><p>文档类型的脚本列表。</p></figcaption></figure>

{% embed url="https://youtu.be/n8NpWWIjmlA" %}
DocBits 文档脚本说明：在文档工作流中自动执行自定义逻辑
{% endembed %}

## 脚本的用途

脚本可将您组织特有的规则自动化，这样人们就不必在验证界面中手动应用这些规则。DocBits 中的典型用途：

* **清理并标准化值**，例如将货币符号转换为 ISO 代码，或补齐参考编号（请参阅[格式化与合并字段](scripting-in-docbits/sample-scripts/more-examples.md)）。
* **应用业务规则**，例如仅对采购发票要求填写采购订单号，或为高额金额创建审批任务（请参阅[高额发票任务](scripting-in-docbits/sample-scripts/task-high-amount.md)和[动态必填字段](scripting-in-docbits/sample-scripts/dynamic-required-fields.md)）。
* **将数据与其他数据进行核对**，例如将供应商与主数据核对，或将行项目合计与净额核对（请参阅[供应商查询验证](scripting-in-docbits/sample-scripts/lookup-supplier-validation.md)和[表格金额总和验证](scripting-in-docbits/sample-scripts/table-sum-validation.md)）。
* **自动执行重复步骤**，例如启动采购订单匹配或计算到期日（请参阅[自动采购订单匹配](scripting-in-docbits/sample-scripts/auto-po-matching.md)和[到期日计算](scripting-in-docbits/sample-scripts/due-date-calculation.md)）。

脚本在 **设置 → 文档类型**（**文档处理**组）下管理：在文档类型上选择 **Scripts**。请从[启用和管理脚本](script-activation-and-management.md)开始。

## 概述

脚本可为文档处理添加您自己的业务逻辑：填写或更正字段、计算日期和合计、将字段设为必填或隐藏、将值标记为无效，或创建任务。脚本使用 Python 编写，并在您选择的处理环节，针对所选文档类型的每份文档自动运行。

当某条规则无法用标准字段设置或验证规则来表达时，请使用脚本，例如“将货币符号映射为 ISO 代码”或“将到期日设为发票日期之后 30 天”。

在 **设置 → 文档处理 → 文档类型** 下打开脚本，并在文档类型的卡片上选择 **Scripts**。

## 前提条件

* 您的组织必须启用 **Document Script** 模块。否则文档类型卡片上不会显示 **Scripts** 链接。
* 打开编辑器需要管理员权限。如果您没有访问权限，编辑器会显示 **No access** 卡片，而不是脚本。
* 编辑器只接受 **Python**；没有语言选择。

## 主要功能和选项

1. **脚本管理**：
   * **Name**：脚本的唯一名称。
   * **Document Type** 和 **Sub Document Type**：脚本适用的文档。
   * **Trigger On**：脚本何时运行。可用选项：**After Extraction**、**Before Transformation**、**After Transformation**、**Before Validation**、**After Validation**、**Before Formatting**、**After Formatting**、**On Field Change**、**On Table Change**、**Before PO Matching**、**On Save**、**Approval** 和 **All**。
   * **Execution order**：决定触发方式**相同**的脚本的运行顺序（数字小的先运行）。触发方式不同的脚本按处理步骤的顺序运行（例如 **After Extraction** 先于 **Before Validation**），与其数字无关；触发方式为 **All** 的脚本最后运行。
   * **Active/Inactive**：无需删除即可启用或停用脚本。停用的脚本不会运行。
2. **脚本编辑器**：编写和编辑 Python 代码，带有 AI 助手和版本历史。请参阅[创建和编辑脚本](creating-and-editing-scripts.md)和[脚本编辑器中的 AI 助手](script-ai-assistant.md)。
3. **函数和示例**：[DocBits 中的脚本编写](scripting-in-docbits/README.md)列出了函数、[上下文变量](scripting-in-docbits/context-variables.md)以及现成的[示例脚本](scripting-in-docbits/sample-scripts/README.md)。

<figure><img src="../../../../../.gitbook/assets/s150-bildschirmfoto-2024-05-08-um-09-43-37-zh.png" alt="脚本编辑器中的 Python 技术示例。 “姓名”在此表示脚本名称；代码及其示例注释保持原样。"><figcaption><p>脚本编辑器中的 Python 技术示例。 “姓名”在此表示脚本名称；代码及其示例注释保持原样。</p></figcaption></figure>

## 脚本如何运行

* 脚本在受限的 Python 环境中运行。您可以使用 DocBits 函数和标准 Python 操作，但不能使用 `import`、`open`、`eval` 或类似函数；脚本在保存时以及运行时都会被检查。
* 如果脚本失败，文档**不会**因此停止：DocBits 会记录该脚本的失败情况（成功或失败、运行时间和错误消息），并继续使用下一个脚本处理。文档验证界面上的脚本日志会显示这些信息。
* 只有**启用**的脚本才会运行。执行顺序仅对触发方式相同的脚本排序（见上文）。

## 使用脚本之前

自动运行的脚本可能会更改每份文档上的值。编辑器没有 **Test** 按钮。请先通过处理具有代表性的文档来测试脚本，最好在测试组织中进行，只有在结果正确时才将其启用。请参阅[测试脚本](testing-scripts.md)和[启用和管理脚本](script-activation-and-management.md)。
