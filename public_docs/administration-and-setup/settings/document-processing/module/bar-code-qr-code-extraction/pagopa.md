# PagoPA

{% hint style="info" %}
此页面是提取字段名称的参考，这些字段在文档 API 响应中返回。它主要对集成合作伙伴以及在导出和验证中映射字段有用。
{% endhint %}

## 概述

**PagoPA** 是意大利公共行政部门使用的支付二维码标准。意大利公共行政机构（市政厅、大学、医疗机构、税务机关）签发的每张发票都带有 PagoPA 二维码。DocBits 会解码其载荷，并在文档 API 响应中返回全部四个必需的支付字段。

### 功能概述

PagoPA 载荷简洁且结构严格：单行中恰好包含 **六个以竖线分隔的段**（两个前缀段 `PAGOPA|002`，后接四个数据字段）。金额以**分**（整数）编码，提取器会自动将其转换为欧元小数值。`codice_avviso`（18 位支付通知编号）的前导零会予以保留——绝不能将其解析为整数，因为该通知编号是定长标识符。


***

### 检测

- 魔数前缀：`PAGOPA|002|`
- `PAGOPA|002|` 前缀后恰好包含 **四个数据字段**：`PAGOPA|002|<codice_avviso>|<fiscal_code_creditor>|<amount_cents>|<auth>`
- **仅支持欧元**——根据规范，其他货币均无效

### 提取的字段

所有字段均使用 `pagopa_` 前缀：

| 字段 | 描述 |
|-------|-------------|
| `pagopa_codice_avviso` | 18 位支付通知编号——保留前导零（字符串） |
| `pagopa_fiscal_code_creditor` | 11 位债权人税号（字符串） |
| `pagopa_amount_cents` | 以分为单位的金额（整数） |
| `pagopa_amount` | 以欧元为单位的金额（小数，由 `pagopa_amount_cents` 推导得出） |
| `pagopa_auth` | 载荷中的可选认证/版本指示符 |

### 示例 API 响应

```json
{
  "pagopa_codice_avviso": "301234567890123456",
  "pagopa_fiscal_code_creditor": "80012345678",
  "pagopa_amount_cents": 12050,
  "pagopa_amount": 120.50
}
```

### 如何启用

无需针对特定标准进行配置。解析由通用的 **Bar-Code / QR Code Extraction** 模块开关控制。步骤请参阅[如何启用条形码 / QR 码提取](README.md#how-to-enable-bar-code--qr-code-extraction)，所有付款 QR 码标准请参阅[概览](README.md#payment-qr-code-standards)。
