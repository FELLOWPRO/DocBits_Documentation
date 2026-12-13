# 将税码导出到 LN

## **概述：**

\
本指南介绍税码、字段、布局和导出映射的配置示例。中文截图展示当前设置入口，没有在本次检查中创建这些税务配置或执行 LN 端到端导出。请在测试环境完成映射、金额及导出结果验证后再用于业务。

## **单个税码**

### **步骤 1：设置值列表**

1.  前往 **设置** -> **文档处理** -> **查找主数据** -> **值列表**。

    <figure><img src="../../../.gitbook/assets/site-extra-list-of-values-zh.png" alt="DocBits 值列表，已隐藏组织自定义列表的名称。"><figcaption><p>DocBits 值列表，已隐藏组织自定义列表的名称。</p></figcaption></figure>
2.  点击 **新的**。

    <figure><img src="../../../.gitbook/assets/taxcodes-2-20261207-zh.png" alt="值列表页面，左侧为现有列表，上方为新的按钮"><figcaption></figcaption></figure>
3.  创建名为 `Tax_Country` 的列表，然后点击 **保存**。

    <figure><img src="../../../.gitbook/assets/taxcodes-3-20261207-zh.png" alt="创建新列表窗口，名称为 Tax_Country，另有子组织字段和保存按钮" width="375"><figcaption></figcaption></figure>
4.  再创建以下三个列表：

    * `Tax_Code_Full`
    * `Tax_Code_Reduced`
    * `Tax_Code_Free`

    <div align="left"><figure><img src="../../../.gitbook/assets/taxcodes-28-20261207-zh.png" alt="创建新列表窗口，名称为 Tax_Code_Full"><figcaption></figcaption></figure> <figure><img src="../../../.gitbook/assets/taxcodes-29-20261207-zh.png" alt="创建新列表窗口，名称为 Tax_Code_Reduced"><figcaption></figcaption></figure> <figure><img src="../../../.gitbook/assets/taxcodes-30-20261207-zh.png" alt="创建新列表窗口，名称为 Tax_Code_Free"><figcaption></figcaption></figure></div>
5.  点击其中一个新建的列表以打开它。然后点击 **添加行** 按钮添加新行。

    <figure><img src="../../../.gitbook/assets/taxcode-4-20261207-zh.png" alt="值列表页面，已选中 Tax Country 列表，右上角为添加行按钮"><figcaption></figcaption></figure>
6.  输入 LN 中相应的所需值，然后点击 **保存** 保存更改。

    * 如果有多个代码，请在相应列表中为每个值添加一行并保存。

    <div align="left"><figure><img src="../../../.gitbook/assets/taxcodes-5-20261207-zh.png" alt="创建值面板，值字段中输入 DE"><figcaption></figcaption></figure> <figure><img src="../../../.gitbook/assets/site-extra-list-value-new-zh.png" alt="新建值的表单，包含子组织、同义词和翻译；未输入或保存数据。语言选项用于该值的翻译。"><figcaption><p>新建值的表单，包含子组织、同义词和翻译；未输入或保存数据。语言选项用于该值的翻译。</p></figcaption></figure></div>

    * **注意：**您可以在 LN 中通过以下路径找到税码：**Common** → **Taxation** → **Master Data** → **Tax Codes** → **Tax Codes by Country**

    <figure><img src="../../../.gitbook/assets/TaxCodes_LN.png" alt="外部 Infor LN 税码配置示例，界面为英文，部分配置说明为德文；保留原始代码和示例值。此图不是中文 DocBits 界面，也不是现行税务规则或推荐配置。"><figcaption><p>外部 Infor LN 税码配置示例，界面为英文，部分配置说明为德文；保留原始代码和示例值。此图不是中文 DocBits 界面，也不是现行税务规则或推荐配置。</p></figcaption></figure>

### **步骤 2：在 DocBits 中添加字段**

1.  前往 **设置** -> **文档处理** -> **文档类型**。

    <figure><img src="../../../.gitbook/assets/site-extra-document-types-zh.png" alt="中文文档类型页面；Standard 和 Extraction 仍为英文。文档类型激活与提取模式属于独立配置。"><figcaption><p>中文文档类型页面；Standard 和 Extraction 仍为英文。文档类型激活与提取模式属于独立配置。</p></figcaption></figure>
