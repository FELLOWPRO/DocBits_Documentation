# 任务及其所在位置

一切都从 DocBits 客户端的 **Company Brain** 开始。左侧菜单显示 **Chat**、**Knowledge Base**、**Agents**、**Automations**、**Toolbox**、**Shared Space** 和 **Settings**。您在 **Chat** 中提问，在 **Knowledge Base** 中管理文档，管理员在 **Settings** 下启用行业模板。**Toolbox** 和 **Shared Space** 不在本文档的涵盖范围内。

界面语言跟随您的 DocBits 用户语言。我们检查了英文和德文；下面的名称是界面上显示的英文名称，与屏幕上完全一致。随行业模板提供的知识库和助手的名称目前为德文，即使在英文界面中也是如此。

<figure><img src="../../.gitbook/assets/ka-chat-start-en.png" alt="Company Brain 菜单，包含 Chat、Knowledge Base、Agents、Automations、Toolbox、Shared Space 和 Settings，以及带有输入框和智能体选择 Quick Answer 的空聊天"><figcaption><p>Company Brain 菜单和一个空聊天。</p></figcaption></figure>

“状态”列：**可用**表示在我们的测试中可以正常工作。**有限**表示在所述限制下可以工作。**不可用**表示被有意关闭或未提供。

## 任务和点击路径

| 任务 | 点击路径 | 结果 | 状态 |
| --- | --- | --- | --- |
| 启用 Company Brain | Settings → Module → Document Integration → 卡片 **Company Brain**（管理员） | 左侧菜单中出现 **Company Brain** 条目。 | 可用 |
| 启用网络搜索（可选） | Settings → Module → Document Integration → 卡片 **Company Brain** → **Functions** → **Web search**（管理员） | 助手可以搜索公共互联网；默认情况下每个搜索文本都需要您确认。请参阅[启用并控制网络搜索](web-search-admin.md)。 | 有限：尽力而为 |
| 在提问时使用网络搜索 | Company Brain → Chat → 智能体 **Smart Reasoning** → 提出需要公开信息的问题 | 助手提出一个搜索文本；您用 **Send** 确认，除非管理员关闭了确认。请参阅[在助手中使用网络搜索](web-search-use.md)。 | 有限：尽力而为 |
| 启用行业模板 | Company Brain → Settings → **Industry templates**（管理员） | 创建三个知识库和三个助手。 | 可用 |
| 启用计量单位核对（可选） | Settings → Module → Document Integration → 卡片 **Company Brain** → **Functions** → **Unit of measure reconcile**（管理员） | 助手可以将单张发票的单位、包装规格、数量和价格差异与订单、收货单和提单进行对照并加以解释。请参阅[设置计量单位核对](uom-reconcile-setup.md)。 | 有限：每个问题一张发票，只读 |
| 启用发票处理时间（可选） | Settings → Module → Document Integration → 卡片 **Company Brain** → **Functions** → **Invoice processing times**（管理员） | 助手可以逐步解释单张发票的处理时间。请参阅[设置发票处理时间](invoice-processing-times-setup.md)。 | 有限：每个问题一张发票 |
| 询问发票为何延迟付款 | Company Brain → Chat → 智能体 **Smart Reasoning** → 附上发票号码或文档 ID 提问 | 您会得到每个步骤的天数。请参阅[在聊天中解释发票处理时间](invoice-processing-times.md)。 | 有限：不含金额，不对多张发票进行评估 |
| 询问发票的数量或单位为何不一致 | Company Brain → Chat → 智能体 **Smart Reasoning** → 附上发票号码、文件名或文档 ID 提问 | 您会得到每个行项目对应的文档、带来源的换算系数以及容差。请参阅[在聊天中解释计量单位差异](uom-reconcile.md)。 | 有限：每个问题一张发票，不会更改系数 |
| 提问 | Company Brain → Chat → 在输入框下方选择一个智能体 → 输入问题 | 您会得到带来源引用的答案。 | 可用 |
| 打开来源 | Chat → 点击答案下方的来源引用 | 文档在右侧打开，并显示找到答案的页面。 | 可用；Excel 和图像有限 |
| 开始新对话 | **New chat**（聊天列表旁的 **+** 按钮） | 一个没有此前历史记录的空对话。 | 可用 |
| 创建知识库 | Knowledge Base → **Create Knowledge Base** | 选择类型和索引方式并输入名称。 | 可用 |
| 上传文档 | Knowledge Base → 打开一个知识库 → **Add Document** → **Upload Document** | 文件被读取并变为可搜索。 | 可用；照片未重新检查 |
| 上传整个文件夹 | **Add Document** → **Upload Folder** | 保留文件夹结构。 | 有限：测试了结构，没有测试选择对话框 |
| 直接撰写文本 | **Add Document** → **Online Edit** | 您撰写 Markdown 文档，并用 **Publish** 发布。 | 可用 |
| 从 DocBits 添加文档 | 打开一个知识库 → **From DocBits** | 您选择 DocBits 文档并将其添加到知识库。 | 有限：见下文 |
| 查看处理状态 | 知识库 → 文档列表，**Status** 列 | Completed、Failed 或 May be stuck；点击文档可查看其详情和处理管线。 | 可用 |
| 重新处理文档 | 选择一个文档 → **Rebuild Document** | 文档被重新读取。 | 可用 |
| 文件夹和标签 | 知识库 → 左侧文件夹树；文档行中的 **Add tags** | 文档可以排序和筛选。 | 可用 |
| 在文件夹之间移动文档 | 选择文档 → **Move to folder** | 文档更换文件夹，且不会被重新读取。 | 可用 |
| 下载多个文档 | 选择文档 → **Download selected** | 您会得到包含原件的 ZIP 文件。 | 可用 |
| 编辑文本段落 | 打开文档 → **View Chunks** → 段落上的铅笔 | 修改后的文本会立即用于回答。 | 可用 |
| 维护元数据 | 打开文档 → **Custom metadata** → 铅笔 | 每个文档最多 20 个自定义字段。 | 可用 |
| 追踪更改 | 知识库 → 齿轮符号 → **Management & Audit** → **Activity** | 列出创建、上传和更改，并附时间和人员。 | 可用 |
| 查看文档中的图像 | 知识库 → **Gallery** 选项卡 | 显示文档中嵌入的图像。 | 有限 |
| 每周概览 | Company Brain → **Automations** | 助手汇总即将到期的文档概览。 | 有限 |
| 复制知识库 | 知识库的 **Copy** 功能 | 副本在后台创建，包括文件夹。 | 有限：未单独检查屏幕上的路径 |
| 在知识库之间移动文档 | – | 多选操作中不提供。 | 不可用 |
| 通过网址获取文档 | – | 通过网址导入已被关闭。 | 不可用 |

