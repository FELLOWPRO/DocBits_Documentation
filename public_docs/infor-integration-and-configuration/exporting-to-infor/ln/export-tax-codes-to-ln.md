# 将税码导出到 LN

## **概述：**

\
本指南将引导您完成设置流程，确保税码从 DocBits 正确导出到 LN。

## **单个税码**

### **步骤 1：设置值列表**

1.  前往 **Settings** -> **Document Processing** -> **List of Values**。

    <figure><img src="../../../.gitbook/assets/site-extra-list-of-values-en.png" alt="Value lists in DocBits; organization-specific list names are hidden."><figcaption><p>DocBits 中的值列表；组织特定的列表名称已隐藏。</p></figcaption></figure>
2.  点击 **New**。

    <figure><img src="../../../.gitbook/assets/taxcodes-2-20261207.png" alt="List of Values settings page with existing lists and the New button highlighted"><figcaption></figcaption></figure>
3.  创建名为 `Tax_Country` 的列表，然后点击 **Save**。

    <figure><img src="../../../.gitbook/assets/taxcodes-3-20261207.png" alt="Create New list dialog with the name Tax_Country entered and the Save button highlighted" width="375"><figcaption></figcaption></figure>
4.  另外创建以下三个列表：

    * `Tax_Code_Full`
    * `Tax_Code_Reduced`
    * `Tax_Code_Free`

    <div align="left"><figure><img src="../../../.gitbook/assets/taxcodes-28-20261207.png" alt="Create New list dialog with the name Tax_Code_Full entered and the Save button highlighted"><figcaption></figcaption></figure> <figure><img src="../../../.gitbook/assets/taxcodes-29-20261207.png" alt="Create New list dialog with the name Tax_Code_Reduced entered and the Save button highlighted"><figcaption></figcaption></figure> <figure><img src="../../../.gitbook/assets/taxcodes-30-20261207.png" alt="Create New list dialog with the name Tax_Code_Free entered and the Save button highlighted"><figcaption></figcaption></figure></div>
5.  点击其中一个新建的列表以将其打开。然后按 **Add Row** 按钮添加新行。

    <figure><img src="../../../.gitbook/assets/taxcode-4-20261207.png" alt="List of Values page with the Tax Country list selected and the Add Row button at the top right"><figcaption></figcaption></figure>
6.  输入 **LN** 中对应的所需值，然后按 **Save** 保存更改。

    * 如果有多个值，请为每个附加值再次点击 **Add Row**。

    <div align="left"><figure><img src="../../../.gitbook/assets/taxcodes-5-20261207.png" alt="Create values panel with the value DE entered in the Value field"><figcaption></figcaption></figure> <figure><img src="../../../.gitbook/assets/site-extra-list-value-new-en.png" alt="New-value form: suborganization, synonyms and translations. No value was entered or saved; the language choice concerns the value translation."><figcaption><p>新建值表单：子组织、同义词和翻译。未输入或保存任何值；语言选择涉及该值的翻译。</p></figcaption></figure></div>

    * **NOTE:** 您可以在 LN 中的以下路径找到税码：**Common** → **Taxation** → **Master Data** → **Tax Codes** → **Tax Codes by Country**

    <figure><img src="../../../.gitbook/assets/TaxCodes_LN.png" alt="LN Tax Codes by Country screen for country AT listing tax codes such as 000, 001 and 002"><figcaption></figcaption></figure>

### **步骤 2：在 DocBits 中添加字段**

1.  前往 **Settings** -> **Document Processing** -> **Document Types**。

    <figure><img src="../../../.gitbook/assets/site-extra-document-types-en.png" alt="Document types: select the fields for the relevant type. No switches were changed."><figcaption><p>文档类型：为相关类型选择字段。未更改任何开关。</p></figcaption></figure>
2.  在您希望添加字段的文档类型处，选择对应的 **Fields** 菜单。

    <figure><img src="../../../.gitbook/assets/taxcodes-7-20261207.png" alt="Document Types page with the Fields link of the Invoice type highlighted"><figcaption></figcaption></figure>
3.  在 **Tax Rates & Amounts** 下，按如下方式创建六个新字段：

    <figure><img src="../../../.gitbook/assets/taxcodes-8-20261207.png" alt="Fields page of the Invoice type with the Create field button highlighted in the Tax Rates &amp; Amounts group"><figcaption></figcaption></figure>