2.  在要添加字段的文档类型对应的菜单中选择 **字段**。

    <figure><img src="../../../.gitbook/assets/taxcodes-7-20261207-zh.png" alt="文档类型页面，发票类型的字段链接已高亮"><figcaption></figcaption></figure>
3.  在相应税额字段组（界面中的名称为 **税率及税额**）中，按下表配置六个字段。技术名称和值列表标识必须保持一致：

    <figure><img src="../../../.gitbook/assets/taxcodes-8-20261207-zh.png" alt="发票的字段页面，税率及税额组中的创建字段按钮已高亮"><figcaption></figcaption></figure>

<table data-header-hidden><thead><tr><th width="306"></th><th width="139"></th><th width="119"></th><th></th></tr></thead><tbody><tr><td><strong>名称</strong></td><td><strong>标题</strong></td><td><strong>字段类型</strong></td><td><strong>值列表</strong></td></tr><tr><td><code>tax_country</code></td><td>税务国家/地区</td><td>Dropdown</td><td>Tax_Country</td></tr><tr><td><code>tax_country_2</code></td><td>税务国家/地区（减免）</td><td>Dropdown</td><td>Tax_Country</td></tr><tr><td><code>tax_country_3</code></td><td>免税国家/地区</td><td>Dropdown</td><td>Tax_Country</td></tr><tr><td><code>tax_code_without_country</code></td><td>税码</td><td>Dropdown</td><td>Tax_Code_Full</td></tr><tr><td><code>tax_code_without_country_2</code></td><td>减免税码</td><td>Dropdown</td><td>Tax_Code_Reduced</td></tr><tr><td><code>tax_code_without_country_3</code></td><td>免税税码</td><td>Dropdown</td><td>Tax_Code_Free</td></tr></tbody></table>

<div><figure><img src="../../../.gitbook/assets/taxcodes-10-20261207-zh.png" alt="文档字段详细信息窗口：tax_country，类型 Dropdown，值列表 Tax_Country"><figcaption></figcaption></figure> <figure><img src="../../../.gitbook/assets/taxcodes-11-20261207-zh.png" alt="文档字段详细信息窗口：tax_country_2，类型 Dropdown，值列表 Tax_Country"><figcaption></figcaption></figure> <figure><img src="../../../.gitbook/assets/taxcodes-12-20261207-zh.png" alt="文档字段详细信息窗口：tax_country_3，类型 Dropdown，值列表 Tax_Country"><figcaption></figcaption></figure></div>

<div><figure><img src="../../../.gitbook/assets/taxcodes-13-20261207-zh.png" alt="文档字段详细信息窗口：tax_code_without_country，类型 Dropdown，值列表 Tax_Code_Full"><figcaption></figcaption></figure> <figure><img src="../../../.gitbook/assets/taxcodes-14-20261207-zh.png" alt="文档字段详细信息窗口：tax_code_without_country_2，类型 Dropdown，值列表 Tax_Code_Reduced"><figcaption></figcaption></figure></div>

4.  保存每个字段后，点击 **保存设置** 应用更改。



### **步骤 3：编辑布局**

1.  前往 **设置** -> **文档处理** -> **文档类型**。

    <figure><img src="../../../.gitbook/assets/site-extra-document-types-zh.png" alt="中文文档类型页面；Standard 和 Extraction 仍为英文。文档类型激活与提取模式属于独立配置。"><figcaption><p>中文文档类型页面；Standard 和 Extraction 仍为英文。文档类型激活与提取模式属于独立配置。</p></figcaption></figure>
2.  打开要编辑的文档类型对应的 **布局** 菜单。

    <figure><img src="../../../.gitbook/assets/taxcodes-19-20261207-zh.png" alt="文档类型页面，发票类型的布局链接已高亮"><figcaption></figcaption></figure>

    <figure><img src="../../../.gitbook/assets/s150-origin_layout_1-zh.png" alt="中文布局编辑器示例，用于说明分组、字段和布局编辑入口。已有测试布局名称保留原文；本图没有配置本指南的 Tax_Country 字段、重复税务分组或 LN 导出结果。"><figcaption><p>中文布局编辑器示例，用于说明分组、字段和布局编辑入口。已有测试布局名称保留原文；本图没有配置本指南的 Tax_Country 字段、重复税务分组或 LN 导出结果。</p></figcaption></figure>
3.  选择要应用税码的 **Document Origin**。


