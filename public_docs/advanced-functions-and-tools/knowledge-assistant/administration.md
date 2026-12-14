# 管理

在设置、组织、功能中可查看每项功能的状态。**开启：** 组织允许该功能。**关闭：** 该功能可提供，但已关闭；请检查前提条件，之后管理员可以将其开启。**尚不可用：** 该功能目前在您的环境中不提供，无法开启。 [多智能体协作实战](multi-agent.md)

本页面向管理员。它列出您为 Company Brain 所做的全部设置及其位置。没有管理员权限的成员使用聊天，以及您提供的知识库和智能体。

## 启用 Company Brain

1. 打开 **Settings** → **Module** → **Document Integration**。
2. 找到卡片 **Company Brain** 并将其开启。

之后左侧菜单中会出现 **Company Brain** 条目。卡片还会告诉您功能在哪里设置：“The functions of Company Brain (web search, skills, memory, knowledge graph and more) are set in the Company Brain settings, under Functions.” 有一个按钮可以打开这些设置。

## Organisation 选项卡

针对整个组织的其他所有设置，都在 **Company Brain** → **设置** → **Organisation** 中。只有管理员能看到这个选项卡。旁边的 **My settings** 是您的个人设置。请参阅[审批与权限等级](approvals.md)。

该选项卡有三个部分：**Model Settings**、**行业模板**和 **Functions**。

### Model Settings

列表按类型显示您组织的模型：**Chat**、**Embedding**、**ReRank** 和 **Vision**。DocBits 的标准模型是 **DocBits Fast**、**DocBits Vision**、**DocBits Embedding** 和 **DocBits Reranker**。您可以通过 **Add Model** 添加自己的模型。自有模型对整个组织生效，包括所有子组织。每个成员都可以使用它，没有人能读取密钥。问题和文档内容会发送给该模型的提供方。

### 行业模板

九张卡片，每个行业一张。**打开**会为您的整个组织创建三个知识库和三个智能体。关闭（**Switch off**）会再次移除这些智能体。知识库和文档保留。请参阅[行业模板](industry-templates/README.md)。

<figure><img src="../../.gitbook/assets/cb-templates-zh.png" alt="“行业模板”部分，带有建造、化学品、电气、贸易、食物、生命科学、机械工业、Legal and contracts 和运输的卡片，每张均有“3 代理 · 3 知识库”的说明和“打开”按钮"><figcaption><p>九个行业模板。已关闭模板的卡片提供“打开”。</p></figcaption></figure>

### Functions

有些功能会把数据发送到 DocBits 之外，或在您的组织之外运行。每一项在您开启之前都是关闭的，该设置适用于整个组织，包括所有子组织。这些功能只在这里设置，不在模块设置中设置。

<figure><img src="../../.gitbook/assets/cb-functions-zh.png" alt="Functions 部分，带有 Web search、Web search without confirmation、Import from web addresses、Data sources 等功能的开关"><figcaption><p>Company Brain 的功能。每个开关都适用于整个组织。</p></figcaption></figure>

