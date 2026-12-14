# 选择合适的智能体

## 哪个智能体适合我的问题？

供应商 Demo Nord 宣布停止供应 P7。采购部门今天必须澄清三件事。供货何时截止？订购了多少？哪些工厂需要替代方案？请根据你当前想要回答的问题选择智能体。

这五个条目是内置智能体。语言模型的选择是单独的设置。你可以为固定任务和数据源单独配置自定义智能体。

<figure><img src="../../.gitbook/assets/cb-select-zh-choice.png" alt="哪个智能体适合我的问题？"><figcaption><p>哪个智能体适合我的问题？</p></figcaption></figure>

| 你的问题 | 聊天中的智能体 | 你需要核查的内容 |
| --- | --- | --- |
| 查找一个日期 | [Standard](choose-the-right-agent/standard.md) | 收件日期与供货截止日期 |
| 比较多份凭证 | [Thorough](choose-the-right-agent/thorough.md) | 规则与例外 |
| 理解一个流程 | [维基问答](choose-the-right-agent/wiki-questioner.md) | 职责与核查步骤 |
| 用表格进行计算 | [数据分析师](choose-the-right-agent/docbits-data-analyst.md) | 金额与排除的行 |
| 追踪依赖关系 | [知识图谱专家](choose-the-right-agent/knowledge-graph-expert.md) | 连接与原始凭证 |

<figure><img src="../../.gitbook/assets/cb-select-zh-menu.png" alt="选择菜单中的条目"><figcaption><p>选择菜单中的条目</p></figcaption></figure>

在较早版本中，前两个条目可能仍显示为 Quick Answer 和 Smart Reasoning。排列顺序和可见的智能体取决于已开通的功能。

截图中的部分名称显示为德语。请参考以下对照。 **维基问答** ↔ Wiki-Fragen · **数据分析师** ↔ DocBits Datenanalyst · **知识图谱专家** ↔ Wissensgraph-Experte

## 练习准备步骤

[下载练习资料包 (ZIP)](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/zh/public_docs/.gitbook/assets/P7-V57-zh.zip)

ZIP 文件包含六份虚构的 PDF 和一份 CSV 文件。请解压。第一次尝试只需使用 K57.pdf。要比较全部五个智能体，你需要自建一个练习知识库。

### 使用单个文件快速入门

对于快速提问，您可以将 K57.pdf 直接上传到新对话中。仅靠附件不足以完成 Wiki 和图谱练习。

### 文件

1. 在 Company Brain 中打开知识库。创建一个基于文档的知识库，命名为 P7 Demo · V57。请使用访问受限的测试区域。
2. 上传前先打开高级设置。启用文本片段 RAG 检索，对于 Wiki 练习还需启用 Wiki 页面自动创建。关于关系，请先按照知识图谱指南操作。
3. 保存知识库。将解压后的七个文件作为文档添加进去，然后启动处理。检查文件列表。文本可搜索并不意味着 Wiki 和图谱也已完成。

[启用知识图谱](choose-the-right-agent/knowledge-graph-expert.md)

<figure><img src="../../.gitbook/assets/cb-select-zh-index.png" alt="知识库与搜索"><figcaption><p>知识库与搜索</p></figcaption></figure>

打开一个新聊天。在输入框下方点击当前智能体，从表格中选择名称。输入 @V57 并在匹配列表中选择该知识库。仅匹配到单个文件时，问题将被限定在该文件范围内。

发送前检查输入框上方的名称。用叉号移除无关来源。还可通过权限设置进一步限制访问。

如果您只看到单个文件，请检查是否处于正确的组织并拥有知识库的读取权限。在搜索结果中选择带有文件夹图标的集合。

## 一个案例，五个视角

该截图展示了使用练习文件德语原件进行的测试。下载中可获取你所在语言的版本。文件标识和数字保持不变。措辞和出处可能有所不同。

### 1 · [Standard](choose-the-right-agent/standard.md)

根据K57，P7的供货到哪一天截止？请注明来源。

<figure><img src="../../.gitbook/assets/cb-select-zh-out1.png" alt="Standard · K57.pdf"><figcaption><p>Standard · K57.pdf</p></figcaption></figure>

K57确认P7的供货截止日期为30.09.2027。15.06.2027是该函件的收件日期。该来源未涉及P8的任何信息。

### 2 · [Thorough](choose-the-right-agent/thorough.md)

请对比V57、N57和K57。P7和P8的供货何时截止？请为两个日期提供依据。

<figure><img src="../../.gitbook/assets/cb-select-zh-out2.png" alt="Thorough · V57.pdf · N57.pdf · K57.pdf"><figcaption><p>Thorough · V57.pdf · N57.pdf · K57.pdf</p></figcaption></figure>

V57写明31.12.2027。N57仅将P7的终止日期提前至30.09.2027。K57确认了这一日期。P8仍为31.12.2027。采购部门需要为P7更早寻找替代方案。

### 3 · [维基问答](choose-the-right-agent/wiki-questioner.md)

P7的供应商更换流程如何进行？请说明职责分工并关联Wiki页面。

<figure><img src="../../.gitbook/assets/cb-select-zh-out3.png" alt="维基问答 · W57.pdf"><figcaption><p>维基问答 · W57.pdf</p></figcaption></figure>

采购部门登记解约通知并确定相关工厂。质量保证部门核查Z17和Z18。若缺少日期，则以书面形式询问。核查完成后，由厂方管理层确认转换。

### 4 · [数据分析师](choose-the-right-agent/docbits-data-analyst.md)

请先在 B57.csv 中筛选产品为 P7 且状态为已确认的订单。排除其他产品和已取消的订单。列出选中的订单编号，再按数量乘以单价计算各工厂的净额及总净额。

