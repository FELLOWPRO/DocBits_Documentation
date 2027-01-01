---
description: "仪表板所有行操作的参考：重复项图标和操作菜单的每个条目，包括用途、效果、显示条件和风险。"
---

# 行操作

仪表板的**操作**列为每个文档提供两样东西：一个指向疑似重复文档的图标，以及三点**操作**菜单。本页说明每个条目：它的用途、对文档的具体影响、谁能看到它以及需要注意什么。

您能看到哪些条目，取决于您的权限、文档状态、组织设置和已启用的模块。不适用于某个文档的条目不会显示。如果您期望的条目缺失，请先对照下表中的条件检查，再联系管理员。

<!-- screenshots pending: scenes to capture on the new UI (synthetic data, document values hidden), file names row-actions-<entry>-20261208.png:
1. row-actions-menu: dashboard row with the orange duplicate icon and the fully opened Actions menu (administrator, status Ready for validation, workflows on, assistant on, preview file present)
2. row-actions-duplicates: duplicate panel below the table
3. row-actions-assign-to: Assign to dialog (sub-organization, User or Group, user)
4. row-actions-document-flow: Document flow page opened from the dashboard
5. row-actions-restart-with-pages: Restart with pages dialog, both modes (All pages and from 1 to N)
6. row-actions-restart-workflows: confirmation dialog and result message
7. row-actions-delete: delete confirmation
8. row-actions-document-logs: Document Logs popup
9. row-actions-workflow-logs: Workflow Logs side panel (existing image workflow-logs-panel-20261207.png)
10. row-actions-rule-execution-logs: Rule Execution Logs dialog (existing image rule-execution-logs-dashboard-dialog-20261207.png)
11. row-actions-analyze: Analyze panel next to the table
12. row-actions-download: Download entries incl. ZUGFeRD, Peppol, annotated and Download preview files for an e-invoice
Repeat for the localized branches after the English page is merged. -->

## 所有条目一览

| 条目 | 作用 | 显示条件 |
| --- | --- | --- |
| 重复项图标（橙色） | 打开重复项面板，比较相关文档。不会更改任何内容。 | 文档存在疑似重复项。 |
| **证实** | 在验证界面中打开文档。 | 您有权编辑文档，且文档未处于运行中、工作流中、重启中、已完成、错误状态或等待质量确认。 |
| **分配给** | 将文档分配给用户或群组。 | 您有权更新文档，文档未完成、不在工作流中、未运行或重启，且**分配给**设置允许您操作。 |
| **文档流** | 以编号卡片显示处理步骤。 | 始终显示。 |
| **下载** | 保存原始文件。 | 您有权查看文档，且文档未在运行或重启。 |
| **下载预览文件** | 保存电子文档的可读预览 PDF。 | 文档带有预览文件。 |
| **重启** | 从原始文件重新处理文档。会丢弃已提取的数据。 | 管理员，或根据状态由**重启**设置允许的用户。 |
| **重新开始页面** | 与**重启**类似，但仅处理前几页。 | 与**重启**相同，但文档等待质量确认时不可用。 |
| **重启工作流程** | 重新运行当前状态对应的工作流程。保留所有数据。 | 管理员、已启用工作流程，且仅限特定状态。 |
| **文档日志** | 显示文档的已记录历史。 | 始终显示。 |
| **工作流日志** | 显示文档的工作流程运行记录。 | 管理员、已启用工作流程。 |
| **规则执行日志** | 显示规则对文档做了什么。 | 管理员，且文档类型使用了规则功能。 |
| **分析** | 打开助手对文档的分析。 | 已开启**验证助手**。 |
| **删除** | 确认后删除文档。 | 您有权删除，且文档未完成、未导出、不在工作流中、未运行或重启。 |

