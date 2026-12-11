# 电子发票示例

[使用 KoSIT 规则验证电子发票](../../../../document-processing/e-documents/validation-rules/README.md)

本页面展示电子发票在 DocBits 处理并导出到目标系统后的样子：文档管理系统（IDM）、Infor ERP / SAP 和 Infor M3。下面的每种格式都提供可下载的示例输入文件以及结果的截图。这些截图是来自外部系统的历史示例；其界面语言和布局可能与您的安装不同，而您自己的字段取决于您的导出配置。有关 XRechnung CII 格式的字段映射，请参阅 [XRechnung 概览](../xrechnung/README.md)。

{% embed url="https://youtu.be/li8KjWO18eU" %}
DocBits 电子发票教程：处理 XRechnung 和 ZUGFeRD/Factur-X、验证数据并自动化工作流
{% endembed %}

| 格式 | 语法 | 示例文件 | 导出截图 |
| :--- | :--- | :--- | :--- |
| XRechnung 1.2 | UBL | `Xrechung_1-2_example.xml` | [XRechnung 1.2](xrechnung-1.2.md) |
| XRechnung 2.0 | UBL | `INVOICE_ubl2-0.xml` | [XRechnung 2.0](xrechnung-2.0.md) |
| XRechnung 2.1 | UBL | 无 | 见本页下方 |
| XRechnung 2.2 | UBL | `INVOICE_ubl2-2.xml` | 见本页下方 |
| XRechnung 2.3 | UBL | `INVOICE_ubl2-3.xml` | 见本页下方 |
| XRechnung 3.0 | UBL | `INVOICE_ubl3-0.xml` | 见本页下方 |
| XRechnung 跨行业发票 | CII | `INVOICE_uncefact.xml` | 见本页下方 |
| FacturX | CII（内嵌 XML 的 PDF） | `extended.xml`、`Basic.xml` | 见本页下方 |


## XRechnung 1.2 和 2.0

**XRechnung UBL 1.2** 示例文件：

{% file src="../../../../../../.gitbook/assets/Xrechung_1-2_example.xml" %}

[文件如何导出（1.2）](xrechnung-1.2.md)

**XRechnung UBL 2.0** 示例文件：

{% file src="../../../../../../.gitbook/assets/INVOICE_ubl2-0.xml" %}

[文件如何导出（2.0）](xrechnung-2.0.md)

## XRechnung 2.1

此版本没有可用的示例文件。

**导出到文档管理系统（IDM）：**

<figure><img src="../../../../../../.gitbook/assets/image (174).png" alt="Infor IDM 文档视图，属性选项卡显示发票字段、供应商详细信息以及示例发票的 PDF 预览"><figcaption><p>Infor IDM 文档视图，属性选项卡显示发票字段、供应商详细信息以及示例发票的 PDF 预览</p></figcaption></figure>

**导出到 Infor ERP / SAP：**

<figure><img src="../../../../../../.gitbook/assets/image2-1.png" alt="Infor 已接收采购发票表单，显示示例发票的常规数据、日期、金额以及税行选项卡"><figcaption><p>Infor 已接收采购发票表单，显示示例发票的常规数据、日期、金额以及税行选项卡</p></figcaption></figure>

**导出到 Infor M3：**

<figure><img src="../../../../../../.gitbook/assets/image (172).png" alt="APS450 供应商发票列表，显示已导出的示例发票，金额为 1514,87 EUR"><figcaption><p>APS450 供应商发票列表，显示已导出的示例发票，金额为 1514,87 EUR</p></figcaption></figure>


## XRechnung 2.2

示例文件：

{% file src="../../../../../../.gitbook/assets/INVOICE_ubl2-2.xml" %}

**导出到文档管理系统（IDM）：**

<figure><img src="../../../../../../.gitbook/assets/image (161).png" alt="已导出发票的 Infor IDM 文档视图，带有 PDF 预览以及显示发票号、日期和合计的属性选项卡"><figcaption><p>已导出发票的 Infor IDM 文档视图，带有 PDF 预览以及显示发票号、日期和合计的属性选项卡</p></figcaption></figure>

**导出到 Infor ERP / SAP：**

<figure><img src="../../../../../../.gitbook/assets/image2-2.png" alt="Infor ERP / SAP 已接收采购发票，显示发票数据、金额以及“按外部发票的税行”选项卡"><figcaption><p>Infor ERP / SAP 已接收采购发票，显示发票数据、金额以及“按外部发票的税行”选项卡</p></figcaption></figure>

**导出到 Infor M3：**

<figure><img src="../../../../../../.gitbook/assets/image (178).png" alt="Infor M3 供应商发票列表行，显示示例供应商，金额为 357,00 EUR"><figcaption><p>Infor M3 供应商发票列表行，显示示例供应商，金额为 357,00 EUR</p></figcaption></figure>


## XRechnung 2.3

示例文件：

{% file src="../../../../../../.gitbook/assets/INVOICE_ubl2-3.xml" %}

**导出到文档管理系统（IDM）：**

<figure><img src="../../../../../../.gitbook/assets/image (176).png" alt="IDM 文档，属性选项卡显示发票号、日期、采购订单、净额、税额和总额以及示例供应商，旁边是发票预览"><figcaption><p>IDM 文档，属性选项卡显示发票号、日期、采购订单、净额、税额和总额以及示例供应商，旁边是发票预览</p></figcaption></figure>

