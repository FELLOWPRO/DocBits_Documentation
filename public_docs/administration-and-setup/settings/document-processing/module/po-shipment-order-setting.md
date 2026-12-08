# PO 发运订单设置

## **概述**

**PO Shipment Order（采购订单发运订单）**部分会显示已匹配采购订单行项目的交付和开票状态明细。它在采购订单分批交付和开票时很有帮助：您可以按行项目查看已发运多少、已开票多少，以及还有多少未开票。启用此功能后，该部分会显示在**采购订单匹配**界面中。

## **如何启用**

启用此功能：

1. 前往**设置** → **模块** → **Order & Finance**（侧边栏分组**文档处理**）。只有管理员可以打开此页面。
2. 打开 **Purchase Order** 卡片（*PO Matching & Validation*）；进入页面时它处于展开状态。
3. 启用 **PO Shipment Order** 开关。它会立即保存，并适用于整个组织。

    <div align="left"><figure><img src="../../../../.gitbook/assets/po-shipment-order-module-setting-zh.png" alt="设置 → 文档处理 → 模块中带有 PO Shipment Order 开关的 Purchase Order 部分" width="563"><figcaption><p>设置 → 文档处理 → 模块 → Purchase Order</p></figcaption></figure></div>

该开关只会在采购订单匹配界面中添加 **PO Shipment Order** 面板；它不会更改任何数据，对导出也没有影响。该面板需要来自您 ERP 的交付数据，没有这些数据时面板保持为空。同一卡片上还有两个独立于它工作的相关开关：**PO dashboard** 会在左侧菜单中添加采购订单仪表板，**Shipment Order Dashboard** 会在左侧菜单中添加发货订单仪表板。

## **显示位置**

启用后，**PO Shipment Order**部分会显示在采购订单匹配界面中。

<figure><img src="../../../../.gitbook/assets/PO-Shipment-Order-1.jpg" alt="采购订单发运订单表，显示已发运、已开票和未结数量、76% 的进度条以及交货日期"><figcaption><p>采购订单匹配界面中的采购订单发运订单表。</p></figcaption></figure>

### **PO Shipment Order – 字段说明**

* **Item ID**\
  标识采购订单中的特定行项目。
* **Delivery Number**\
  发运或交付的参考编号。
* **Shipped Quantity**\
  已交付或接收的数量。
* **Invoiced Quantity**\
  已开票的数量。
* **Invoice Open Quantity**（发票未结数量）\
  仍待开票的数量（计算方式为 _Shipped Quantity – Invoiced Quantity_）。
* **Progress Bar and Percentage**（进度条和百分比）
  * 显示已与发票匹配的发运数量。
  * 新建采购订单的进度从 0% 开始。
  * 随着多张发票的处理，进度会累计更新。
  * 反映已开票数量相对于发运数量的总体进度。
* **Promised Delivery Date**（承诺交货日期）\
  该采购订单行项目的预计交付日期。
*   **Late Indicator**

    根据**Promised Delivery Date**（承诺交货日期）显示交付逾期的天数。
