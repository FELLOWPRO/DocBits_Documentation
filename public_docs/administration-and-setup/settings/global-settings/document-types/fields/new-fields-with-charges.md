# 创建含附加费用的字段

文档上的某些金额并不是普通的行项目，例如运费、燃油附加费或附加服务费。DocBits 可以将它们记录在**单独的字段**中，并将该字段映射到**成本元素**，使金额作为正确的附加费用到达您的 ERP，而不是作为普通行项目。

本页说明如何向文档类型添加这样的字段。有关字段的一般说明，请参阅[字段](README.md)和[添加和编辑字段](adding-and-editing-fields.md)。

## 步骤 1：打开文档类型的字段设置

1. 前往 **Settings → Document Processing → Document Types**。
2. 在文档类型的卡片上，点击 **Fields**。

该文档类型的 **Field Settings** 页面随即打开。顶部是 **OCR** 和 **MATCH SCORE** 滑块以及 **Restore defaults**，下方是按文档区域分组的字段：*Invoice details*、*Payment details*、*Purchase order* 等。每个组都有自己的 **Create field** 按钮。

<figure><img src="../../../../../.gitbook/assets/field-settings-overview.png" alt="文档类型的 Field Settings 页面"><figcaption><p>文档类型的字段组，每个组都有自己的 Create field 按钮</p></figcaption></figure>

每一行是一个字段。在字段名称旁边，您可以看到 **REQUIRED**、**Read Only**、**Hidden** 和 **FORCE VALIDATION** 开关、**Use AI** 选项，以及 **OCR** 和 **MATCH SCORE** 阈值。

## 步骤 2：创建字段并启用附加费用

1. 在新字段所属的组（例如 *Invoice details*）中点击 **Create field**。
2. 在 **Document field details** 对话框中，输入 **Name**，即字段的技术名称。它必须以字母开头，只能包含字母、数字和下划线（最多 64 个字符），必须唯一，且之后无法更改。
3. 输入 **Title**，即用户在界面中看到的名称。
4. 在 **Select field type** 下选择数据类型。字段创建后同样无法更改。
5. 勾选 **Enable charges element**。随即出现 **Please select costing mapping** 下拉列表。
6. 选择该金额所属的附加费用类型。勾选附加费用元素后，成本映射为必填。

<figure><img src="../../../../../.gitbook/assets/field-charges-dialog.png" alt="已勾选 Enable charges element 的 Document field details 对话框"><figcaption><p>勾选 Enable charges element 会打开成本映射下拉列表</p></figcaption></figure>

{% hint style="info" %}
成本元素列表不属于字段设置，它来自您的主数据，并且只有在您的组织开启了成本元素的表格提取时才会填充。您要映射的附加费用必须在创建字段之前配置好：请参阅[成本元素的表格提取](../../../../../infor-integration-and-configuration/importing-customer-master-data/m3/table-extraction-for-costing-element.md)。
{% endhint %}

## 步骤 3：保存

1. 在对话框中点击 **Save**。字段会立即创建并出现在其所属的组中；**Back** 会关闭对话框而不创建字段。
2. 只有之后在字段行中进行更改时才需要 **Save Settings**。

此后，该字段会随文档一起被提取，并带有其附加费用类型。

## 效果与限制

* 该字段的金额会带着您所选的附加费用类型传递，而不是作为普通行项目。成本元素来自您的主数据；如果下拉列表为空，请先配置它们（参见上方提示）。
* 名称和数据类型之后无法更改。创建字段时请谨慎选择成本映射。

关于编辑字段、组、搜索、每个字段的 **OCR** 和 **MATCH SCORE** 以及 **Master Data Settings**，请参阅[字段](README.md)和[添加和编辑字段](adding-and-editing-fields.md)。
