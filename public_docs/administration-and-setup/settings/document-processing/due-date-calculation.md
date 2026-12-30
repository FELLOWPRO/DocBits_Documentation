# 到期日计算

<figure><img src="../../../.gitbook/assets/due-date-calculation-overview-20261207-zh.png" alt="截止日期计算设置页面，包含发票到期日计算卡片、周末大会、AP作业代码字段以及两张覆盖卡片"><figcaption><p>截止日期计算设置页面，包含发票到期日计算卡片、周末大会、AP作业代码字段以及两张覆盖卡片</p></figcaption></figure>

**Due Date Calculation**页面（**Settings → Document Processing → Due Date Calculation**）用于控制 DocBits 如何计算发票到期日、提前付款折扣（*Skonto*，即为提前付款给予的价格减免）的到期日以及 AP 分配代码。

**How the calculation works**

* DocBits 根据发票日期以及供应商主数据中为已匹配供应商保存的付款条件来计算**invoice due date**。付款条件不会从发票本身读取。例如，如果供应商的付款条件为 `N30`（净额 30 天），到期日即为发票日期后 30 天。
* **discount due date**根据发票日期和发票上出现的折扣条件计算。如果发票上没有折扣条件，DocBits 会改用供应商的条件。
* **AP assignment code**取自供应商主记录的某个自定义字段（见下文）。
* 只有在 DocBits 已匹配到供应商且发票带有发票日期时才会进行计算。没有供应商匹配或发票日期时，不会计算任何内容。
* 如果其中某个字段已有值，重新计算会将其覆盖。
* 下面的周末设置最后应用，对发票到期日和折扣到期日同样生效。

页面由 **Invoice Due Date Calculation**卡片、两张映射卡片**Discount Term Overwrites**和**Payment Term Overwrites**，以及支持格式的参考说明组成。点击表格中的列标题可对其排序。每张卡片都可以通过箭头折叠。

{% hint style="info" %}
并非此页面上的所有内容都通过**Save**按钮保存。**Save**会存储周末规则和 AP 分配代码字段。**Show Calculated Fields**和映射表在您使用时立即保存。
{% endhint %}

## 发票到期日计算

### 显示计算字段

启用**Show Calculated Fields**后，计算出的发票字段（到期日、折扣到期日、付款条件和 AP 分配代码）会显示在字段设置中，并作为变量供快速搜索和电子邮件模板使用。自定义文档类型不受影响。

* **Default:**关闭。
* **Effect:**此开关立即保存，无需点击**Save**。它只控制可见性。无论如何 DocBits 都会计算这些字段，因此关闭开关不会停止计算。
* **When to switch it on:**当您希望在文档上显示这些字段、对其进行搜索，或在电子邮件模板中使用它们时。

### 周末处理

选择 **Weekend convention** 可控制到期日落在星期六或星期日时的调整方式。此设置适用于发票到期日和折扣到期日的 **both**。默认值为 **None**。使用 **Save** 保存您的选择。

| 规则 | 效果 |
| --- | --- |
| **None**（默认） | 保留日历日期（不作调整）。 |
| **Following** | 将星期六或星期日移至下一个星期一。 |
| **Preceding** | 将星期六或星期日移至前一个星期五。 |
| **Nearest** | 星期六 → 星期五，星期日 → 星期一。 |
| **Modified Following** | 顺延至下一个星期一；如果跨入下个月，则改为前一个星期五。 |

<figure><img src="../../../.gitbook/assets/due-date-weekend-convention-20261207-zh.png" alt="周末大会下拉列表，显示五个选项"><figcaption><p>周末大会下拉列表，显示五个选项</p></figcaption></figure>

请选择与您的付款批次或合同相符的规则。将日期提前（**Preceding**）意味着在合同约定日期之前付款，而将日期推后（**Following**）则可能意味着在约定日期之后付款，从而错过折扣期限。

### AP 分配代码

选择 **AP Assignment Code Field**（Custom Field 1 至 10，默认为 **Custom Field 2**）。DocBits 会将已匹配供应商主记录中该自定义字段的值原样复制到发票的 AP 分配代码中。该代码随后可用于自动路由发票，例如路由给不同的审批人或应付账款组。使用**Save**存储您的选择。

如果您更改了该字段，请确保供应商主数据在该字段中保存了路由值，否则代码会保持为空或取到错误的值。

## 折扣期覆盖

使用**Discount Term Overwrites**为折扣代码定义您自己的含义。请输入发票上出现的折扣代码或其前缀（例如 `143`）。该映射为最长匹配的条目指定百分比和天数，因此完整代码的条目优先于更短前缀的条目。将**Percentage**或**Days**留空，则该部分保持标准解读（参见“支持的格式”）。

<figure><img src="../../../.gitbook/assets/due-date-discount-overwrites-20261207-zh.png" alt="折扣期覆盖卡片，表格包含前缀、百分比和天"><figcaption><p>折扣期覆盖卡片，表格包含前缀、百分比和天</p></figcaption></figure>