| 功能 | 作用 |
| --- | --- |
| **网页搜索** (Web search) | 助手可以搜索互联网。搜索查询会离开 DocBits。请参阅[启用并控制网络搜索](web-search-admin.md)。 |
| **无需确认的网页搜索** (Web search without confirmation) | 来自问题本身的搜索文本会在不询问的情况下发送。需要先开启网络搜索。 |
| **从网址导入** (Import from web addresses) | 可以把网址对应的页面添加到知识库。DocBits 会从互联网获取这些网址。 |
| **数据源** (Data sources) | 连接外部服务作为文档来源。会与这些服务交换数据。 |
| **代码沙箱** (Code sandbox) | 助手在隔离的环境中运行程序代码，并可借此创建文件。 |
| **技能** (Skills) | 为助手安装并运行额外的能力。它们来自外部来源。需要代码沙盒。 |
| **本地浏览器** (Local browser) | 助手可以控制已连接计算机上的浏览器，并在其中打开网页。 |
| **记忆** (Memory) | 助手跨对话记住关于人员的细节并将其存储。 |
| **语音输入** (Voice input) | 语音输入会被发送到语音服务并转换为文字。 |
| **自定义模型** (Own models) | 使用您自己的 AI 模型和自己的密钥。 |
| **渠道** (Channels) | 让助手可以从外部访问，例如通过聊天服务。 |
| **MCP 服务** (MCP services) | 助手可以调用的外部工具服务。问题和数据会发送给这些服务。 |
| **图片和文档** (Images and documents with pictures) | 问题中的图片和文档会发送到平台的 AI 服务进行描述。照片中可能出现人物。 |
| **知识图谱** (Knowledge graph) | 使用 AI 模型从文档中提取实体和关系，并与知识库一起存储。合同当事方和图谱相关问题需要它。请参阅[知识图谱](knowledge-graph.md)。 |
| **DocBits 文档自动导入** (Automatic import of DocBits documents) | 所选类型的文档在达到所选状态时会被复制到知识库中。在 DocBits 中删除文档会同时删除副本。 |
| **Invoice processing times** | 助手可以查询一张发票的天数花在了哪里。请参阅[设置发票处理时间](invoice-processing-times-setup.md)。 |
| **Unit of measure reconciliation** | 助手逐行比对发票、采购订单、收货单和提单。只读。请参阅[设置计量单位核对](uom-reconcile-setup.md)。 |
| **Supply chain investigations** | 五个调查工具，涉及采购订单变更、收货、到期日、核对和供应商质量。仅用于调查，不做过账。 |

有些开关在您的环境中显示**尚不可用**。这表示该环境不提供此功能。您添加的模型只有在**自定义模型** (Own models)（Own models）为**开启**时才能使用。我们不承诺您的环境提供网页搜索、渠道、代码沙箱、数据源，也不承诺提供具体的渠道或连接；您的组织能使用什么，以“功能”页面显示为准。在我们的开发环境中，最近一次检查时**自定义模型**为**开启**，**网页搜索** (Web search)、**渠道** (Channels)、**代码沙箱** (Code sandbox)和**数据源** (Data sources)显示**尚不可用**。

<!-- Beleg: Oberfläche dev (Company Brain, Settings, Organisation, Functions), Stand 14.12.2026 (Ticket CORE-7990). Eigene Modelle An; Websuche, Kanäle, Code-Umgebung und Datenquellen Noch nicht verfügbar. Nicht als Zusage für andere Umgebungen formuliert. -->

## 子组织

知识库属于某个子组织。这使得同一组织内各单位之间的文档和答案相互隔离。

* 在父组织中您可以阅读和分配，但无法创建或上传任何内容。请在子组织中创建知识库并上传文档。
* 没有子组织的知识库标记为 **Organisation-wide**，在子组织视图中为只读。横幅“organisation-wide knowledge bases without a sub-organisation, read-only in this view”带有按钮 **Assign**。卡片上提供 **Assign to sub-organisation**。
* 智能体和自动化遵循相同的分配。成员看到的是自己所在子组织的知识库、智能体和自动化。
* 功能和模板适用于整个组织，包括每个子组织。

## 角色

* **Administrator：**开启和关闭模块、行业模板和功能，并设定权限等级的上限。
* **Contributor（成员的默认角色）：**上传、编辑和删除自己的知识库，并创建新的知识库。
* **Viewer：**阅读和提问。上传、编辑、删除、创建和下载均被禁止。

## 起步清单

1. 在 **Settings** → **Module** → **Document Integration** 下开启 **Company Brain**。
2. 打开 **Company Brain** → **设置** → **Organisation**，开启适合您行业的模板。
3. 决定您需要哪些功能，其余保持关闭。
4. 在 **My settings** → **Assistant** 下检查**最高权限等级**。
5. 创建或选择一个子组织并上传第一批文档。
6. 提三个您已知答案的问题，再提一个文档中没有的问题。