<table data-header-hidden><thead><tr><th width="306"></th><th width="139"></th><th width="119"></th><th></th></tr></thead><tbody><tr><td><strong>Name</strong></td><td><strong>Title</strong></td><td><strong>Field Type</strong></td><td><strong>List of Values</strong></td></tr><tr><td><code>tax_country</code></td><td>Tax Country</td><td>Dropdown</td><td>Tax_Country</td></tr><tr><td><code>tax_country_2</code></td><td>Tax Country Reduced</td><td>Dropdown</td><td>Tax_Country</td></tr><tr><td><code>tax_country_3</code></td><td>Tax Country Free</td><td>Dropdown</td><td>Tax_Country</td></tr><tr><td><code>tax_code_without_country</code></td><td>Tax Code</td><td>Dropdown</td><td>Tax_Code_Full</td></tr><tr><td><code>tax_code_without_country_2</code></td><td>Tax Code Reduced</td><td>Dropdown</td><td>Tax_Code_Reduced</td></tr><tr><td><code>tax_code_without_country_3</code></td><td>Tax Code Free</td><td>Dropdown</td><td>Tax_Code_Free</td></tr></tbody></table>

<div><figure><img src="../../../.gitbook/assets/taxcodes-10-20261207.png" alt="Document field details dialog for tax_country, a Dropdown field using the Tax_Country list"><figcaption></figcaption></figure> <figure><img src="../../../.gitbook/assets/taxcodes-11-20261207.png" alt="Document field details dialog for tax_country_2, a Dropdown field using the Tax_Country list"><figcaption></figcaption></figure> <figure><img src="../../../.gitbook/assets/taxcodes-12-20261207.png" alt="Document field details dialog for tax_country_3, a Dropdown field using the Tax_Country list"><figcaption></figcaption></figure></div>

<div><figure><img src="../../../.gitbook/assets/taxcodes-13-20261207.png" alt="Document field details dialog for tax_code_without_country, a Dropdown using the Tax_Code_Full list"><figcaption></figcaption></figure> <figure><img src="../../../.gitbook/assets/taxcodes-14-20261207.png" alt="Document field details dialog for tax_code_without_country_2, a Dropdown using the Tax_Code_Reduced list"><figcaption></figcaption></figure> <figure><img src="../../../.gitbook/assets/TaxCodes_15 (1).png" alt="Document field details dialog for tax_code_without_country_3, a Dropdown using the Tax_Code_Free list"><figcaption></figcaption></figure></div>

4.  保存每个字段后，点击 **Save Settings** 应用更改。

    <figure><img src="../../../.gitbook/assets/TaxCodes_20 (2).png" alt="Fields page listing the six new tax country and tax code fields with Save Settings highlighted"><figcaption></figcaption></figure>

### **步骤 3：编辑布局**

1.  前往 **Settings** -> **Document Processing** -> **Document Types**。

    <figure><img src="../../../.gitbook/assets/site-extra-document-types-en.png" alt="Document types: select the fields for the relevant type. No switches were changed."><figcaption><p>文档类型：为相关类型选择字段。未更改任何开关。</p></figcaption></figure>
2.  打开要编辑的文档类型的 **Layouts** 菜单。

    <figure><img src="../../../.gitbook/assets/taxcodes-19-20261207.png" alt="Document Types page with the Layouts link of the Invoice type highlighted"><figcaption></figcaption></figure>
3.  选择要应用税码的相应 **Document Origin**

    <figure><img src="../../../.gitbook/assets/TaxCodes_26.png" alt="Layout Builder with the document origin dropdown open, listing Default, Deutsch, United States and other origins"><figcaption></figcaption></figure>
4.  向下滚动到 **Tax Details** 部分。

    <figure><img src="../../../.gitbook/assets/taxcodes-21-20261207.png" alt="Layout Builder showing the Tax Details group with net amount, tax amount and tax rate fields"><figcaption></figcaption></figure>
5. 展开 **Form Elements** 下拉菜单。
6.  在 **Tax Details** 部分中，使用 **Horizontal Separator Tool**。将其拖放到税务部分内的各子部分之间，以便清楚地将它们分隔开并减少混淆。

    <figure><img src="../../../.gitbook/assets/TaxCodes_22 (1).png" alt="Layout Builder with the Horizontal Separator form element being dragged between the Tax Details sub-sections"><figcaption></figcaption></figure>
7. 展开 **Form Fields** 下拉菜单。
8.  搜索 **Tax Country**，并将该字段拖放到其对应的区域。

    <figure><img src="../../../.gitbook/assets/TaxCodes_23 (2).png" alt="Layout Builder with the Tax Country, Tax Country Reduced and Tax Country Free fields dragged into the Tax Details group"><figcaption></figcaption></figure>
