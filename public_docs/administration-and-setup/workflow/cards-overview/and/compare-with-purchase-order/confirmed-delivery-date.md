# 确认交货日期

<figure><img src="../../../../../.gitbook/assets/workflow_card_condition_confirmed_delivery_accepted_date_in_calendar_master_data_v2.png" alt="Workflow card Compare with Purchase Order: Confirmed delivery date Operator accepted delivery date in master data lookup table Master Data Table, version 2" width="634"><figcaption><p>版本 2</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/workflow_card_condition_confirmed_delivery_accepted_date_in_calendar_master_data_v3.png" alt="Workflow card Compare with Purchase Order: Delivery Date Type delivery date Operator accepted delivery date in master data lookup table Master Data Table, version 3" width="634"><figcaption><p>版本 3</p></figcaption></figure>

## **目的**

此卡片将发票或送货单上的确认交货日期与主数据查找表中的已接受交货日期进行比较。

## **卡片的组成部分**

1. **Operator**
   * **Description:** 定义将确认交货日期与已接受交货日期进行比较的条件。
   * **Options:**
     * **Is:** 确认交货日期与主数据中的已接受交货日期一致。
     * **Is Not:** 确保交货日期与主数据中的已接受交货日期不一致。
2. **Master Data Table Lookup**
   * **Description:** 指定包含用于比较的已接受交货日期的参考表。
   * **Detail:** 该表由 **Master Data Table** 参数定义，可能包含其他元数据，例如订单号或交付区域。

## **功能**

* **Date Comparison:** 系统将发票或送货单上的确认交货日期与指定主数据查找表中的已接受交货日期进行比较。
* **Action Execution:** 根据比较结果，卡片可以触发后续操作，例如通知。

## **设置与配置**

* 要配置此卡片，用户在文档中选择表示确认交货日期的字段，并指定包含已接受交货日期的主数据查找表。然后选择一个运算符来定义两个日期的比较方式（例如 **Is** 或 **Is Not**）。

## **示例场景**

* 一张发票列出的确认交货日期为六月 10 日，而主数据查找表指定已接受交货日期为六月 15 日。使用 **Is Not** 运算符时，卡片会将差异标记出来以供审核，让物流团队调查原因并相应调整计划。

**相关指南** · [明确容差和 PO 参考方向](../../../workflow-learning-path/tolerances-and-po.md) · [PO Matching 卡片 - 完整指南](../../po-matching-complete-guide.md)