4.  向下滚动到 **Tax Details** 部分。

    <figure><img src="../../../.gitbook/assets/taxcodes-21-20261207-zh.png" alt="布局构建器中的 Tax Details 组及其字段"><figcaption></figcaption></figure>


5. 展开 **Form Elements** 下拉菜单。
6.  在 **Tax Details** 部分使用 **Horizontal Separator Tool**。将其拖放到税务部分的子部分之间，以便清楚地分隔各部分并减少混淆。


7. 展开 **Form Fields** 下拉菜单。
8.  搜索 **Tax Country**，然后将该字段拖放到相应区域。


9.  搜索 **Tax Code**，然后将该字段拖放到对应区域。


10. 保存模板。



### 步骤 4：验证配置是否生效

在 DocBits 中上传新文档并选择正确的文档设置后，您现在应该可以选择在步骤 1 的列表中添加的税码。

<!-- Obsolete illustration retired: Retire obsolete English configured-validation result illustration. Preserve the full verification procedure and technical field/mapping details; no current repeated tax group or successful LN export is claimed. -->

## 多个税码

### **步骤 1：设置值列表**

1.  前往 **设置** -> **文档处理** -> **查找主数据** -> **值列表**。

    <figure><img src="../../../.gitbook/assets/site-extra-list-of-values-zh.png" alt="DocBits 值列表，已隐藏组织自定义列表的名称。"><figcaption><p>DocBits 值列表，已隐藏组织自定义列表的名称。</p></figcaption></figure>
2.  点击 **新的**。

    <figure><img src="../../../.gitbook/assets/taxcodes-2-20261207-zh.png" alt="值列表页面，左侧为现有列表，上方为新的按钮"><figcaption></figcaption></figure>
3.  创建名为 `Tax_Country` 的列表，然后点击 **保存**。

    <figure><img src="../../../.gitbook/assets/taxcodes-3-20261207-zh.png" alt="创建新列表窗口，名称为 Tax_Country，另有子组织字段和保存按钮" width="375"><figcaption></figcaption></figure>

4.  再创建以下三个列表：

    * `Tax_Code_Full`
    * `Tax_Code_Reduced`
    * `Tax_Code_Free`

    <div align="left"><figure><img src="../../../.gitbook/assets/taxcodes-28-20261207-zh.png" alt="创建新列表窗口，名称为 Tax_Code_Full"><figcaption></figcaption></figure> <figure><img src="../../../.gitbook/assets/taxcodes-29-20261207-zh.png" alt="创建新列表窗口，名称为 Tax_Code_Reduced"><figcaption></figcaption></figure> <figure><img src="../../../.gitbook/assets/taxcodes-30-20261207-zh.png" alt="创建新列表窗口，名称为 Tax_Code_Free"><figcaption></figcaption></figure></div>
5.  点击其中一个新建的列表以打开它。然后点击 **添加行** 按钮添加新行。

    <figure><img src="../../../.gitbook/assets/taxcode-4-20261207-zh.png" alt="值列表页面，已选中 Tax Country 列表，右上角为添加行按钮"><figcaption></figcaption></figure>
6.  输入 LN 中相应的所需值，然后点击 **保存** 保存更改。

    * 如果有多个代码，请在相应列表中为每个值添加一行并保存。

    <div align="left"><figure><img src="../../../.gitbook/assets/taxcodes-5-20261207-zh.png" alt="创建值面板，值字段中输入 DE"><figcaption></figcaption></figure> <figure><img src="../../../.gitbook/assets/site-extra-list-value-new-zh.png" alt="新建值的表单，包含子组织、同义词和翻译；未输入或保存数据。语言选项用于该值的翻译。"><figcaption><p>新建值的表单，包含子组织、同义词和翻译；未输入或保存数据。语言选项用于该值的翻译。</p></figcaption></figure></div>

    * **注意：**您可以在 LN 中通过以下路径找到税码：**Common** → **Taxation** → **Master Data** → **Tax Codes** → **Tax Codes by Country**

    <figure><img src="../../../.gitbook/assets/TaxCodes_LN.png" alt="外部 Infor LN 税码配置示例，界面为英文，部分配置说明为德文；保留原始代码和示例值。此图不是中文 DocBits 界面，也不是现行税务规则或推荐配置。"><figcaption><p>外部 Infor LN 税码配置示例，界面为英文，部分配置说明为德文；保留原始代码和示例值。此图不是中文 DocBits 界面，也不是现行税务规则或推荐配置。</p></figcaption></figure>