9.  搜索 **Tax Code**，并将该字段拖放到相应区域。

    <figure><img src="../../../.gitbook/assets/TaxCodes_24 (1).png" alt="Layout Builder with the Tax Code, Tax Code Reduced and Tax Code Free fields dragged into the Tax Details group"><figcaption></figcaption></figure>
10. 保存模板。

    <figure><img src="../../../.gitbook/assets/TaxCodes_25.png" alt="Layout Builder with Tax Country and Tax Code fields placed in each section and the Save button highlighted"><figcaption></figcaption></figure>

### 步骤 4：验证一切正常

在选择了正确的文档设置的情况下将新文档上传到 DocBits 后，您现在应能选择在步骤 1 中添加到列表的税码。

<figure><img src="../../../.gitbook/assets/TaxCodes_31.png" alt="Field Validation screen with the Tax Code dropdown open, showing the values 510 and 800"><figcaption></figcaption></figure>

## 多个税码

### **步骤 1：设置值列表**

1.  前往 **Settings** -> **Document Processing** -> **List of Values**。

    <figure><img src="../../../.gitbook/assets/site-extra-list-of-values-en.png" alt="Value lists in DocBits; organization-specific list names are hidden."><figcaption><p>DocBits 中的值列表；组织特定的列表名称已隐藏。</p></figcaption></figure>
2.  点击 **New**。

    <figure><img src="../../../.gitbook/assets/taxcodes-2-20261207.png" alt="List of Values settings page with existing lists and the New button highlighted"><figcaption></figcaption></figure>
3.  创建名为 `Tax_Country` 的列表，然后点击 **Save**。

    <figure><img src="../../../.gitbook/assets/taxcodes-3-20261207.png" alt="Create New list dialog with the name Tax_Country entered and the Save button highlighted" width="375"><figcaption></figcaption></figure>
4.  另外创建以下三个列表：

    * `Tax_Code_Full`
    * `Tax_Code_Reduced`
    * `Tax_Code_Free`

    <div align="left"><figure><img src="../../../.gitbook/assets/taxcodes-28-20261207.png" alt="Create New list dialog with the name Tax_Code_Full entered and the Save button highlighted"><figcaption></figcaption></figure> <figure><img src="../../../.gitbook/assets/taxcodes-29-20261207.png" alt="Create New list dialog with the name Tax_Code_Reduced entered and the Save button highlighted"><figcaption></figcaption></figure> <figure><img src="../../../.gitbook/assets/taxcodes-30-20261207.png" alt="Create New list dialog with the name Tax_Code_Free entered and the Save button highlighted"><figcaption></figcaption></figure></div>
5.  点击其中一个新建的列表以将其打开。然后按 **Add Row** 按钮添加新行。

    <figure><img src="../../../.gitbook/assets/taxcode-4-20261207.png" alt="List of Values page with the Tax Country list selected and the Add Row button at the top right"><figcaption></figcaption></figure>
6.  输入 **LN** 中对应的所需值，然后按 **Save** 保存更改。

    * 如果有多个值，请为每个附加值再次点击 **Add Row**。

    <div align="left"><figure><img src="../../../.gitbook/assets/taxcodes-5-20261207.png" alt="Create values panel with the value DE entered in the Value field"><figcaption></figcaption></figure> <figure><img src="../../../.gitbook/assets/site-extra-list-value-new-en.png" alt="New-value form: suborganization, synonyms and translations. No value was entered or saved; the language choice concerns the value translation."><figcaption><p>新建值表单：子组织、同义词和翻译。未输入或保存任何值；语言选择涉及该值的翻译。</p></figcaption></figure></div>

    * **NOTE:** 您可以在 LN 中的以下路径找到税码：**Common** → **Taxation** → **Master Data** → **Tax Codes** → **Tax Codes by Country**

    <figure><img src="../../../.gitbook/assets/TaxCodes_LN.png" alt="LN Tax Codes by Country screen for country AT listing tax codes such as 000, 001 and 002"><figcaption></figcaption></figure>

### **步骤 2：在 DocBits 中添加字段**

1.  前往 **Settings** -> **Document Processing** -> **Document Types**。

    <figure><img src="../../../.gitbook/assets/site-extra-document-types-en.png" alt="Document types: select the fields for the relevant type. No switches were changed."><figcaption><p>文档类型：为相关类型选择字段。未更改任何开关。</p></figcaption></figure>
