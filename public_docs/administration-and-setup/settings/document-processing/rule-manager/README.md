# 规则管理

规则管理定义当发票与其采购订单（PO）不一致时 DocBits 如何处理：例如数量、单价、附加费用或税额不同。规则集针对每种差异类型描述：是否接受发票的值、是否改用 PO 的值，以及剩余差异如何在导出中传递（例如作为行费用或借记/贷记通知单）。

当您导出到 ERP，且您的流程需要对 PO 偏差进行明确处理时，请使用它。规则集由管理员编辑，通常与负责 ERP 导出映射的人员一起进行。规则集是一个 TOML 文件：它可以被选作 M3 导出的映射文件（参见[导出](../export/README.md)，选项 **Select TOML**），因此它也会决定发送到 ERP 的内容。

## 在哪里找到

**设置** → **文档处理** → **Lookup Master Data** → **规则管理**（位于 **List of Values** 旁边）。如果看不到该条目，管理员可以在**设置** → **模块**下检查是否已启用规则管理模块。

<figure><img src="../../../../.gitbook/assets/s150-rule_management-zh.png" alt="规则管理列表及新建按钮；规则集名称已隐藏"><figcaption><p>规则管理列表。此示例中已隐藏已配置的名称。</p></figcaption></figure>

## 规则集列表

| 列 | 含义 |
| --- | --- |
| **名称** | 规则集的名称。带有橙色 **Default** 徽章的条目是 DocBits 提供的模板。 |
| **描述** | 该规则集处理内容的简短摘要。 |
| **最后修改者** | 最后更改该规则集的用户。 |
| **最后修改时间** | 最后一次更改的时间。 |
| **操作** | 行菜单（三个点）提供 **Edit**、**Duplicate** 和 **Delete**。**Default** 行不提供 **Delete**。 |

**名称**和**描述**可以排序和筛选；列表每页显示 25 行。

点击**新建**创建规则集。如有默认模板，新规则集会以其为起点；保存之前必须填写**名称**。点击某一行（或选择 **Edit**）打开编辑器。

{% hint style="info" %}
**Default** 模板为只读：它们以“View Template”打开，其规则复选框、**保存**和 **Test Export Json** 均被禁用，也无法删除。如需调整，请复制它。副本的名称带有后缀“(Copy)”，可以自由编辑。
{% endhint %}

## 编辑器

<figure><img src="../../../../.gitbook/assets/s150-rule_detailed_editing-zh.png" alt="规则编辑器，包含名称和描述字段、带有 Section 下拉列表的添加规则行、含 Active、Name 和 Section 列的规则表，以及右侧的 TOML 文件"><figcaption><p>规则编辑器：左侧为规则，右侧为底层 TOML 文件。</p></figcaption></figure>

* **名称**和**描述**用于在列表中标识规则集。
* **Add Rule**：输入规则名称，选择其适用的 **Section**（**Cost Lines**、**Tax Lines**、**Position Lines**、**Line Charges** 或 **Header Charges**），然后点击 **Add Rule**。**Position Lines** 区域在规则表中显示为 **Receipt Lines**。
* 规则表列出每条规则的 **Active** 复选框、**Name** 和 **Section**，以及带有该规则 **Delete** 的 **Actions** 菜单（三个点）。未激活的规则不会被应用。
* 点击某条规则即可选中它。此时 **Add Rule** 按钮会变为 **Update Rule**（并带有 **Cancel**），该规则的 **Criteria** 和 **Actions** 面板随之打开（见下文）。
* **TOML-File** 面板以文本形式显示规则集的完整配置。您添加的规则会写入其中；高级用户可以直接编辑。
* **保存**用于存储规则集。
* **Test Export Json** 打开测试面板：输入 **Document id** 并点击 **Test**。它会显示该文档按其文档类型已保存的导出配置当前生成的导出 JSON。规则的更改只有在保存 TOML 并在导出设置中分配（**Select TOML**）之后才会显示在这里；编辑器中未保存的修改不会被使用。**Default** 模板的该按钮为禁用状态。

在生产环境中依赖已更改的规则集之前，请使用能代表您所配置偏差的文档进行测试。

## 规则的构成

每条规则由条件和操作组成，在选中规则后于 **Criteria** 和 **Actions** 面板中编辑。

* **Criteria** 决定规则何时适用。选择要比较的值（例如数量、单价或单位费用）、**Comparison Type**（**Difference** 或 **Value**）和 **Comparison Operator**（**Equal**、**Greater than**、**Greater than or equal**、**Less than**、**Less than or equal**、**Within tolerance**、**Outside tolerance**），然后输入 **Value**。**Approved** / **Rejected** 选项只在 **Outside tolerance** 时提供。可以在条件表中删除单个条件。
* **Actions** 说明条件匹配时要做什么：选择 **Action Type**（使用收货行、成本行、表头费用、行费用或税行，或创建相应的借记通知单或贷记通知单条目；贷记通知单还包括税行）。根据所选操作，您可以设置数量、单价、金额、成本要素、序列、总账科目、凭证文本以及 **Dimension 1** 至 **Dimension 7** 等值，并可选择启用 **Add condition expression** 以进一步限制该操作。

TOML 文件还包含一个元数据块（版本、修订、作者、描述、创建和更新时间）以及一个导出配置，该配置将 DocBits 字段映射到导出的字段（表头、税行、订单表头费用、收货行、订单行费用、成本行、借记通知单和贷记通知单）。仅在与负责 ERP 导出的人员一起时才更改导出配置。

## 示例

[TransactionConfig Pro 模板](transactionconfig-pro-template/README.md)通过带有实际数字的示例，逐一介绍了 18 个说明性案例（数量、单价、费用和税额，各自在容差范围内或超出容差范围，已审批或已拒绝）。

## 风险

* 规则集会影响 PO 匹配结果以及导出到 ERP 的内容。错误的规则可能导致目标系统中出现错误的金额或文档。
* 差异最终成为借记通知单、贷记通知单、行费用还是不产生任何结果，取决于规则集和导出映射。请与您的财务团队确认预期的会计处理方式。
* 删除规则集（或单条规则）会立即生效，没有确认提示。如果以后可能还需要它，请先复制该规则集。
