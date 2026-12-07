# 工作流构建器

### 概述

**Workflow Builder** 设置会为您的组织启用 **DocFlow**。DocFlow 是工作流引擎，用于自动处理文档的流转、审批步骤、条件和后续操作。启用此设置后，DocFlow 工作流设计器将变为可用，文档也会开始按照您创建的工作流流转。

此功能**基于订阅**，默认**处于禁用状态**。

### 它有什么作用？

开启此开关并非只是切换一个开关，而是会启动 **DocFlow 订阅**。系统会显示一个对话框，供您选择 DocFlow 计划（DocFlow Standard，以及可选的 DocFlow Advanced）。确认订阅后，此设置才会启用。

* **已启用** — DocFlow 已为组织激活。文档会通过您的工作流流转，并且可以使用 Workflow Builder 设计器创建和编辑工作流。
* **已禁用** — DocFlow 已关闭，相关订阅也会取消。文档不再通过工作流处理。

{% hint style="info" %}
**Workflow Builder 是用于为整个组织开启或关闭 DocFlow 的主开关。** 由于它管理订阅，启用时会打开计划选择对话框，禁用时会取消当前 DocFlow 订阅。
{% endhint %}

### Standard 与 Advanced

DocFlow 提供两种工作流类型，分别单独授权（计划对话框会列出可用的订阅）：

| 计划 | 工作流类型 | 适用场景 |
| --- | --- | --- |
| **DocFlow Standard** | Standard Workflow：由 **When**（触发器）、**And**（条件）和 **Then**（操作）组成的线性规则。 | 简单的自动化，例如路由或通知。 |
| **DocFlow Advanced** | Advanced Workflow：显式连接，使成功、条件为假和错误可以走不同的路径。 | 具有备选路径的流程。 |

设计器请参阅[工作流](../../../workflow/README.md)。关于计划的价格和合同条款，请查看计划对话框和您的订阅条款。

### 如何使用

1. 前往 **Settings**。
2. 选择 **Document Processing**。
3. 选择 **Module**，然后打开 **Document Integration**。
4. 打开 **Document Type** 部分。
5. 找到 **Workflow Builder**，然后开启开关。
6. 在对话框中选择 DocFlow 计划（Standard，可选 Advanced），并确认。创建订阅后，DocFlow 即会启用。
7. 然后，在 DocFlow 中设计文档工作流 — 有关如何构建工作流，请参阅[工作流](../../../workflow/README.md)部分。

### 关闭之前

关闭开关会取消 DocFlow 订阅，并停止整个组织的工作流。当前正在等待某个工作流步骤（例如审批）的文档将不再由该工作流处理，因此请先清理或重新分配它们。关闭之前，请检查哪些工作流处于活动状态，并与依赖它们的人员商定此项更改。

### 何时使用此功能

* **自动化文档流程**：当文档需要按照既定步骤流转时，例如审核、审批或路由。
* **团队工作流**：当处理文档需要多个员工或角色参与时。
* **保持关闭**：如果您的组织不使用 DocFlow / 文档工作流（关闭此功能也会取消 DocFlow 订阅）。