## 启用 Company Brain（管理员）

1. 打开 **Settings** → **Module** → **Document Integration**。
2. 找到卡片 **Company Brain** 并将其启用。卡片上写着：“Chat with your documents. Answers cite their sources. Includes knowledge bases, agents and automations.”以及“After you switch this on, Company Brain appears in the left menu.”

<figure><img src="../../.gitbook/assets/ka-module-card-en.png" alt="Settings、Module、Document Integration：Company Brain 卡片，含说明和已开启的开关"><figcaption><p>Document Integration 下的 Company Brain 卡片。</p></figcaption></figure>

{% hint style="info" %}
如果左侧菜单中缺少 **Company Brain** 条目，则说明您的组织没有启用该模块。请联系您的管理员。
{% endhint %}

## 启用行业模板（管理员）

打开 **Company Brain** → **Settings** → **Industry templates**。模板涵盖建筑、化工、电气、贸易、食品、生命科学、机械工程和运输。每个模板提供什么，请参阅[行业模板](industry-templates/README.md)。

<figure><img src="../../.gitbook/assets/ka-industry-templates-en.png" alt="Company Brain Settings，Industry templates 选项卡：八张卡片，均标记为 On，显示 3 个智能体和 3 个知识库以及 Switch off 按钮"><figcaption><p>八个行业模板全部启用的 Industry templates 选项卡。</p></figcaption></figure>