2.  在您希望添加字段的文档类型处，选择对应的 **Fields** 菜单。

    <figure><img src="../../../.gitbook/assets/taxcodes-7-20261207.png" alt="Document Types page with the Fields link of the Invoice type highlighted"><figcaption></figcaption></figure>
3.  在 **Tax Rates & Amounts** 下，按如下方式创建六个新字段：

    <figure><img src="../../../.gitbook/assets/taxcodes-8-20261207.png" alt="Fields page of the Invoice type with the Create field button highlighted in the Tax Rates &amp; Amounts group"><figcaption></figcaption></figure>

<table data-header-hidden><thead><tr><th width="306"></th><th width="139"></th><th width="119"></th><th></th></tr></thead><tbody><tr><td><strong>Name</strong></td><td><strong>Title</strong></td><td><strong>Field Type</strong></td><td><strong>Value</strong></td></tr><tr><td><code>tax_country</code></td><td>Tax Country</td><td>Dropdown</td><td>Tax_Country</td></tr><tr><td><code>tax_country_2</code></td><td>Tax Country Reduced</td><td>Dropdown</td><td>Tax_Country</td></tr><tr><td><code>tax_country_3</code></td><td>Tax Country Free</td><td>Dropdown</td><td>Tax_Country</td></tr><tr><td><code>tax_code_without_country</code></td><td>Tax Code</td><td>Dropdown</td><td>Tax_Code_Full</td></tr><tr><td><code>tax_code_without_country_2</code></td><td>Tax Code Reduced</td><td>Dropdown</td><td>Tax_Code_Reduced</td></tr><tr><td><code>tax_code_without_country_3</code></td><td>Tax Code Free</td><td>Dropdown</td><td>Tax_Code_Free</td></tr></tbody></table>

<div><figure><img src="../../../.gitbook/assets/taxcodes-10-20261207.png" alt="Document field details dialog for tax_country, a Dropdown field using the Tax_Country list"><figcaption></figcaption></figure> <figure><img src="../../../.gitbook/assets/taxcodes-11-20261207.png" alt="Document field details dialog for tax_country_2, a Dropdown field using the Tax_Country list"><figcaption></figcaption></figure> <figure><img src="../../../.gitbook/assets/taxcodes-12-20261207.png" alt="Document field details dialog for tax_country_3, a Dropdown field using the Tax_Country list"><figcaption></figcaption></figure></div>

<div><figure><img src="../../../.gitbook/assets/taxcodes-13-20261207.png" alt="Document field details dialog for tax_code_without_country, a Dropdown using the Tax_Code_Full list"><figcaption></figcaption></figure> <figure><img src="../../../.gitbook/assets/taxcodes-14-20261207.png" alt="Document field details dialog for tax_code_without_country_2, a Dropdown using the Tax_Code_Reduced list"><figcaption></figcaption></figure> <figure><img src="../../../.gitbook/assets/TaxCodes_15 (1).png" alt="Document field details dialog for tax_code_without_country_3, a Dropdown using the Tax_Code_Free list"><figcaption></figcaption></figure></div>

4.  保存每个字段后，点击 **Save Settings** 应用更改。

    <figure><img src="../../../.gitbook/assets/TaxCodes_20 (2).png" alt="Fields page listing the six new tax country and tax code fields with Save Settings highlighted"><figcaption></figcaption></figure>

### **步骤 3：编辑布局**

1.  前往 **Settings** -> **Document Processing** -> **Document Types**。

    <figure><img src="../../../.gitbook/assets/site-extra-document-types-en.png" alt="Document types: select the fields for the relevant type. No switches were changed."><figcaption><p>文档类型：为相关类型选择字段。未更改任何开关。</p></figcaption></figure>
2.  打开要编辑的文档类型的 **Layouts** 菜单。

    <figure><img src="../../../.gitbook/assets/taxcodes-19-20261207.png" alt="Document Types page with the Layouts link of the Invoice type highlighted"><figcaption></figcaption></figure>
3.  选择要应用税码的相应 **Document Origin**

    <figure><img src="../../../.gitbook/assets/TaxCodes_26.png" alt="Layout Builder with the document origin dropdown open, listing Default, Deutsch, United States and other origins"><figcaption></figcaption></figure>
4.  向下滚动到 **Tax Details** 部分。

    <figure><img src="../../../.gitbook/assets/taxcodes-21-20261207.png" alt="Layout Builder showing the Tax Details group with net amount, tax amount and tax rate fields"><figcaption></figcaption></figure>