点击**Add Mapping**，添加包含以下字段的行：

| 字段 | 规则 |
| --- | --- |
| **Prefix** | 必填，最多 10 个字符。 |
| **Percentage** | 0 至 100。 |
| **Days** | 0 至 365。 |

<figure><img src="../../../.gitbook/assets/due-date-add-discount-dialog-20261207-zh.png" alt="“添加折扣覆盖”对话框，包含前缀、百分比和天字段"><figcaption><p>“添加折扣覆盖”对话框，包含前缀、百分比和天字段</p></figcaption></figure>

表格显示**Prefix**、**Percentage**、**Days**和**Actions**列。百分比或天数小于等于 0 表示没有折扣。

* **Add:**添加映射立即生效。
* **Change:**没有编辑操作。点击**Add Mapping**并再次输入相同的前缀：已有的行会被覆盖。
* **Remove:**打开行菜单（⋮），选择**Delete**，然后确认。

<figure><img src="../../../.gitbook/assets/due-date-row-menu-delete-20261207-zh.png" alt="折扣映射的行菜单，只包含删除一项"><figcaption><p>折扣映射的行菜单，只包含删除一项</p></figcaption></figure>

映射仅适用于您的组织。

## 付款期限变更

<figure><img src="../../../.gitbook/assets/due-date-payment-overwrites-20261207-zh.png" alt="付款期限变更卡片，表格包含代码、术语类型、天和描述"><figcaption><p>付款期限变更卡片，表格包含代码、术语类型、天和描述</p></figcaption></figure>

使用**Payment Term Overwrites**为付款条件代码定义您自己的含义，例如某个供应商或您的 ERP 专用的代码。DocBits 会先检查这些映射，然后才按标准方式解读代码。点击**Add Mapping**，添加包含以下字段的行：

| 字段 | 规则 |
| --- | --- |
| **ERP Code**（列**Code**） | 必填，最多 20 个字符，以大写形式保存。 |
| **Term Type** | 见下表。默认：净额（标准）。 |
| **Days** | 0 至 365（对于每月固定日：1 至 31）。 |
| **Description** | 最多 100 个字符。 |

<figure><img src="../../../.gitbook/assets/due-date-add-payment-dialog-20261207-zh.png" alt="“添加付款条款映射”对话框，术语类型列表已展开，显示 Net、Receipt、DOM 和 EOM"><figcaption><p>“添加付款条款映射”对话框，术语类型列表已展开，显示 Net、Receipt、DOM 和 EOM</p></figcaption></figure>

| 术语类型 | 含义 |
| --- | --- |
| **Net (Standard)** | 自发票日期起，在指定天数后到期。 |
| **Receipt (Immediate)** | 发票日期当天到期。 |
| **DOM (Day of Month)** | 在每月的固定日到期（1 至 31）。 |
| **EOM (End of Month)** | 在月末加上指定天数后到期。 |

* **Add:**添加映射立即生效。
* **Change:**没有编辑操作。点击**Add Mapping**并再次输入相同的代码：已有的行会被覆盖。
* **Remove:**打开行菜单（⋮），选择**Delete**，然后确认。

## 支持的格式

DocBits 可识别以下付款条件代码和折扣条件代码。

**Supported Payment Term Formats**

| 格式 | 示例 | 含义 |
| --- | --- | --- |
| Infor M3 | `N90`、`N30`、`B28` | 净额 90／30／28 天 |
| Infor M3 | `NET` | 收到发票时到期 |
| Infor M3 | `M20` | 当月 20 日（发票日期早于 20 日时为当月，否则为下个月） |
| Infor M3 | `E15`、`EOM` | 月末 + 15 天；月末 |
| Infor ERP / SAP | `030`、`30` | 净额 30 天 |
| 反向格式 | `14N`、`30N`、`15E` | 净额 14／30 天；月末 + 15 天 |
| 文本代码 | `REC`、`DUE`、`COD`、`CIA`、`ZRO`、`PRO`、`CIP`、`IC1`、`IRC` | 收到发票时到期 |

`-`、`XXX`、`ZZZ`、`TBD` 和 `PND` 等占位值会被忽略。

**Discount Term Format**

最后两位之前的数字是折扣百分比，最后两位数字是付款期限（天数）。内置的特殊前缀为：`5` = 0.5%，`8` = 10%，`9` = 无折扣。

| 代码 | 含义 |
| --- | --- |
| `210` | 在 10 天内付款可享受 2% 折扣 |
| `314` | 在 14 天内付款可享受 3% 折扣 |
| `510` | 在 10 天内付款可享受 0.5% 折扣 |
| `545` | 在 45 天内付款可享受 0.5% 折扣 |
| `0` | 无折扣 |

**Related guides** · [文档处理](README.md)