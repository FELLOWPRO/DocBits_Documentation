# 转换规则：实操示例

本页是对[转换规则](README.md)的补充。概览页说明了规则是什么、如何创建以及何时运行。在这里，您可以逐步看到每个转换会对具体的值做什么、应当测试哪些反例，以及结果在哪些地方可能出乎意料。九个简短的视频在编辑器中演示相同的主题。

**预览只是第一道检查。**它不能证明文档已被正确保存、采购订单已匹配，或 ERP 已收到导出。请务必同时测试已保存的结果，使用一个匹配的值、一个不匹配的值、一个空值和一个已经处理过的值。

## 安全地测试规则

1. 确定您需要的结果、目标字段以及目标系统期望的格式。
2. 在实时预览中构建规则，并检查每一个中间值。
3. 保存规则，重新打开它，并核对来源、目标、条件和步骤。
4. 在文档副本上，或在不用于生产的文档类型上进行测试。保存文档，重新加载，并将存储的值与显示的值进行比较。对于表格，还要检查行数和各列。
5. 再次保存。值不得继续变化，行也不得成倍增加。
6. 如果流程依赖于此，请分别核对采购订单匹配和 ERP 接收情况。转换日志并不能证明这两者。

**Run only once per document** 只有在规则真正执行之后才将其计为已应用；条件不匹配的那一轮不会消耗它。请同时测试来源和管道，因为“仅运行一次”并不能防止来源错误或步骤错误。

<figure><img src="../../../../../.gitbook/assets/transformation-document-persisted-zh-20261028.png" alt="保存后的文档：原始值保留在来源字段中，转换后的值 INV-4711 存储在输出字段中"><figcaption><p>保存并重新加载后，来源字段保留原始值，输出字段保存转换后的值。</p></figcaption></figure>

## 每个步骤的示例和反例

下面的输入和结果已通过规则编辑器的服务器端测试验证。这样的测试不会更改已保存的文档。

### Change case、Trim 和 Sanitise

| 步骤 | 输入 | 结果 | 注意事项 |
| --- | --- | --- | --- |
| Change case: UPPERCASE | `inv-4711` | `INV-4711` | 已经是大写的输入保持不变。 |
| Change case: lowercase | `INFO@BEISPIEL.DE` | `info@beispiel.de` | |
| Change case: Title Case | `acme gmbh` | `Acme Gmbh` | 缩写和专有名称的变化比预期更多。 |
| Change case: Capitalise first | `aCME GMBH` | `Acme gmbh` | 其余字母会转为小写。 |
| Trim，两侧 | `··4711··` | `4711` | 值内部的空格保留：`47 11` 仍为 `47 11`。 |
| Trim，左侧，字符 `0` | `004711` | `4711` | 这些字符构成一个字符集，而不是前缀：`000` 会变为空。 |
| Sanitise：保留字母和数字 | `DE 123.456.789` | `DE123456789` | 标点符号可能带有含义；仅在目标系统期望时才将其移除。 |
| Sanitise：保留字母 | `DE-123` | `DE` | |
| Sanitise：保留数字 | `DE-123` | `123` | |
| Sanitise：保留字母、数字和空格 | `ACME GmbH!` | `ACME GmbH` | |
| Sanitise：去除指定字符 | `ab-12/3.` | `ab123` | 输入是一个字符类；请把连字符放在字符类的末尾，使其保持字面含义，例如 `.-`。 |

`·` 表示一个空格。请在 DocBits 中输入真实的空格。

视频：清理文本

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/transformation-rules-02-text-cleaning-preview-admin/v1/zh.mp4" %}
大小写、Trim 和 Sanitise 的示例与反例。
{% endembed %}

### Pad、Truncate、前缀和后缀

