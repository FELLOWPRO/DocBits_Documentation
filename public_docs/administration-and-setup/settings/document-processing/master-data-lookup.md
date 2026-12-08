---
description: 浏览、搜索、导入和维护 DocBits 用于验证文档的主数据，并控制已关闭采购订单的保留时间。
---

# 主数据查询

**主数据查询**（侧边栏条目：**Lookup Master Data**）是您查看和维护参考数据的地方，DocBits 会将提取的文档值与这些数据进行比较：供应商、采购订单、收货记录以及您自己的列表。准确的主数据是采购订单匹配、供应商验证和字段自动补全可靠运行的基础。请从 **设置 → 文档处理 → Lookup Master Data**（侧边栏分组**文档处理**）打开。此页面仅限管理员使用。

<figure><img src="../../../.gitbook/assets/site-extra-master-data-overview-zh.png" alt="中文主数据页面；已隐藏供应商及组织数据，所示配置的英语列标题保留原文。"><figcaption><p>中文主数据页面；已隐藏供应商及组织数据，所示配置的英语列标题保留原文。</p></figcaption></figure>

同一菜单中的相关页面：[值列表](list-of-values.md)和[规则管理](rule-manager/README.md)。

## 数据源

左侧面板将您的主数据分为四个类别。每个组包含每种主数据类型对应的一张表。

| 来源 | 包含内容 | 您可以做什么 |
|--------|------------------|-----------------|
| **BOD Input data** | 从您的 ERP 以 BOD 消息接收的数据：Supplier、Supplier Accounts、Purchase Order、Purchase Order Header、Purchase_order_address、Receive Delivery 和 Receive Delivery Lines。 | 浏览和搜索。内容由 BOD 导入填充，参见[导入主数据](../../../infor-integration-and-configuration/importing-customer-master-data/README.md)。 |
| **ERP API Data** | 来自您自己的 API 端点的数据（[自定义主数据](../../../infor-integration-and-configuration/importing-customer-master-data/custom-master-data.md)）。 | 只有在 **Custom Master Data** 模块处于启用状态时才会显示齿轮图标（**设置 → 文档处理 → 模块 → Document Integration**）。它会打开包含 **Create Template** 和 **Create Endpoint** 的 **Custom Master Data** 对话框。 |
| **Imported** | 您自己以 CSV 文件上传的表。 | 点击 **+** 打开 **Upload CSV** 对话框（见下文）。 |
| **DocBits Master Data** | 在 DocBits 内部维护的主数据，例如 Supplier_item_number_mapping_2 和 Customer_item_alias。 | 浏览和搜索。 |

## 数据表

选择一张表后，它会在右侧打开。标签页可以关闭，也可以通过拖放重新排列。

* **Search by column** 和 **Search String** — 选择一列（列表包含该表的所有列）并输入要查找的文本。可以借此找到某张表的确切列名。
* **列标题** — 使用箭头排序；列菜单提供更多选项。
* **分页** — 首页、上一页、下一页和末页控件。
* **Actions** — 包含四个条目的菜单：
  * **Download as CSV** — 导出该表。
  * **Update alias** — 选择一张表（**Select Table**）并输入 **Alias**（它的显示名称），以便用户识别该表。
  * **Hide Empty Columns** — 隐藏不含任何值的列，使较宽的表更易阅读。
  * **Update custom column label** — 为通用列（例如 Custom Field 1 / `custom_field_1`）指定有意义的标题。这只更改显示的标签，不更改数据。

## 上传 CSV 文件

使用 **Imported** 旁边的 **+** 加载您自己的表。

| 字段 | 含义 | 默认值 |
|-------|---------|---------|
| **Data Type** | 数据加载到的表。 | – |
| **File** | 要上传的 CSV 文件。 | – |
| **Delimiter** | 文件中分隔各列的字符（`;` 或 `,`）。请选择您的文件所使用的字符，否则各列无法被正确拆分。 | `;` |
| **On Conflict** | 已存在相同 ID 的行时的处理方式。**REPLACE** 覆盖现有行；**IGNORE** 保留现有行，只添加新行。 | REPLACE |
| **Replace All** | 在上传之前删除该表的现有数据，使上传后的表恰好包含文件内容。仅用于完整刷新；旧数据无法恢复。 | 关闭 |
| **Auto Generate Id** | 由 DocBits 创建行 ID，而不是从文件中读取。 | 关闭 |

## 设置

点击数据源面板左下角的 **Settings**（齿轮图标）。没有保存按钮：每项更改都会立即保存。

<figure><img src="../../../.gitbook/assets/site-extra-master-data-settings-zh.png" alt="供应商 BOD 与采购订单保留期限设置。界面中的“供应商董事会”实际指供应商 BOD 设置，BOD 不是董事会。未保存更改。"><figcaption><p>供应商 BOD 与采购订单保留期限设置。界面中的“供应商董事会”实际指供应商 BOD 设置，BOD 不是董事会。未保存更改。</p></figcaption></figure>

### 供应商 BOD

**Allow Multiple Supplier Accounts Sync**（允许同步多个供应商账户）— 控制当供应商 BOD 包含多个 `<FinancialParty>` 元素时的处理方式（通常是因为供应商有多个 IBAN 或银行账户）。

* **启用**：保存所有 `<FinancialParty>` 条目，因此可以为供应商存储多个财务属性。
* **禁用**（默认）：仅保存最后一个 `<FinancialParty>` 元素；之前的元素（例如其他 IBAN）会被忽略。

此设置适用于更改之后导入的 BOD。仅当您针对每个供应商的多个银行账户进行验证时才启用它。

### 采购订单删除助手

**Delete Purchase Order After**（删除采购订单的时间）— 通过自动删除已关闭的旧采购订单来保持采购订单数据精简。

* **选项**：3 个月、6 个月、1、2、3、4 或 5 年（在某些版本中，前两项显示为 90D 和 180D）。
* **默认值**：6 个月。这也适用于从未更改过该设置的组织。
* **删除内容**：状态为*已关闭*的采购订单（及其行），前提是订单的最后一次更改早于所选期限。未关闭的订单永远不会被删除。
* **时间**：检查每 12 小时自动运行一次。
* **影响**：删除是永久性的；已删除的订单无法恢复，也不再可用于采购订单匹配。

{% hint style="warning" %}
请选择比订单发票仍可能到达的时间更长的期限。如果发票在其已关闭的订单被删除之后才到达，DocBits 将无法把它与该订单匹配。
{% endhint %}

## 视频教程

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/master-data-lists-admin/v1/zh.mp4" %}
DocBits 中的主数据来源、值列表与主数据设置
{% endembed %}

{% embed url="https://youtu.be/hn_bkeUMxJg" %}
主数据查询视频教程
{% endembed %}
