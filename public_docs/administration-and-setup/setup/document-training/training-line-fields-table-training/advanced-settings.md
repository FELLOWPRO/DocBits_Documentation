# 高级设置

订单上的第一件商品占了三行，第二件只占一行。DocBits 怎么知道哪些行属于同一件商品？在训练模式下，你可以指定表头的范围、明细行的分组方式，以及相邻两列之间的文本拆分位置。

打开表格提取页面，开启 **训练模式**。如果还没有识别出表格，请先使用自动检测功能。点击表格上方的齿轮图标 **设置**，展开 **高级设置**，查看分组选项。

<figure><img src="../../../../.gitbook/assets/training-advanced-gear-20270101-zh.png" alt="训练模式已开启，鼠标指向表格上方的设置齿轮" width="617"><figcaption></figcaption></figure>

### 表头行数

数一下列名和单位一共占几行。如果第一行写着“价格”，第二行标明“单位为欧元”，这两行都属于表头。

<figure><img src="../../../../.gitbook/assets/a-training-line-fields-table-training-advanced-settings-header-two-lines-en-20261006.png" alt="表头第一行是列名，第二行是货币单位"><figcaption><p><em>图示语言 · 英语</em> — 表头跨越两行的表格。</p></figcaption></figure>

在这个例子中，请将 **标题行数** 设为 **2**。

<figure><img src="../../../../.gitbook/assets/training-advanced-header-20270101-zh.png" alt="设置窗口中的标题行数为 2" width="700"><figcaption></figcaption></figure>

#### 为什么这很重要？

如果只指定一行表头，DocBits 可能会把第二行当作商品明细。请对照原始文档，检查提取出来的第一条明细。

<figure><img src="../../../../.gitbook/assets/a-training-line-fields-table-training-advanced-settings-header-before-en-20261006.png" alt="调整前，表头第二行出现在明细数据中"><figcaption><p><em>图示语言 · 英语</em> — 之前：第二行表头被识别为数据。</p></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/a-training-line-fields-table-training-advanced-settings-header-after-en-20261006.png" alt="调整后，数据区从第一件商品开始"><figcaption><p><em>图示语言 · 英语</em> — 之后：表头行和数据行已正确区分。</p></figcaption></figure>

### 将额外行移至回收站

商品描述可能占用多行。舍弃后续行之前，请检查其中是否包含商品编号等重要信息。

<figure><img src="../../../../.gitbook/assets/a-training-line-fields-table-training-advanced-settings-overflow-doc-en-20261006.png" alt="原始文档中有多行商品描述"><figcaption><p><em>图示语言 · 英语</em> — 描述延伸到了多行，其中只有第一行是相关内容。</p></figcaption></figure>

如果每件商品只需要保留第一行，请在 **将额外行移动到** 中选择 **垃圾**。

<figure><img src="../../../../.gitbook/assets/training-advanced-trash-20270101-zh.png" alt="已选择将额外行移到垃圾箱" width="700"><figcaption></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/a-training-line-fields-table-training-advanced-settings-header-after-en-20261006.png" alt="提取后的表格中，每件商品只占一行"><figcaption><p><em>图示语言 · 英语</em> — 映射后的结果：仅保留相关行。</p></figcaption></figure>

### 最小分组行数

假设每件商品占两行，那么六行明细应当对应三件商品。将 **最小分组行数** 设为 **2**，表示至少需要两行才能组成一组。

<figure><img src="../../../../.gitbook/assets/training-advanced-min-20270101-zh.png" alt="每组至少包含两行" width="700"><figcaption></figcaption></figure>

如果还需要舍弃额外行，请同时选择 **垃圾**。

<figure><img src="../../../../.gitbook/assets/training-advanced-mintrash-20270101-zh.png" alt="表头占两行，每组至少包含两行，额外行移到垃圾箱" width="700"><figcaption></figcaption></figure>

打开用来区分各组的列（例如“行号”列）的菜单，选择 **组行**。在下方的英文示例中，对应的选项是 **Group rows**。分组后，请检查每个行号是否只出现一次。

<figure><img src="../../../../.gitbook/assets/a-training-line-fields-table-training-advanced-settings-group-key-en-20261006.png" alt="行号列的菜单中显示了用于分组的命令"><figcaption><p><em>图示语言 · 英语</em> — 在分组键列（Position）的列菜单中选择 Group rows。</p></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/a-training-line-fields-table-training-advanced-settings-header-after-en-20261006.png" alt="按行号分组后，六行数据合并成三条明细"><figcaption><p><em>图示语言 · 英语</em> — 结果：六个实际行被分组成三个行项目。</p></figcaption></figure>

### 最大分组行数

如果一件商品通常占两到三行，请将 **最大分组行数** 设为 **3**。这样，连续四行的数据就不会合并为一组，你可以单独检查这些行。如果不需要限制每组的行数，请将此字段留空。

<figure><img src="../../../../.gitbook/assets/training-advanced-max-20270101-zh.png" alt="每组最少两行，最多三行" width="700"><figcaption></figcaption></figure>

### 不同的组列

如果同一个分组值出现了多次，请勾选 **不同的组列**。DocBits 只在第一次出现时显示该值。后续各组如果使用相同的值，对应的单元格就会留空，其他列的内容保持不变。

<figure><img src="../../../../.gitbook/assets/training-advanced-unique-20270101-zh.png" alt="已勾选不同的组列" width="700"><figcaption></figcaption></figure>

### 反向分组

如果商品描述在上方，行号在下方，就需要把行号上方的描述归到该行号对应的明细中。

<figure><img src="../../../../.gitbook/assets/a-training-line-fields-table-training-advanced-settings-reverse-doc-en-20261006.png" alt="商品描述位于行号和金额所在行的上方"><figcaption><p><em>图示语言 · 英语</em> — 分组行出现在应被其分组的行之后。</p></figcaption></figure>

勾选 **反向分组**，再按包含分组值的列进行分组。请特别检查第一条和最后一条明细。

<figure><img src="../../../../.gitbook/assets/training-advanced-reverse-20270101-zh.png" alt="已开启反向分组并选择将额外行移到垃圾箱" width="700"><figcaption></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/a-training-line-fields-table-training-advanced-settings-reverse-result-en-20261006.png" alt="每段商品描述都已归入下方对应的明细"><figcaption><p><em>图示语言 · 英语</em> — 启用反向分组后的最终结果。</p></figcaption></figure>

### 拆分文本

如果商品描述和数量出现在同一个单元格中，请先检查两列之间的分隔线是否位于正确位置。勾选 **拆分文本** 后，DocBits 会在重新提取表格时沿着这条线分开文本。

<figure><img src="../../../../.gitbook/assets/training-advanced-split-20270101-zh.png" alt="高级设置底部的拆分文本选项已勾选" width="700"><figcaption></figcaption></figure>

勾选后会弹出确认窗口。点击 **继续** 重新提取表格，或点击 **取消** 返回设置。提取完成后，请检查分隔线两侧的内容。

<figure><img src="../../../../.gitbook/assets/training-advanced-confirm-20270101-zh.png" alt="重新提取表格前的确认窗口，包含取消和继续两个按钮" width="214"><figcaption></figcaption></figure>

### 总结

保存规则前，请对照原始文档检查明细总数、第一条和最后一条明细、数量以及金额。再找一条描述占多行的明细，检查分组是否正确。保存的规则还可能应用于同一类型且版式相同的其他文档。

**相关指南** · [训练行字段/表格训练](README.md) · [文档训练](../README.md)