其他条目仅在特殊情况下出现，请参阅[条件条目](#tiao-jian-tiao-mu)。

## 显示重复项（橙色图标）

**用途：** 了解某个文档之前是否已被导入或录入。

橙色重复项图标显示在存在疑似重复项的文档的操作菜单旁边，其提示文字为**显示重复项**。选择它可在表格下方打开重复项面板，并比较相关文档。该图标仅显示信息，不会更改任何文档。

DocBits 如何识别重复项按文档类型设置，请参阅[重复检测](../../../administration-and-setup/settings/global-settings/document-types/more-settings/duplicate-document-handling.md)。该图标与菜单后面的红色感叹号是不同的控件，红色感叹号表示文档需要重启。

## 证实

**用途：** 检查并更正文档。

**证实**会在验证界面中打开文档，与选择其行完全一样。当您有权编辑文档且其状态允许时才会看到它。对于正在运行、处于工作流中、正在重启、已完成、处于错误状态或等待质量确认的文档，不提供该条目。

## 分配给

**用途：** 将文档交给应处理它的人员或团队。

**分配给**会打开一个对话框。可先选择子组织（可选），选择文档分配给**用户**还是**群组**，然后选择具体的用户或群组并确认。之后列表会刷新。

当您有权更新文档、文档未完成、不在工作流中、未运行或重启，并且组织的**分配给**设置允许您操作时，才会看到该条目：**仅限管理员**（仅管理员，默认值）或**所有用户**。请参阅[仪表板设置](../../../administration-and-setup/settings/global-settings/dashboard/README.md)。

## 文档流

**用途：** 了解文档经过了哪些处理步骤，以及卡在了哪里。

**文档流**对每个文档都可用，并在单独页面中以编号卡片显示处理历史，每个步骤包含模块、状态、耗时和日志。如何阅读这些卡片，请参阅[文档流程](document-flow.md)。

## 下载

**用途：** 取回原始文件。

**下载**会保存文档的原始文件。当您有权查看文档且文档未在运行或重启时显示。**Download ZUGFeRD**、**Download Peppol** 或 **Download annotated** 等其他条目仅在文档具有相应格式时出现；请参阅[条件条目](#tiao-jian-tiao-mu)。

## 下载预览文件

**用途：** 以人类可读的形式查看电子文档（例如电子发票）。

**下载预览文件**会保存 DocBits 为电子文档创建的可读预览 PDF。仅带有此类预览文件的文档才会显示该条目；扫描件或普通 PDF 文档通常没有。

## 重启

**用途：** 从头重新处理文档，例如在您更改了影响提取的设置之后，或处理以错误结束时。

**重启**会从原始文件重新处理文档。DocBits 会丢弃文档的已提取数据、采购订单匹配状态、警告、群组分配和导出日志，并重新运行整个处理流程。您所做的更正不会保留。

**谁能看到：** 管理员，或在组织的**重启**设置允许时（**仅限管理员**、**仅限管理员和受分配者**、**所有用户**）且有权更新文档的其他用户。对非管理员用户而言，状态必须为**准备验证**、错误状态或**导出错误**，或者文档被标记为需要重启。已完成的文档无法重启。

**限制：** 正在处理的文档无法重启，除非它被标记为需要重启。如果您的组织锁定了已完成的文档，则被锁定的文档会被拒绝。等待质量确认的文档只会被确认，不会重新提取。

{% hint style="warning" %}
重启会丢弃已提取的数据和您的更正。请先查看处理消息（参阅[文档流程](document-flow.md)）；如果只需要重新运行工作流程，请改用[重启工作流程](#chong-qi-gong-zuo-liu-cheng)。
{% endhint %}

## 重新开始页面

**用途：** 只处理超长文档的前几页，或处理被截断文档的全部页面。

**重新开始页面**的作用与**重启**相同，但会先询问要处理多少页。在对话框中选择**全部页面**，或选择“从 1 到”某个数字的范围（起始页始终为第 1 页；默认值为 5），然后选择**重启**。文档会从原始文件重新处理，仅处理到该数字为止的页面。该限制随文档一并保存，因此之后的普通重启会保持该限制，直到您选择**全部页面**。无效的值会被拒绝。

适用与**重启**相同的显示规则，并且文档等待质量确认时该条目不可用。同样适用关于丢弃数据的警告。

## 重启工作流程

**用途：** 重新运行文档的工作流程，而无需重新提取。

**重启工作流程**会保持已捕获的数据不变。属于文档当前状态的工作流程会重新运行。确认对话框会显示受影响的文档数量；之后会有消息报告有多少工作流程已启动、被跳过或失败。如果没有任何工作流程能够运行（例如处于冷却期或达到执行上限），该文档会计为失败。

该条目仅对管理员显示，并且需要已启用工作流程，同时仅适用于等待审核或审批、已被拒绝或处于错误状态的文档。已导出的文档被有意排除，以避免重复导出。结果显示在[工作流日志](../../../administration-and-setup/workflow/workflow-logs.md)中。

## 文档日志

**用途：** 查看文档发生了什么，以及谁更改了它的状态。

**文档日志**会打开一个弹窗，显示已记录的条目（**修改人/时间**、**描述**、**先前状态**、**当前状态**）。弹窗的详细说明请参阅仪表板指南中的[文档日志](README.md#wen-dang-ri-zhi)。该条目始终显示。

## 工作流日志

**用途：** 检查文档运行了哪些工作流程以及结果如何。

**工作流日志**会在表格旁打开侧边面板，显示该文档的工作流程运行记录；也可以作为整页打开。管理员在已启用工作流程时可看到它。请参阅[工作流日志](../../../administration-and-setup/workflow/workflow-logs.md)。

## 规则执行日志

**用途：** 查明验证、转换或布局选择规则为何触发、更改了某个值或保持沉默。

**规则执行日志**会在全屏对话框中打开该文档的规则日志；文档及其文档类型已预先填好。该视图为只读。当文档类型使用管理布局、转换规则或自定义验证规则时，管理员可看到它。请参阅[规则执行日志](../../../administration-and-setup/settings/global-settings/document-types/rule-execution-logs.md)。

## 分析

**用途：** 获取文档处理方式的说明，包括耗时。

**分析**会在表格旁的面板中打开助手对文档的分析；在较窄的窗口中，面板会覆盖在表格上。对同一文档再次选择**分析**会重新开始分析。当管理员在 **设置 → 组织与访问 → 公司信息 → 助手** 下开启了**验证助手**时，该条目可用；请参阅[公司信息](../../../administration-and-setup/settings/global-settings/company-information/README.md)。同样的分析也可从状态弹窗中打开。如果文档没有记录处理耗时，面板会予以说明。

## 删除

**用途：** 删除您不需要的文档，例如测试上传或重复项。

在您确认警告**文档将被删除**后，**删除**会将文档从仪表板中移除。您需要有删除该文档的权限。已导出或已完成的文档，以及正在处理的文档（运行中、工作流中、重启中），无法删除。

删除会将文档标记为已删除（软删除）；已删除文档的保留时长请参阅[文档过期时间](../../../administration-and-setup/settings/document-processing/documents-expiry.md)。一次删除多个文档且其中部分无法删除时，会有消息说明原因。

## 条件条目

这些条目仅在特殊情况下出现。

| 条目 | 显示条件 | 效果 |
| --- | --- | --- |
| **Download ZUGFeRD**、**Download Peppol**、**Download annotated** | 满足**下载**的条件，且文档具有相应格式。 | 保存该格式的文件。 |
| **Go to export** | 文档有带地址的导出结果。 | 在新的浏览器标签页中打开导出地址。 |
| **Restart export** | 您有权更新文档，且其状态为**导出错误**或被标记为需要重启。 | 重新开始导出。 |
| **Retry failed export** | 状态为**导出错误**。 | 仅对失败的目标重复导出。 |
| **Return to validation** | 您是管理员，且组织选项**返回验证（导出文档）**已开启。 | 将已导出的文档退回验证。 |
| **Unarchive** | 文档已归档，且您有权更新它。 | 从归档中恢复文档。 |
| **Export history** | 状态为**导出错误**、**已完成**或**已导出**。 | 显示文档的导出尝试记录。 |

在多次重复导出之前，请先阅读导出错误；原因通常出在映射或接收系统上。

## 相关页面

* [仪表板](README.md)
* [文档状态](document-status.md)
* [文档流程](document-flow.md)