1. 打开您所在行业的卡片并将其启用。卡片随后显示“On”和“3 agents · 3 knowledge bases”。
2. 将文档上传到这些知识库。
3. 要关闭，请选择 **Switch off**。助手会消失；知识库和文档保留。再次启用不会产生重复项。

只有管理员能看到 **Industry templates** 选项卡。没有管理员权限的成员使用 Chat 和现有的助手。**Settings** 还包含 **Assistant**、**Chat history**、**Memory** 和 **Models** 选项卡；此处不作介绍。

## 提问并打开来源

打开 **Chat**。输入框下方的按钮显示所选的智能体；默认是 **Quick Answer**。在 **Custom Agents** 下选择一个智能体，即可使用行业模板的助手。该助手的知识库随后会显示为输入框上方的标签。输入问题并发送。[选择合适的智能体](choose-the-right-agent.md)说明了内置智能体之间的区别。

<figure><img src="../../.gitbook/assets/ka-agent-picker-en.png" alt="聊天输入框下方的智能体选择，标题为 Select Agent，下方是 Custom Agents 列表"><figcaption><p>选择智能体：先是内置智能体，然后是您的模板的自定义智能体。</p></figcaption></figure>

每个有出处的答案都会在文本下方显示来源引用。点击后会在右侧打开预览，显示文档、其知识库以及找到答案的页面。在我们的测试中，PDF、扫描版 PDF、Word、Markdown 和文本都能显示找到答案的位置。

<figure><img src="../../.gitbook/assets/ka-chat-answer-en.png" alt="关于变更订单的追加数量和单价的聊天答案，文本下方有来源引用"><figcaption><p>带来源引用的答案。</p></figcaption></figure>

* **Excel：**文件会打开，但不会高亮显示相应的行。预览提示“Could not pinpoint the cited passage; the original is open”。
* **图像和照片：**预览显示图像。其中的文字未得到确认（“exact text not confirmed”）。
* 来源引用也可能出现在“文档中没有”旁边。它们列出助手检查过的文档；并不能证明某个数值。
* **请尽量精确**，例如使用文档编号。如果您询问一个不存在的编号，助手会回答“文档中没有”，而不是给出相似编号的数值。

## 上传文档并查看状态

知识库以列表形式显示其文档，包含名称、标签和状态。**Add Document** 会打开一个菜单，包含 **Upload Document**、**Upload Folder** 和 **Online Edit**。

<figure><img src="../../.gitbook/assets/ka-knowledge-base-list-en.png" alt="知识库列表，每张卡片带有说明和文档数量"><figcaption><p>您组织的知识库。</p></figcaption></figure>

<figure><img src="../../.gitbook/assets/ka-add-document-menu-en.png" alt="知识库的文档列表，已打开的 Add Document 菜单显示 Upload Document、Upload Folder 和 Online Edit"><figcaption><p>Add Document 菜单。</p></figcaption></figure>

1. Knowledge Base → 打开一个知识库 → **Add Document** → **Upload Document**。
2. 选择文件。在确认页面上，您可以设置标签和选项，例如是否生成摘要。然后选择 **Upload and parse**。
3. 上传面板显示计数器（“Parsing 0 of 7”）和中间状态（“Waiting to parse”、“Generating summary...”、“Searchable, still optimizing”、“Done”）。您可以离开该页面；处理会继续进行。

关于文件的说明：

* 屏幕上标明 PDF、办公格式、文本和 Markdown 每个文件最大 **50 MB**。我们没有测试过这种大小的文件。
* 在我们的测试中，PDF、扫描版 PDF、Word、Excel、Markdown、文本和照片都能被读取。电子邮件文件（.eml）和 XML 文件会被拒绝，空文件也会被拒绝。
* 再次上传相同的文件会被拒绝；已有的文件保持不变。
* **照片：**在我们的测试中，将照片作为文本读取是可行的。在早期测试版本中，在屏幕上上传照片会被阻止，直到启用图像处理（“Multimodal”）并选择了模型。我们尚未在当前版本上重新检查。

