# 筛选文档

<figure><img src="../../../.gitbook/assets/dashboard-filter-detail-zh-20270102.png" alt="仪表板筛选面板中的状态、已分配至和需要重新启动选项"><figcaption><p>组合使用三个筛选条件，找到需要处理的文档。</p></figcaption></figure>

在仪表板上，您可以按文档名称搜索，再按状态、分配对象、导入日期或文档类型缩小范围。表格只显示同时满足所有条件的文档。

## 按名称查找文档

1. 打开**仪表板**。
2. 在表格上方的搜索栏中输入文档名称的一部分，例如 `0412`，然后按回车键。表格会列出匹配的文档，**所有文件**旁的数字表示匹配数量。
3. 要查找其他文档，请替换搜索词。如果要按字段搜索，请参阅[快速搜索](quick-search.md)。

<figure><img src="../../../.gitbook/assets/dashboard-filter-search-zh-20270102.png" alt="在搜索栏输入 0412 后，表格中只显示 INV-2026-0412.pdf"><figcaption><p>搜索文档名称的一部分即可找到匹配的文件。</p></figcaption></figure>

## 按状态、分配对象或重新处理要求筛选

1. 点击搜索栏右侧的滑块图标，打开筛选面板。
2. 在**状态**中勾选一个或多个处理状态。
3. 在**已分配至**中选择用户，查看分配给该用户的文档。如果组织已启用组权限，您还可以在同一列表中选择可用的组。
4. 如果只想查看需要重新处理的文档，请勾选**需要重新启动**。
5. 点击**应用**。要清空此面板中的选择，请点击**清除筛选条件**。搜索词和日期范围会保留。

<figure><img src="../../../.gitbook/assets/dashboard-filter-panel-zh-20270102.png" alt="搜索栏右侧的滑块图标及下方展开的筛选面板"><figcaption><p>选择条件后，点击面板右下角的“应用”。</p></figcaption></figure>

<figure><img src="../../../.gitbook/assets/dashboard-filter-status-zh-20270102.png" alt="状态列表中的复选框，包括准备验证、准备审核和待批准"><figcaption><p>可以同时勾选多个状态。</p></figcaption></figure>

<figure><img src="../../../.gitbook/assets/dashboard-filter-assign-zh-20270102.png" alt="已分配至下拉列表中的三个示例用户"><figcaption><p>在“已分配至”中选择负责处理文档的用户。</p></figcaption></figure>

各处理状态的含义见[文档状态](document-status.md)。

## 选择导入日期范围

在搜索栏旁选择**30天**、**90天**、**180D**、**365天**或**全部**，按导入日期筛选。**180D** 表示最近 180 天。要指定其他日期范围，请点击**自定义**，选择**开始日期**和**结束日期**，然后点击**应用**。

<figure><img src="../../../.gitbook/assets/dashboard-filter-date-zh-20270102.png" alt="已选中自定义日期范围，下方显示开始日期、结束日期和应用按钮"><figcaption><p>选择起止日期，按文档的导入时间筛选。</p></figcaption></figure>

## 使用文档类型标签页

1. 点击**全部**标签页旁的 **+**，查看组织可用的文档类型。
2. 选择一种类型，例如**发票**。点击新增的**发票**标签页，表格将只显示发票。点击**全部**可取消类型限制并保留标签页。
3. 将鼠标指针移到标签页上，点击 **×** 即可移除该标签页。**全部**标签页无法移除。

DocBits 会将标签页保存在您的用户设置中。下次打开仪表板时，您仍能看到保留的标签页。

<figure><img src="../../../.gitbook/assets/dashboard-filter-type-zh-20270102.png" alt="点击加号后，文档类型菜单列出发票、采购订单、送货单和订单确认"><figcaption><p>点击“发票”可添加对应的标签页。</p></figcaption></figure>

<figure><img src="../../../.gitbook/assets/dashboard-filter-invoice-zh-20270102.png" alt="已选中的发票标签页及右侧的关闭图标"><figcaption><p>点击“全部”可再次查看所有类型。点击“×”可移除发票标签页。</p></figcaption></figure>

如果 **+** 菜单中没有类型，请让管理员检查您的组织当前启用了哪些文档类型。请参阅 [文档类型](../../../administration-and-setup/settings/global-settings/document-types/README.md)。要保存筛选器组合以备后用，请参阅 [个人仪表板](personal-dashboards.md)。

**哪个筛选条件隐藏了文档？** · [导入和搜索](../../../practice/50-cases.md#set-1)
