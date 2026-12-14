# 智能体

[12 个多智能体协作案例](multi-agent-use-cases.md)

[多智能体协作实战](multi-agent.md)

智能体是带有固定指令和固定知识库的专家。您在**聊天**中选择它，同一个智能体也可以在自动化中运行。Company Brain 自带内置智能体，每个行业模板再增加三个，您也可以创建自己的智能体。

## 智能体列表

打开 **Company Brain** → **智能体**。**全部**、**收藏**、**最近**和**本空间**选项卡用于筛选列表。卡片按以下方式分组：

* **内置：**随 Company Brain 提供的智能体：**Standard**、**Thorough**、**Wiki Questioner** 和 **DocBits Data Analyst**。它们的区别见[选择合适的智能体](choose-the-right-agent.md)。
* **我创建的：**您自己的智能体。
* **本空间 · 其他成员：**同事的智能体以及行业模板的智能体。

<figure><img src="../../.gitbook/assets/cb-agents-zh.png" alt="智能体选项卡，带有按钮“创建智能体”和“用助手创建”、筛选项全部、收藏、最近和本空间，以及内置智能体的卡片"><figcaption><p>带有内置智能体的智能体列表。</p></figcaption></figure>

每张卡片显示名称、简短描述、谁可以使用该智能体（例如 **Organisation-wide**），以及表示可用资源（例如知识库）的图标。

## 用一句话描述智能体

1. 选择**用助手创建**。
2. 写下智能体为谁服务、要做什么。该字段最多可输入 2000 个字符。屏幕上的提示给出了一个示例：创建一个产品客服助手，根据产品知识库回答使用问题，回答附上来源，找不到答案时说明原因。
3. 选择**交给助手**。助手会选择资源并创建智能体。如果想自己填写全部内容，请选择**手动配置**。

<figure><img src="../../.gitbook/assets/cb-agent-describe-zh.png" alt="对话框“用自然语言创建智能体”，带有字段“任务描述”以及按钮“手动配置”和“交给助手”"><figcaption><p>对话框“用自然语言创建智能体”。</p></figcaption></figure>

在依赖结果之前请先检查。打开新的智能体，查看助手选择的知识库和指令，并修改不合适的地方。

## 手动创建智能体

选择**创建智能体**。编辑器包含以下部分：

| 部分 | 您设置的内容 |
| --- | --- |
| **Basic Info** | **Running Mode**（**Standard** 或 **Thorough**）、**Agent Type**（预设，会填入指令、工具列表和推荐的知识库）、**Name**、**Description** 和 **Long-term Memory**。 |
| **Prompts** | 智能体的指令。 |
| **Conversation** | 智能体如何进行对话。 |
| **Question suggestions** | 聊天开始时建议的问题。 |
| **Knowledge Base** | 智能体从哪些知识库读取内容。 |
| **Tools** | 智能体可以使用哪些工具。 |

请这样撰写指令：让智能体说明每个数值的来源，并在缺少数值时回答“文档中没有”。行业模板的智能体遵循这些规则，可作为范例。

## 让多个智能体分担一项任务

您可以在一项任务中点名多个智能体及其分工。DocBits 助手会把每一部分交给被点名的智能体，这些智能体使用各自的模型和知识库。例如：“请让智能体 Clause lookup 查找合同 X 的通知期限，让智能体 Contract parties 列出该合同的所有当事方。然后把两者汇总成一个带来源的答案。”

这在聊天和自动化中都可行。在自动化中，您无法通过字段选择智能体，而是在任务文本中点名。请参阅[自动化](automations.md)。

<!-- Belegstand: Delegation an benannte Agenten ist im Code und in den Oberflächentexten belegt (agent.ts: "To delegate work, name the agents and their assignments in the task", "Delegated agents use their own models", "Delegated task"). Ein Lauf mit zusammengeführter Antwort ist im Browser noch nicht abgenommen (Gate G3 der Video-Skripte). Vor dem Veröffentlichen von Beispielantworten prüfen. -->

## 谁可以使用智能体

在 **Organisation-wide** 下，组织中的每个人都能看到该智能体。在子组织中，您看到的是该子组织的智能体。请参阅[管理](administration.md#子组织)。

## 小贴士

* 给智能体起一个清晰的名称，并写一段说明它适用于哪些文档的描述。同事根据描述来选择。
* 一个智能体只做一件事。与其在第一个智能体上增加第二项任务，不如再创建一个智能体。
* 从 **Standard** 开始。当答案需要跨文档比较时，再切换到 **Thorough**。