### 状态

| 显示 | 含义 | 该怎么做 |
| --- | --- | --- |
| Completed | 已读取并可搜索。 | 无需操作。 |
| Failed | 处理失败；消息显示在卡片上。 | 选择文档 → **Rebuild Document**。如果再次失败，请参阅[故障排除](troubleshooting.md)。 |
| May be stuck | 一段时间内没有进展。 | 打开处理管线，选择 **Stop parsing**，然后选择 **Rebuild Document**。如果不采取行动，文档会在一段时间后自动设置为 Failed。 |

点击某个文档可查看其详情：**Basic info**、**Custom metadata**、**Summary** 和 **File Content**（含 **Preview** 和 **View Chunks**）。详情顶部的管线符号会打开 **Processing pipeline**。它显示持续时间、主要阶段，以及时间线中的各阶段：**Document parsing**、**Chunking**、**Vectorization**、**Multimodal recognition** 和 **Post-processing**。信息符号显示该次运行使用了哪种解析配置，例如“Using knowledge base defaults”。

<figure><img src="../../.gitbook/assets/ka-processing-pipeline-en.png" alt="状态为 Done 的文档处理管线，显示持续时间、主要阶段、各阶段时间线以及提示 Parse config for this run: Using knowledge base defaults"><figcaption><p>已完成文档的处理管线。</p></figcaption></figure>

检测到停滞时，会出现提示：“No progress for N minutes; this may be stuck”。当停滞自动结束时，错误消息为“task stuck in processing…”。请使用 **Rebuild Document** 重试。我们在早期测试版本中见过这些消息。

## 从 DocBits 添加文档

使用 **Add Document** 旁边的 **From DocBits**，可以添加 DocBits 中已有的文档（例如发票），而无需再次上传。面板“Add documents from DocBits”列出您的 DocBits 文档，带有搜索字段、计数器（“0 of 20 selected”）和按钮 **Add N documents**。其下方的“Copies from DocBits in this knowledge base”列出您此前添加的内容。

{% hint style="warning" %}
凡是能打开该知识库的人，都可以阅读您添加的文档内容，即使他们无法在 DocBits 中打开这些文档。请只添加该知识库所有读者都可以查看的文档。
{% endhint %}

状态：我们通过开发者接口（API）验证了 DocBits 文档的传输，并在屏幕上看到了选择面板。在我们的检查中，没有通过该面板添加文档。

## 创建知识库

Knowledge Base → **Create Knowledge Base**。您需要选择：

* **内容类型：**Documents 或 FAQ。
* **索引方式（Indexing Strategy）：**“RAG Search”用于搜索文档，“Wiki”用于相互链接的 Wiki 页面。知识图谱是单独的设置（**Knowledge Graph**）。
* **图像：**由 **Image Processing** 控制如何处理文档内部的图像。

要打开现有知识库的设置，请使用 **Documents** 和 **Gallery** 选项卡旁边的齿轮符号。设置分为 **Basic Information**、**Indexing & Parsing**（Parser Engine、Chunking Settings、Image Processing、Knowledge Graph、Advanced Settings）、**Publishing**（Sharing）和 **Management & Audit**（Activity）。

用于嵌入、摘要和图像处理的模型是预先定义的；您无需选择嵌入模型。知识库为空时可以更改索引方式，之后则不能（“The indexing strategy cannot be changed once the knowledge base contains content”）。

{% hint style="warning" %}
**保存段落大小：**在我们的测试中，使用 **Save and Close** 保存段落大小（**Chunking Settings**）并不稳定：更改没有生效，且现有设置可能被重置。我们尚未在当前版本上重新检查。保存后请检查这些值，并且没有必要就不要更改。
{% endhint %}

## 文件夹和标签

* **文件夹树**位于知识库左侧。使用 **Move to folder** 移动文档；它们不会被重新读取。
* 将文件夹移入其自身的子文件夹会被拒绝。我们通过开发者接口（API）测试了文件夹的重命名、移动和合并，没有单独在屏幕上测试。
* **标签：**使用文档行中的 **Add tags**，或选择多个文档并选择 **Batch Tag**。注意：**Batch Tag 会替换**所选文档的现有标签。
* 按多个标签筛选时，显示拥有其中任意一个标签的文档（或）。
* 自动标签（Auto-Tag，每个文档最多 3 个）是可选的，默认关闭，并且只影响您启用之后处理的文档。