### **步骤 2：在 DocBits 中添加字段**

1.  前往 **设置** -> **文档处理** -> **文档类型**。

    <figure><img src="../../../.gitbook/assets/site-extra-document-types-zh.png" alt="中文文档类型页面；Standard 和 Extraction 仍为英文。文档类型激活与提取模式属于独立配置。"><figcaption><p>中文文档类型页面；Standard 和 Extraction 仍为英文。文档类型激活与提取模式属于独立配置。</p></figcaption></figure>
2.  在要添加字段的文档类型对应的菜单中选择 **字段**。

    <figure><img src="../../../.gitbook/assets/taxcodes-7-20261207-zh.png" alt="文档类型页面，发票类型的字段链接已高亮"><figcaption></figcaption></figure>
3.  在相应税额字段组（界面中的名称为 **税率及税额**）中，按下表配置六个字段。技术名称和值列表标识必须保持一致：

    <figure><img src="../../../.gitbook/assets/taxcodes-8-20261207-zh.png" alt="发票的字段页面，税率及税额组中的创建字段按钮已高亮"><figcaption></figcaption></figure>



<table data-header-hidden><thead><tr><th width="306"></th><th width="139"></th><th width="119"></th><th></th></tr></thead><tbody><tr><td><strong>名称</strong></td><td><strong>标题</strong></td><td><strong>字段类型</strong></td><td><strong>值</strong></td></tr><tr><td><code>tax_country</code></td><td>税务国家/地区</td><td>Dropdown</td><td>Tax_Country</td></tr><tr><td><code>tax_country_2</code></td><td>税务国家/地区（减免）</td><td>Dropdown</td><td>Tax_Country</td></tr><tr><td><code>tax_country_3</code></td><td>免税国家/地区</td><td>Dropdown</td><td>Tax_Country</td></tr><tr><td><code>tax_code_without_country</code></td><td>税码</td><td>Dropdown</td><td>Tax_Code_Full</td></tr><tr><td><code>tax_code_without_country_2</code></td><td>减免税码</td><td>Dropdown</td><td>Tax_Code_Reduced</td></tr><tr><td><code>tax_code_without_country_3</code></td><td>免税税码</td><td>Dropdown</td><td>Tax_Code_Free</td></tr></tbody></table>

<div><figure><img src="../../../.gitbook/assets/taxcodes-10-20261207-zh.png" alt="文档字段详细信息窗口：tax_country，类型 Dropdown，值列表 Tax_Country"><figcaption></figcaption></figure> <figure><img src="../../../.gitbook/assets/taxcodes-11-20261207-zh.png" alt="文档字段详细信息窗口：tax_country_2，类型 Dropdown，值列表 Tax_Country"><figcaption></figcaption></figure> <figure><img src="../../../.gitbook/assets/taxcodes-12-20261207-zh.png" alt="文档字段详细信息窗口：tax_country_3，类型 Dropdown，值列表 Tax_Country"><figcaption></figcaption></figure></div>

<div><figure><img src="../../../.gitbook/assets/taxcodes-13-20261207-zh.png" alt="文档字段详细信息窗口：tax_code_without_country，类型 Dropdown，值列表 Tax_Code_Full"><figcaption></figcaption></figure> <figure><img src="../../../.gitbook/assets/taxcodes-14-20261207-zh.png" alt="文档字段详细信息窗口：tax_code_without_country_2，类型 Dropdown，值列表 Tax_Code_Reduced"><figcaption></figcaption></figure></div>

4.  保存每个字段后，点击 **保存设置** 应用更改。



### **步骤 3：编辑布局**

1.  前往 **设置** -> **文档处理** -> **文档类型**。

    <figure><img src="../../../.gitbook/assets/site-extra-document-types-zh.png" alt="中文文档类型页面；Standard 和 Extraction 仍为英文。文档类型激活与提取模式属于独立配置。"><figcaption><p>中文文档类型页面；Standard 和 Extraction 仍为英文。文档类型激活与提取模式属于独立配置。</p></figcaption></figure>
2.  打开要编辑的文档类型对应的 **布局** 菜单。

    <figure><img src="../../../.gitbook/assets/taxcodes-19-20261207-zh.png" alt="文档类型页面，发票类型的布局链接已高亮"><figcaption></figcaption></figure>


