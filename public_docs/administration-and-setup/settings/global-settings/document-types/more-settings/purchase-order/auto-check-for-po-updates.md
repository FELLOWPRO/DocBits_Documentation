# PO 更新自动检查

DocBits 加载采购订单之后，ERP 中的采购订单仍可能发生变化：增加行项目、调整数量或价格，或者其他发票消耗了订单的一部分。**Auto check for PO updates** 可确保匹配发票的人员使用的是当前的采购订单数据，而不是过时的副本。

## 查找位置

**Settings → Document Processing → Document Types**，在文档类型卡片上选择齿轮图标（**More Settings**），打开 **Purchase Order** 部分，然后开启 **Auto check for PO updates**。

<div align="center" data-full-width="false"><figure><img src="../../../../../../.gitbook/assets/image (411).png" alt="已开启的“Auto check for PO updates”开关，箭头指向该开关"><figcaption><p>Purchase Order 部分中的 <strong>Auto check for PO updates</strong> 开关。</p></figcaption></figure></div>

## 开启后会发生什么

用户每次为某个文档打开 **Purchase Order Matching** 屏幕时，DocBits 都会将文档上存储的采购订单数据与当前的采购订单数据进行比较。出现以下情况之一，即视为采购订单**已更新**：

* 行项目数量不同，或者
* 某个行项目自加载以来已被更改，或其计算出的单价不同。

行项目的已消耗数量（每个行项目已被其他文档匹配的数量）会静默刷新，不算作更新。

对于已更新的采购订单，采购订单编号旁的刷新图标旁边会出现一个**信息图标**。该图标提示用户在做出决定之前应先刷新采购订单。

<div align="left"><figure><img src="../../../../../../.gitbook/assets/image (414).png" alt="采购订单编号，箭头指向刷新图标旁边的信息图标"><figcaption><p>刷新图标旁边的信息图标表示采购订单已更新。</p></figcaption></figure></div>

要加载当前数据，请点击采购订单编号旁边的**刷新图标**。

<div align="left"><figure><img src="../../../../../../.gitbook/assets/image (415).png" alt="采购订单编号，箭头指向刷新图标"><figcaption><p>点击刷新图标以加载当前的采购订单数据。</p></figcaption></figure></div>

## 自动刷新

开启 **Auto check for PO updates** 后，其下方会出现第二个开关 **Auto update PO data**。开启 **Auto update PO data** 后，DocBits 会自行刷新已更新的采购订单，并再次运行自动采购订单匹配，因此用户无需点击刷新图标。在采购订单等待刷新期间，该文档的自动导出会被暂缓。

## 使用建议

* 如果 ERP 中的采购订单在收到发票到完成匹配之间经常变化，请开启此设置。
* 如果采购订单比较稳定，请保持关闭。每次打开匹配屏幕时，该检查都会额外查询一次当前的采购订单数据。

{% hint style="warning" %}
刷新会用来自 ERP 的当前数据替换文档上的采购订单数据。刷新后请检查匹配结果，在开启 **Auto update PO data** 时尤其如此。
{% endhint %}

**相关指南** · [采购订单匹配规则](purchase-order-matching-rules.md) · [明确容差参考侧与采购订单比较方向](../../../../../workflow/workflow-learning-path/tolerances-and-po.md)