## 选择多个文档

使用复选框选择文档。底部的栏显示已选数量以及操作 **Download selected**、**Rebuild Document**、**Batch Tag**、**Move to folder** 和 **Delete selected**。

<figure><img src="../../.gitbook/assets/ka-multi-select-en.png" alt="选中两个文档的文档列表，以及包含 Download selected、Rebuild Document、Batch Tag、Move to folder 和 Delete selected 的操作栏"><figcaption><p>所选文档的操作栏。</p></figcaption></figure>

{% hint style="warning" %}
**Delete selected** 会删除所选文档。确认前请检查所选内容。
{% endhint %}

## 编辑文本段落

在文档中，**View Chunks** 显示文本段落。每个段落都有铅笔、历史记录和开关。保存后，该段落会被重新索引，答案会使用新文本。早期版本保留在历史记录中，可以恢复。如果两人同时编辑同一个段落，第二个人会收到冲突消息（“Chunk was modified by another user”），并需要重新加载。更改后，您可以重新生成文档摘要，或手动输入。

## 元数据

每个文档最多可以有 20 个自定义字段（显示为“20/20”）。第 21 个字段会被拒绝。

## 复制、移动和下载

* **复制知识库**在后台运行，并带走文档和文件夹。副本与原件同名；请重命名，以便区分。
* **批量下载：**只有具有编辑权限的角色（Contributor 及以上）才可以下载；Viewer 不可以。ZIP 文件保留原始文件名。
* 我们没有测试下载超过 200 个文档或非常大的数据量。

## Wiki、知识图谱和图库

* **Gallery**（**Documents** 旁边的选项卡）：显示**文档中嵌入**的图像（例如在 PDF 或 Word 中），前提是已启用图像处理。单独上传的照片不会出现在那里；它们通过文字识别读取，可用于提问。在我们的测试中，图像的描述为空（“No caption”）。
* **知识图谱：**在管理员启用功能 **Knowledge graph** 之后，按知识库在**设置** → **Knowledge Graph**（**Enable Entity-Relationship Extraction**）下启用。它的作用和代价：[知识图谱](knowledge-graph.md)。
* **Wiki 和知识图谱：**图谱助手会针对某个文档列出相关文档及来源，例如哪些报告引用了某张运单。我们在单独的演示知识库上测试了这一点，尚未在行业模板上测试。请将其视为已构建，但尚未经过端到端测试。

## 每周概览（Automations）

**Automations** 为每个行业模板列出一个每周计划（“Every Mon at 07:00”）。每个计划最初都是 **Paused**。其背后的助手根据您的文档汇总即将到期的内容，附带出处，并在缺少日期时给出提示。在我们的测试中，该概览在八个行业中手动启动时都成功运行。

<figure><img src="../../.gitbook/assets/ka-automations-en.png" alt="Automations 列表，包含八个每周计划，均为 Every Mon at 07:00 并标记为 Paused"><figcaption><p>行业模板的每周计划，全部处于暂停状态。</p></figcaption></figure>

限制：结果出现在助手的历史记录中；不提供电子邮件发送。我们没有单独测试从 **Automations** 屏幕启动。我们检查了结果是否成功以及格式，没有逐行检查其正确性。

## 角色

* **Administrator：**启用和关闭模块及行业模板。
* **Contributor（成员的默认角色）：**上传、编辑和删除自己的知识库，并创建新的知识库。
* **Viewer：**阅读和提问。上传、编辑、删除、创建和下载对 Viewer 是被阻止的，屏幕上也不提供。

这些角色规则来自我们在单独测试安装上的测试；我们没有在当前开发环境上重新测试。

另请参阅：[故障排除](troubleshooting.md)和[它能做什么、不能做什么](what-it-can-and-cannot-do.md)。