3.  选择要应用税码的 **Document Origin**。


4.  向下滚动到 **Tax Details** 部分。

    <figure><img src="../../../.gitbook/assets/taxcodes-21-20261207-zh.png" alt="布局构建器中的 Tax Details 组及其字段"><figcaption></figcaption></figure>


5. 展开 **Form Elements** 下拉菜单。
6.  在 **Tax Details** 部分使用 **Sub Group** 工具。将其拖放到现有字段旁边。


7.  要为子组命名，请点击该子组，并在 **Label** 字段中输入所需名称。

    <div> </div>
8.  将与此组对应的字段拖放到 **Sub Group** 字段中。


9. 展开 **Fields** 下拉菜单。
10. 搜索 **Tax**，然后将相应字段（例如 **Tax Country** 和 **Tax Code**）拖放到对应的子组中。


11. 将步骤 5 到 10 重复两次，直到达到以下状态：


12. 保存模板。



### 步骤 4：验证配置是否生效以及结果变化

在 DocBits 中上传新文档并选择正确的文档设置后，您可以选择在步骤 1 中添加的税码，并添加在步骤 3 中配置的多个税码。

* 文档将显示三个不同的部分：分别用于完整税额、减免税额和免税额。
* 点击某个部分中的加号按钮会创建副本，以便按选定的税率添加多笔申报。

<!-- Obsolete illustration retired: Retire obsolete English configured-validation result illustration. Preserve the full verification procedure and technical field/mapping details; no current repeated tax group or successful LN export is claimed. -->

* 点击移除按钮即可删除部分。

<!-- Obsolete illustration retired: Retire obsolete English configured-validation result illustration. Preserve the full verification procedure and technical field/mapping details; no current repeated tax group or successful LN export is claimed. -->

* 根据实际金额公式汇总所有税务分组，并验证总金额与明细是否一致；添加布局分组本身不证明金额已正确汇总。
* 检查总金额校验是否覆盖全部税务分组，并测试一组、多个组、空值及不同税码的情况。
* 如果脚本依赖重复分组中的字段，请确认字段位于正确的布局上下文，并测试脚本对各组的读取与写入；不要仅凭字段可见就认定脚本适用。

### LN 说明：

在此 LN 映射示例中，税行位置由配置的税码／税务国家字段和位置编号关联。实际发送内容取决于导出映射，不能把“只发送位置编号”当作所有导出的通用行为；请检查生成的负载及 LN 中的成本行和税行。

<figure><img src="../../../.gitbook/assets/TaxCodesLN_2.png" alt="外部 Infor LN“Cost Lines by External Invoice”示例，展示成本行、科目、金额和维度。英文表头及示例编号保持原样；不表示已完成本次端到端导出测试。"><figcaption><p>外部 Infor LN“Cost Lines by External Invoice”示例，展示成本行、科目、金额和维度。英文表头及示例编号保持原样；不表示已完成本次端到端导出测试。</p></figcaption></figure>

<figure><img src="../../../.gitbook/assets/TaxCodesLN_3.png" alt="外部 Infor LN“Tax Lines by External Invoice”示例，展示税行位置、税务国家和税码等列。英文界面及德文配置值保留原文；不表示当前税务配置或本次导出验证结果。"><figcaption><p>外部 Infor LN“Tax Lines by External Invoice”示例，展示税行位置、税务国家和税码等列。英文界面及德文配置值保留原文；不表示当前税务配置或本次导出验证结果。</p></figcaption></figure>

#### **导出映射**

要将税行关联到成本行：

1. 将 `TaxLine` 添加到 **InvoiceCostFields** 列表。
2. 按照以下示例添加条目：\
   `ICF_TaxLine = TF_position`

<figure><img src="../../../.gitbook/assets/TaxCodeMulti_10.png" alt="导出映射代码片段：InvoiceCostFields 包含 TaxLine，ICF_TaxLine 映射到 TF_position。技术字段名必须保持原文；请按实际导出配置验证映射。"><figcaption><p>导出映射代码片段：InvoiceCostFields 包含 TaxLine，ICF_TaxLine 映射到 TF_position。技术字段名必须保持原文；请按实际导出配置验证映射。</p></figcaption></figure>

**相关指南** · [Infor LN 集成](README.md) · [导出至 Infor](../README.md)
