---
description: 'P1: 追踪决策表直到分配'
---

# P1: 追踪决策表直到分配

决策表在工作流中决定**谁处理一张文档**。它把文档的字段与您的规则比较，并返回用户、组或两者。工作流卡片随后使用这些返回值来分配文档或创建任务。

它分**两步**工作：

1. **AND 卡片**运行决策表并存储其返回值。
2. **THEN 卡片**读取已存储的返回值并分配文档或创建任务。

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/decision-tables/v1/zh.mp4" %}

**视频：** 分配卡片中的决策表 · 1:40 · [字幕（WebVTT）](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/decision-tables/v1/zh.vtt)

<details>

<summary>按时间查看讲解要点</summary>

**两步完成决策表** · [0:00](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/decision-tables/v1/zh.mp4#t=0.25)

决策表决定谁处理一张文档。在工作流中它们分两步工作。And 卡片运行决策表并保留它返回的内容。然后 Then 卡片使用这些返回值来分配文档或创建任务。

**成功、条件不满足或错误** · [0:13](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/decision-tables/v1/zh.mp4#t=13.816)

当决策表为该文档返回至少一个匹配时，And 卡片成功。没有匹配时它以条件不满足结束，并沿橙色的条件不满足路径继续。未选择决策表或决策表无法运行时，它以错误结束。

**运行决策表并存储返回值** · [0:27](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/decision-tables/v1/zh.mp4#t=27.15)

添加 And 卡片 Decision table has returns 并选择决策表。然后将其设置为存储返回的数据。不这样做，后面的卡片就没有可用的内容。

**第一位用户获得文档，所有人获得任务** · [0:42](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/decision-tables/v1/zh.mp4#t=42.183)

在成功路径上，Then 卡片 Assign the document based on the first user return 把文档交给决策表返回的第一位用户。每位返回的用户（包括第一位）都会获得一个任务或通知。请为任务指定标题、描述和优先级，并选择是否同时发送电子邮件。返回值中的组会被忽略。

**无字段：一切来自决策表** · [1:06](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/decision-tables/v1/zh.mp4#t=66.416)

相反，卡片 Assign the document sequentially to User or Group based on decision table 完全没有字段。它从决策表中获取用户和组，各自带有决策表返回的优先级或默认值。在运行结束时，优先级数字最小的条目获得文档，除非另一张卡片已经直接分配了它。

**哪种卡片用于哪种任务** · [1:25](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/decision-tables/v1/zh.mp4#t=85.35)

简而言之：要把文档交给一个人并通知其他所有人，使用第一位用户卡片。要让决策表决定一切（包括优先级），使用不带字段的按序卡片。如果只想创建任务，使用用于决策表返回值的任务卡片。

</details>

---

## 本页使用的示例

发票按成本中心和金额路由：

| 规则 | 成本中心 | 总金额           | 返回值             |
| ---- | -------- | ---------------- | ------------------ |
| 1    | 4711     | 最高 1,000.00     | Reviewer A（用户） |
| 2    | 4711     | 高于 1,000.00     | Reviewer B（用户） |

请确保这些规则**不重叠**，这样每张文档恰好匹配一条规则。使用您组织中存在的用户。

---

## 第 1 步：运行决策表（AND 卡片）

添加 AND 卡片 **"Decision table … has returns for the document or supplier organisation. Store returned data for use in subsequent cards."**

| 设置         | 选择什么                                           |
| ------------ | -------------------------------------------------- |
| Decision table | 您要运行的决策表，例如 *Approval by cost center* |
| Returned data  | **Store**                                          |

> ⚠️ **重要：** 如果您选择 *Do not store*，其后的 THEN 卡片就没有可用的内容，不会分配给任何人。

<figure><img src="../../../.gitbook/assets/decision-table-routing-01-store-returns-en.png" alt="Workflow builder: a When condition on document type Invoice leads to the Logic card Decision table, returned data set to Store." width="800"><figcaption><p>AND 卡片运行决策表并存储其返回值</p></figcaption></figure>

### 三条结果路径

| 路径                          | 何时发生                                      | 连接什么                           |
| ----------------------------- | --------------------------------------------- | ---------------------------------- |
| **Success**                   | 决策表为该文档返回至少一个匹配                | 您的分配或任务卡片（第 2 步）      |
| **Failed condition**（橙色）  | 没有规则匹配该文档                            | 一个回退处理，例如分配给默认组     |
| **Error**（红色）             | 未选择决策表，或决策表无法运行                | 一个回退处理以及给管理员的通知     |

> ℹ️ 请始终连接 **Failed condition** 和 **Error** 路径。否则文档会保持未分配，也不会有人收到通知。

---

## 第 2 步：选择如何处理返回值（THEN 卡片）

将下列卡片之一连接到 **Success** 路径：

| 您的目标                                                   | 卡片                                                                                                | 它的作用                                                                                                                                                                                                                                              |
| ----------------------------------------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **一个人负责该文档，其他所有人得到通知** | *Assign the document based on the first user return of the decision table and create a task for all* | 把文档分配给返回的**第一位**用户。返回的**每位**用户都会获得一个任务或通知，包括第一位。返回值中的组会被忽略。                                                                                        |
| **决策表决定一切，包括优先级**        | *Assign the document sequentially to User / Group based on decision table*                          | 没有字段。从决策表中获取用户和组，各自带有决策表返回的优先级或默认值。在运行结束时，**优先级数字最小**的条目获得文档，除非另一张卡片已经直接分配了它。 |
| **只创建任务，不分配**                        | *Assign task with title … to user/group return of decision table*                                   | 为返回的每位用户或组创建一个任务或通知。文档本身不被分配。                                                                                                                                                        |
| **分配给一个用户或组**                             | *Assign document to user/group based on decision table*                                             | 把文档分配给返回的用户或组。如果多条规则匹配，**最后**一个匹配胜出。                                                                                                                                                        |

<figure><img src="../../../.gitbook/assets/decision-table-routing-02-first-user-card-en.png" alt="Workflow builder with the Decision table card connected on its Success path to the Assignee card Assign the document based on the first user return of the decision table and create a task for all." width="800"><figcaption><p>成功路径上的第一位用户卡片</p></figcaption></figure>

### 任务设置

| 设置                | 含义                                             |
| ------------------- | ------------------------------------------------ |
| Task / Notification | 任务需要处理；通知只是告知                       |
| Title / Description | 在用户的任务列表中显示给该用户                   |
| Priority            | Low / Medium / High                              |
| Notify via email    | 同时通过电子邮件通知该用户                       |

<figure><img src="../../../.gitbook/assets/decision-table-routing-04-task-settings-en.png" alt="Workflow builder: the first-user card filled in with title Check invoice, description Check the invoice and approve it, priority High and email notification on, plus a second Assignee card Assign the document sequentially to User / Group based on decision table without fields." width="800"><figcaption><p>已填写的第一位用户卡片，以及不带字段的按序卡片</p></figcaption></figure>

### 其他决策表卡片

| 卡片                                                                                                  | 用途                                                                          |
| ----------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------- |
| *Assign the document sequentially to user/group based on decision table, with priority of …*          | 与上面的按序卡片相同，但优先级由您在卡片上自行设置                             |
| *Assign the document to and create a task … return of decision table. Set an assignment priority of …* | 在一个卡片中完成按序分配加任务                                |
| *Assign the first returned user of the decision table to the supplier*                                 | 供应商工作流：设置供应商的负责用户                      |

---

## 多条规则匹配时

谁能获得文档取决于卡片：

| 卡片                           | 谁获得文档                        |
| ------------------------------ | -------------------------------------------- |
| 第一位用户返回值 + 任务      | **第一位**返回的用户                  |
| 基于决策表分配 | **最后**返回的用户或组          |
| 按序（用户和/或组） | **优先级数字最小**的条目 |

> ⚠️ 多个匹配**并不**意味着所有这些用户都必须审批。不要依赖表格中的行顺序。如果顺序很重要，请在决策表中设置优先级并使用按序卡片。

<figure><img src="../../../.gitbook/assets/decision-table-routing-06-which-card-en.png" alt="Three then cards compared: assign to the first user and create tasks, assign sequentially without fields, and create tasks from the returns, each with a one-line description." width="800"><figcaption><p>哪种 then 卡片用于哪种任务</p></figcaption></figure>

---

## 测试您的设置

只用测试用户和测试文档进行测试。AND 卡片即使在测试模式下也会真正运行决策表。

| #   | 测试                                   | 预期结果                                     |
| --- | -------------------------------------- | --------------------------------------------------- |
| 1   | 成本中心 4711，金额 1,000.00       | Reviewer A                                          |
| 2   | 成本中心 4711，金额 1,000.01       | Reviewer B                                          |
| 3   | 成本中心 9999（没有规则匹配）      | 橙色路径 → 回退处理                              |
| 4   | 两条规则都匹配（金额重叠）  | 取决于卡片（见“多条规则匹配时”） |
| 5   | 返回数据设置为 *Do not store*     | 不会分配任何内容                                 |
| 6   | 返回的用户已被删除           | Error → 回退处理                                    |

请在文档本身（接收人和任务）以及工作流日志中检查结果。

[继续学习](./) · [培训套件](workflow-training-kit.md)