5. 展开 **Form Elements** 下拉菜单。
6.  在 Tax Details 部分中使用 **Sub Group** 工具。将其拖放到现有字段旁边

    <figure><img src="../../../.gitbook/assets/TaxCodesMulti_1.png" alt="Layout Builder with the Sub Group form element being dragged into the Tax Details group"><figcaption></figcaption></figure>
7.  要为子组命名，请点击该子组，并在 **Label** 字段中输入所需的名称。

    <div><figure><img src="../../../.gitbook/assets/TaxCodesMulti_2.png" alt="Layout Builder showing an empty Sub Group inside the Tax Details group"><figcaption></figcaption></figure> <figure><img src="../../../.gitbook/assets/TaxCodesMulti_3.png" alt="Layout Builder properties panel with the Label field of the sub group highlighted"><figcaption></figcaption></figure></div>
8.  将该组对应的字段拖放到 **Sub Group** 字段中。

    <figure><img src="../../../.gitbook/assets/TaxCodeMulti_4.png" alt="Layout Builder with the tax fields being dragged into the sub group named RATE 1"><figcaption></figcaption></figure>
9. 展开 **Fields** 下拉菜单。
10. 搜索 **Tax**，并将相应的字段（例如 **Tax Country** 和 **Tax Code**）拖放到对应的子组中。

    <figure><img src="../../../.gitbook/assets/TaxCodeMulti_5.png" alt="Layout Builder with the Tax Country and Tax Code fields being dragged into the RATE 1 sub group"><figcaption></figcaption></figure>
11. 重复步骤 5 至 10 共 2 次，以达到以下状态：

    <figure><img src="../../../.gitbook/assets/TaxCodeMulti_6.png" alt="Layout Builder with the RATE 1, REDUCED RATE and FREE RATE sub groups, each with tax country and tax code fields"><figcaption></figcaption></figure>
12. 保存模板。

    <figure><img src="../../../.gitbook/assets/TaxCodeMulti_7.png" alt="Layout Builder with the three tax rate sub groups complete and the Save button highlighted"><figcaption></figcaption></figure>

### 步骤 4：验证一切正常及由此产生的更改

在选择了正确的文档设置的情况下将新文档上传到 DocBits 后，您将能够选择在步骤 1 中添加的税码，并添加在步骤 3 中配置的多个税码。

* 文档将以三个不同的部分开始：一个用于全额税额，一个用于减免税额，一个用于免税税额。
* 点击某部分内的加号按钮将创建一个副本，从而允许按所选税率进行多次提交。

<figure><img src="../../../.gitbook/assets/TaxCodeMulti_8.png" alt="Field Validation screen with the VAT &amp; Amounts rate sections and the plus button to duplicate RATE 1 highlighted"><figcaption></figcaption></figure>

* 可以通过点击删除按钮来删除部分。

<figure><img src="../../../.gitbook/assets/TaxCodeMulti_9.png" alt="Field Validation screen with a duplicated RATE 2 section and its minus button highlighted for removal"><figcaption></figcaption></figure>

* 总金额将作为所有部分的总和进行计算
* 总金额的校验将基于所有税务部分进行修改
* 只有在视图中添加了字段之后，才能为新部分应用脚本。

### LN 注意事项：

在 **LN** 中，USt Position 将根据 Tax Code/Tax Country 下拉菜单中的位置编号进行填写。只有位置编号会被发送到导出。

<figure><img src="../../../.gitbook/assets/TaxCodesLN_2.png" alt="LN Cost Lines by External Invoice table showing one cost line with ledger account and amount"><figcaption></figcaption></figure>

<figure><img src="../../../.gitbook/assets/TaxCodesLN_3.png" alt="LN Tax Lines by External Invoice table showing tax line 1 with country DEU, tax code 500 and tax amounts"><figcaption></figcaption></figure>

#### **导出映射**

要将税务行与成本行关联起来：

1. 将 `TaxLine` 添加到 **InvoiceCostFields** 列表。
2. 按照以下示例添加以下条目：\
   `ICF_TaxLine = TF_position`

<figure><img src="../../../.gitbook/assets/TaxCodeMulti_10.png" alt="Export mapping configuration with TaxLine added to InvoiceCostFields and the entry ICF_TaxLine=TF_position highlighted"><figcaption></figcaption></figure>

**相关指南** · [Infor LN 集成](README.md) · [导出到 INFOR](../README.md)
