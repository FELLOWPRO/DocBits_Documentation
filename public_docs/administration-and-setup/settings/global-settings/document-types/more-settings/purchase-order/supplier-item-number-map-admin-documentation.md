# 供应商物料编号映射

## 概述

**Supplier Item Number Map**（供应商物料编号映射）是一张表，记录您的内部物料编号与供应商对同一产品所使用的物料编号之间的对应关系。DocBits 在采购订单匹配时使用这些对应关系，这样，带有供应商物料编号的发票行就可以与带有您内部物料编号的采购订单行匹配。作为管理员，您可以查看该表并删除错误的对应关系。

## 查找位置

前往 **Settings → Document Processing → Document Types**，在文档类型卡片上选择齿轮图标（**More Settings**），然后滚动到页面末尾、采购订单设置下方的 **Supplier Item Number Map** 卡片。

<figure><img src="../../../../../../.gitbook/assets/doc-type-settings-po-supplier-item-map.png" alt="Supplier Item Number Map 表"><figcaption><p>文档类型设置中的 Supplier Item Number Map。</p></figcaption></figure>

## 表格

| 列 | 含义 |
| --- | --- |
| **Supplier ID** | 供应商的标识符。 |
| **Item Number** | 您的内部物料编号。 |
| **Supplier Item Number** | 供应商对同一产品使用的物料编号。 |
| **Action** | 删除该对应关系（垃圾桶图标）。 |

使用表格上方的搜索字段（**Search by column**）可按供应商 ID、物料编号或供应商物料编号查找条目。

## 删除错误的对应关系

1. 使用搜索字段找到该条目。
2. 点击 **Action** 列中的垃圾桶图标。
3. 确认提示。

该表不能就地编辑。当某个对应关系有误时请将其删除，因为错误的对应关系可能导致行被匹配到错误的物料。供应商更改其物料编号体系后，请检查该表。

{% hint style="warning" %}
删除条目后无法在此表中撤销。确认之前，请核对供应商 ID 和两个物料编号。
{% endhint %}

**相关指南** · [采购订单匹配规则](purchase-order-matching-rules.md) · [明确容差参考侧与采购订单比较方向](../../../../../workflow/workflow-learning-path/tolerances-and-po.md)