| 步骤 | 输入 | 结果 | 注意事项 |
| --- | --- | --- | --- |
| Pad：长度 10，`0`，左侧 | `4711` | `0000004711` | |
| Pad：长度 10，`0`，左侧 | `12345678901` | `12345678901` | 填充绝不会缩短值。 |
| Pad：长度 6，`_`，右侧 | `ABC` | `ABC___` | |
| Truncate：10 | `ABCDEFGHIJKL` | `ABCDEFGHIJ` | 被去掉的部分会丢失；不同的参考编号可能变得相同。 |
| Affix：添加前缀 `INV-` | `4711` | `INV-4711` | |
| Affix：添加前缀 `INV-` | `INV-4711` | `INV-4711` | 已经存在的完全相同的前缀不会被重复添加。 |
| Affix：添加后缀 `-DE` | `4711` | `4711-DE` | |
| Affix：去除前缀 `Art.-Nr. ` | `Art.-Nr. 4711` | `4711` | 匹配区分大小写：`ART.-NR. 4711` 保持不变。 |
| Affix：去除前缀 `Art.-Nr. ` | `Art.-Nr. Art.-Nr. 4711` | `Art.-Nr. 4711` | 每次运行只去除一次，因此多次保存可能不断缩短值。请测试第二次运行。 |
| Affix：去除后缀 ` EUR` | `123 EUR` | `123` | 只在匹配的末端起作用：`123 EUR netto` 保持不变。 |

视频：Pad、Truncate、前缀和后缀

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/transformation-rules-03-numbers-and-affixes-preview-admin/v1/zh.mp4" %}
Pad、Truncate、前缀和后缀的示例与反例。
{% endembed %}

### Take a slice、Extract 和 Find & replace

这三个步骤必须从与其写入目标**不同的字段**读取。编辑器要求使用单独的来源，而 **Run only once per document** 并不能取消这一要求。

| 步骤 | 输入 | 结果 | 注意事项 |
| --- | --- | --- | --- |
| Take a slice：起始 0，长度 4 | `2026-10-28` | `2026` | 从 0 开始计数；比切片短的值保持原样。 |
| Take a slice：起始 3，结束 7 | `DE-4711-X` | `4711` | 结束位置不包含在内。 |
| Take a slice：起始 -4 | `INV-4711` | `4711` | 负数位置从末尾开始计数。 |
| Extract：模式 `PO[- ]?(\d+)`，组 1 | `Order PO-45001234` | `45001234` | 组 0 返回整个匹配。 |
| Extract：相同的模式 | `Invoice 4711` | 空 | 没有匹配时产生空值；只使用第一个匹配。 |
| Find & replace：`\s+` 替换为一个空格 | `ACME····GmbH` | `ACME·GmbH` | 没有匹配时输入保持不变。 |
| Find & replace：`-` 替换为 `/`，次数 1 | `AB-CD-EF` | `AB/CD-EF` | 次数 0 会替换每一个匹配。 |

视频：子字符串和模式

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/transformation-rules-04-substrings-and-patterns-preview-admin/v1/zh.mp4" %}
Cut、Extract 和 Replace 的示例与反例。
{% endembed %}

### Map values（按表格行）

| 情形 | 输入 | 结果 | 注意事项 |
| --- | --- | --- | --- |
| `STK → PCE`，忽略大小写 | `stk` | `PCE` | |
| `STK → PCE` | `PCE` | `PCE` | 已经规范化的值保持不变。 |
| `STK → PCE`，无后备值 | `BOX` | `BOX` | 当无匹配值留空时，保留输入。 |
| `STK → PCE`，后备值 `C62` | `BOX` | `C62` | 后备值会覆盖每个没有对应配对的值。 |
| 去除前缀，保留字母数字，UPPERCASE | `Art.-Nr. ab-12/3` | `AB123` | 仅当您的采购订单恰好使用这种形式时才使用。 |

空格不会被自动裁剪；如有需要，请先添加 **Trim**。像 `A → B` 和 `B → C` 这样的配对，可能在两次运行中把 `A` 变成 `C`。请将每个输出代码再次作为输入进行测试。

视频：值映射

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/transformation-rules-05-value-mapping-preview-admin/v1/zh.mp4" %}
值映射和按表格行的规则。
{% endembed %}

### Reformat date 和 Format number

| 步骤 | 输入 | 结果 | 注意事项 |
| --- | --- | --- | --- |
| Reformat date：`%d.%m.%Y` | `2026-10-28` | `28.10.2026` | 输入必须是存储形式 `YYYY-MM-DD`。 |
| Reformat date：`%d.%m.%Y` | 不含日期的文本 | 不变 | 无法读取的文本保持不变。 |
| Format number：`de_DE`，2 位小数 | `1234.5` | `1234,50` | 没有千位分隔符；这只是格式化，不是换算。 |
| Format number：`en_US`，2 位小数 | `1234.5` | `1234.50` | |