<figure><img src="../../.gitbook/assets/cb-select-zh-out4.png" alt="数据分析师 · B57.csv · B57.pdf"><figcaption><p>数据分析师 · B57.csv · B57.pdf</p></figcaption></figure>

P7在北区工厂的B01和B02合计为1900 EUR。南区工厂的B03为1200 EUR。确认的净值为3100 EUR。B04已取消，B05属于P8。该金额是订单价值，不是额外成本的预测。

### 5 · [知识图谱专家](choose-the-right-agent/knowledge-graph-expert.md)

哪些工厂和产线通过P7与Demo Nord关联？请展示关系并注明来源。

<figure><img src="../../.gitbook/assets/cb-select-zh-out5.png" alt="知识图谱专家 · R57.pdf"><figcaption><p>知识图谱专家 · R57.pdf</p></figcaption></figure>

Demo Nord供应P7。北区工厂在L1使用P7，南区工厂在L2使用P7。西区工厂在L3使用P8。仅凭共同的供应商，还不能使L3成为受影响的产线。

## 交接用的五项结果

将五项已核查的结果汇总到一张表格中，包含来源、发现、未决问题和责任人。在选择菜单中切换不会自动移交任务。如进行委托，请检查工具调用和每项任务的完成情况。如果该功能缺失，请手动传递结果。

```text
仅汇总关于供应商变更的已核查发现。区分最终日期、已确认的订单金额、受影响的产线、缺失的凭证和职责归属。每条陈述须注明出处。标记信息缺口。不得触发任何订购、审批或消息发送。
```

### 在同一对话中测试两个子任务

本练习请选择列表中的第二个智能体。启动一个新对话。任务中包含已核验的数据。以此测试委派功能。在原始文档中查找时请使用各单项练习。

```text
使用 spawn_agent 并行启动两个子智能体。仅使用这些已核验的练习数据。A 核验 V57 和 N57 中的日期。B 核验 R57 和 B57 中的范围。V57 截止日期为 31.12.2027，N57 将 P7 提前至 30.09.2027。R57 中 P7 出现在 L1 和 L2，P8 出现在 L3。根据 B57 确认的 P7 金额为 3100 EUR。等待两者完成，并用最多三句话为采购部门汇总结果。不发送，不审批。明确报告缺失的委派。 请用中文回答，最多三句，并注明来源。
```

打开工具调用记录，查找两项已完成的任务。回答中仅有两段内容不足以作为证明。角色 A 和 B 适用于本任务。菜单中的五个条目不会因此自动合并执行。

<figure><img src="../../.gitbook/assets/cb-select-zh-joint.png" alt="检查工具调用"><figcaption><p>检查工具调用</p></figcaption></figure>

[多智能体协作](multi-agent.md) · [创建自定义智能体](agents.md) · [自动化](automations.md) · [知识库与搜索](knowledge-bases-and-search.md)

## 现在自己动手测试

第一次尝试时，请选择一个已知结果的案例。之后将练习文件替换为已批准的自有资料。先测试一个凭证完整的案例，再测试一个存在信息缺口的案例。

[多智能体协作 · 12](multi-agent-use-cases.md)

## 行业模板的助手

列表中的 **Custom Agents** 是您的行业模板的助手（请参阅[行业模板](industry-templates/README.md)）。它们为某一行业的文档做好了准备：每个助手都有固定的指令，并使用其模板的知识库。它们都分多个步骤工作，并使用搜索、读取文档和列出文档；其中一些还可以向您提问。

选择其中一个后，其知识库会显示为输入框上方的标签。针对您所在行业文档的问题，请选择匹配的助手，而不是内置智能体。

## 选择知识库

内置智能体被设置为搜索您有权阅读的所有知识库。输入框上方的标签显示使用了哪些知识库；您可以点击标签上的 **×** 将其移除，以缩小搜索范围。知识库越少且越匹配，答案越精确。

## Wiki 和知识图谱：预期效果

这两个专业智能体仅在具有相应索引的知识库上才有用。九个行业模板中有八个使用标准文档搜索（“RAG Search”），既没有 Wiki，也没有知识图谱。模板**法务与合同**在其知识库 **Contracts and amendments** 中构建知识图谱（请参阅[法务与合同](industry-templates/legal-and-contracts.md)）。Wiki 选项和知识图谱设置可在知识库设置中找到，且这两个智能体都会出现在智能体列表中。我们在单独的演示知识库上测试了 Wiki 和知识图谱，没有在行业模板上进行端到端测试。
## 您的环境中开通了哪些功能？

在设置、组织、功能中可查看每项功能的状态。该状态适用于您的组织，可能与我们的测试环境不同。

* **开启：** 组织允许该功能。例如，您自己添加的模型只有在自定义模型（**Own models**）为**开启**时才能使用。
* **关闭：** 该功能可提供，但已关闭。请检查前提条件，之后管理员可以将其开启。
* **尚不可用：** 该功能目前在您的环境中不提供，您无法开启。

在我们的测试环境中（2026 年 12 月 14 日检查），自定义模型和 MCP 服务已开启。网页搜索、外部数据源、代码环境和渠道显示“尚不可用”。这只是示例，不是承诺：我们不承诺您的环境提供这些功能，也不承诺提供具体的渠道或连接。以设置、组织、功能中显示的内容为准。仅显示开关不能证明连接可用。

[管理](administration.md) · [多智能体协作实战](multi-agent.md)

另请参阅：[任务及其所在位置](tasks-and-where-to-find-them.md)和[它能做什么、不能做什么](what-it-can-and-cannot-do.md)。