**导出到 Infor ERP / SAP：**

<figure><img src="../../../../../../.gitbook/assets/image2-3.png" alt="Infor ERP / SAP 已接收采购发票，显示发票数据、日期、8.980,00 EUR 的金额以及税码 004 的税行"><figcaption><p>Infor ERP / SAP 已接收采购发票，显示发票数据、日期、8.980,00 EUR 的金额以及税码 004 的税行</p></figcaption></figure>

**导出到 Infor M3：**

<figure><img src="../../../../../../.gitbook/assets/image (179).png" alt="Infor M3 供应商发票列表行，显示来自示例供应商的示例发票，金额 10686,20 EUR，类型 20-供应商发票"><figcaption><p>Infor M3 供应商发票列表行，显示来自示例供应商的示例发票，金额 10686,20 EUR，类型 20-供应商发票</p></figcaption></figure>


## XRechnung 3.0

示例文件：

{% file src="../../../../../../.gitbook/assets/INVOICE_ubl3-0.xml" %}

**导出到文档管理系统（IDM）：**

<figure><img src="../../../../../../.gitbook/assets/image (175).png" alt="IDM 文档视图，显示渲染后的发票 PDF 以及显示发票号、日期、金额和币种的属性选项卡"><figcaption><p>IDM 文档视图，显示渲染后的发票 PDF 以及显示发票号、日期、金额和币种的属性选项卡</p></figcaption></figure>

**导出到 Infor ERP / SAP：**

<figure><img src="../../../../../../.gitbook/assets/image (186).png" alt="Infor ERP / SAP 已接收采购发票，显示发票数据、金额以及德国的税行"><figcaption><p>Infor ERP / SAP 已接收采购发票，显示发票数据、金额以及德国的税行</p></figcaption></figure>

**导出到 Infor M3：**

<figure><img src="../../../../../../.gitbook/assets/image (162).png" alt="Infor M3 供应商发票列表行，显示供应商发票号、收款人、供应商名称、欧元金额和日期"><figcaption><p>Infor M3 供应商发票列表行，显示供应商发票号、收款人、供应商名称、欧元金额和日期</p></figcaption></figure>


## XRechnung 跨行业发票

示例文件：

{% file src="../../../../../../.gitbook/assets/INVOICE_uncefact.xml" %}

**导出到文档管理系统（IDM）：**

<figure><img src="../../../../../../.gitbook/assets/image (155).png" alt="示例发票的 Infor 文档属性，显示 DocBits 提取的值"><figcaption><p>示例发票的 Infor 文档属性，显示 DocBits 提取的值</p></figcaption></figure>

**导出到 Infor ERP / SAP：**

<figure><img src="../../../../../../.gitbook/assets/image (156).png" alt="Infor ERP / SAP 已接收采购发票，显示发票数据、金额和税行"><figcaption><p>Infor ERP / SAP 已接收采购发票，显示发票数据、金额和税行</p></figcaption></figure>

**导出到 Infor M3：**

<figure><img src="../../../../../../.gitbook/assets/image (157).png" alt="Infor 表格行，显示示例发票的供应商，包含金额、供应商名称和关联 ID"><figcaption><p>Infor 表格行，显示示例发票的供应商，包含金额、供应商名称和关联 ID</p></figcaption></figure>


## FacturX

示例文件：扩展（Extended）和基础（Basic）配置文件。

{% file src="../../../../../../.gitbook/assets/extended.xml" %}

{% file src="../../../../../../.gitbook/assets/Basic.xml" %}

### 扩展（Extended）

**导出到文档管理系统（IDM）：**

<figure><img src="../../../../../../.gitbook/assets/facturx_extended_idm_export.png" alt="FacturX 扩展版 IDM 导出"><figcaption><p>FacturX 扩展版 IDM 导出</p></figcaption></figure>

**导出到 Infor ERP / SAP：**

<figure><img src="../../../../../../.gitbook/assets/facturx_extended_infor_ln_export.png" alt="FacturX 扩展版 Infor ERP / SAP 导出"><figcaption><p>FacturX 扩展版 Infor ERP / SAP 导出</p></figcaption></figure>

**导出到 Infor M3：**

<figure><img src="../../../../../../.gitbook/assets/facturx_extended_infor_m3_export.png" alt="FacturX 扩展版 Infor M3 导出"><figcaption><p>FacturX 扩展版 Infor M3 导出</p></figcaption></figure>


### 基础（Basic）

**导出到文档管理系统（IDM）：**

<figure><img src="../../../../../../.gitbook/assets/facturx_basic_idm_export.png" alt="FacturX 基础版 IDM 导出"><figcaption><p>FacturX 基础版 IDM 导出</p></figcaption></figure>

**导出到 Infor ERP / SAP：**

<figure><img src="../../../../../../.gitbook/assets/facturx_basic_infor_ln_export.png" alt="FacturX 基础版 Infor ERP / SAP 导出"><figcaption><p>FacturX 基础版 Infor ERP / SAP 导出</p></figcaption></figure>

**导出到 Infor M3：**

<figure><img src="../../../../../../.gitbook/assets/facturx_basic_infor_m3_export.png" alt="FacturX 基础版 Infor M3 导出"><figcaption><p>FacturX 基础版 Infor M3 导出</p></figcaption></figure>