对于日期字段，存储的值可能仍为 ISO 格式，而显示的格式会改变。请分别核对存储的值和显示的值。

视频：日期和数字

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/transformation-rules-06-dates-and-numbers-preview-admin/v1/zh.mp4" %}
正确格式化日期和数字。
{% endembed %}

### 从另一个字段复制、Fix value 和 Clear

| 步骤 | 输入 | 结果 | 注意事项 |
| --- | --- | --- | --- |
| 从另一个字段读取，Trim，UPPERCASE | `··po-4711··` | `PO-4711` | 来源保持不变：这是带处理的复制，而不是移动。 |
| Fix value `EUR` | `USD` | `EUR` | 会覆盖现有的值，并且不是币种换算。请用条件加以限制。 |
| Fix value `EUR` | 空 | `EUR` | |
| Clear | `Altwert` | 空 | 清空该值；字段和文档保留。 |

如果只想填充空的目标，请添加条件 **target is empty** 并使用 **Fix value**。编辑器的步骤菜单中没有单独的“default”步骤。

视频：复制字段、固定值、Clear

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/transformation-rules-07-field-copy-and-defaults-preview-admin/v1/zh.mp4" %}
传递字段、固定值、Clear 和默认值。
{% endembed %}

### 重建表格行

**Clear all rows** 会删除所选表格的行；**Add a row** 会在第一行之前或最后一行之后添加一行，每一列使用固定值或 header 字段。这不是对现有行的自动求和。

* 顺序很重要。先 **Clear all rows**，再 **Add a row**，才会得到新行。相反的顺序会删除刚刚添加的行。
* 如果 **Add a row** 之前没有 **Clear all rows**，每次保存都会追加一行。
* 重建行可能改变行的标识，并移除现有的采购订单分配。对于特意按总额匹配的发票，您还需要一条合适的[采购订单匹配规则](../more-settings/purchase-order/purchase-order-matching-rules.md)。
* Column 规则在表格规则之后运行，因此它也会清理新添加的行。
* 再次保存后，请再次检查行数、各列的值和匹配状态。

视频：重建表格行

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/transformation-rules-08-table-rows-preview-admin/v1/zh.mp4" %}
用 Clear all rows 和 Add a row 重建表格行。
{% endembed %}

### Routing、顺序、主数据和重复执行

**Routing** 写入文档的子组织，可以是固定选择，也可以由来源值映射而来。它不会授予用户权限，也不会作出审批决定。请只使用现有的子组织，并测试相反的情形。

各作用域按 header field、routing、table rows、table column 的顺序运行。因此，已清理的 header 值可以被 routing 规则读取。**Also run after master data lookup** 会在采购订单匹配之前增加一轮执行，使规则可以使用从主数据填入的值；它不会把其他各轮也移到那里。与 **Run only once per document** 一起使用时，规则会在首次提取期间等待该轮执行。请检查执行日志中的条件、结果和阶段，并重新加载文档以确认存储的效果。

<figure><img src="../../../../../.gitbook/assets/transformation-routing-phases-zh-20261028.png" alt="转换规则编辑器中的规则选项 Run only once per document 和 Also run after master data lookup"><figcaption><p>一次性执行以及主数据查找之后的额外一轮执行的选项（未保存的预览）。</p></figcaption></figure>

视频：Routing 与执行

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/transformation-rules-09-routing-and-execution-preview-admin/v1/zh.mp4" %}
Routing、顺序、主数据和重复执行。
{% endembed %}

### 基础和作用域

视频：基础、作用域和安全测试

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/transformation-rules-01-foundations-preview-admin/v1/zh.mp4" %}
选择作用域，配置来源和目标，并核对结果。
{% endembed %}

## 限制

转换规则不会再次进行 OCR，不会对单位或币种进行数学换算，不会汇总任意的表格行，也不会完成 ERP 过账。Routing 仅限于子组织。预览、已保存的值、采购订单匹配和 ERP 接收是各自独立的检查。

## 培训文档

{% file src="../../../../../.gitbook/assets/transformation-training-invoice-zh-20261028.pdf" %}
下载培训发票
{% endfile %}

这张虚构的发票包含两行、不同的单位表示方式，以及自由文本中的一个采购订单参考。可用它来尝试上面的示例。
