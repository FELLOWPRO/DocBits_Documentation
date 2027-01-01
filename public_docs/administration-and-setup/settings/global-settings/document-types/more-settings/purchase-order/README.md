# 采购订单

在 **采购订单** 部分，可以为每种文档类型分别设置 DocBits 如何将文档与采购订单匹配。

例如，要查找发票的设置：

1. 打开 **设置 → 文档类型**。
2. 在 **发票** 卡片右上角，点击 **更多设置** 齿轮图标。
3. 展开 **采购订单**，查看匹配与验证选项。

<figure><img src="../../../../../../.gitbook/assets/doc-type-invoice-0101-zh.png" alt="“发票”卡片右上角的“更多设置”齿轮图标" width="800"><figcaption><p>点击齿轮图标，打开该文档类型的设置。</p></figcaption></figure>

<figure><img src="../../../../../../.gitbook/assets/doc-type-po-0101-zh.png" alt="已折叠的“采购订单”部分，下方显示“采购订单匹配与验证”" width="800"><figcaption><p>点击“采购订单”即可查看匹配选项。</p></figcaption></figure>

先从匹配规则和容差入手，然后调整匹配与导出相关的行为：

* [采购订单匹配规则](purchase-order-matching-rules.md) 和 [采购订单容差设置 / 其他采购订单容差](purchase-order-tolerance-settings-additional-purchase-order-tolerance.md) 定义如何比较发票行和采购订单行。
* [自动匹配和导出选项](auto-match-and-export-options.md)、[导出未匹配的采购订单行](export-not-matched-po-lines.md) 和 [备用导出](alternate-export.md) 说明匹配之后会发生什么。
* [以基本计量单位导出数量](export-quantity-in-base-unit-of-measure.md) 将导出的数量和单价换算为基本计量单位，用于 Infor ERP / SAP 导出。
* [布局构建器中的采购订单表](po-table-in-layout-builder.md)、[已消耗采购订单行状态](consumed-po-line-status.md) 和 [计算采购订单单价](calculate-po-unit-price.md) 改变用户在匹配视图中看到的内容。
* [PO 更新自动检查](auto-check-for-po-updates.md)、[采购订单禁用状态](purchase-order-disable-statuses.md) 和 [更新文档采购订单状态](update-document-purchase-order-status.md) 控制采购订单数据和状态如何保持最新。
* [供应商物料编号映射 - 管理员文档](supplier-item-number-map-admin-documentation.md) 和通用的 [采购订单](purchase-order.md) 页面提供更多背景。

设置可能影响生产文档。请用测试文档检查更改，再在生产环境中保存。

本概览说明在哪里找到这些设置。它不验证已完成的 PO 匹配或导出。
