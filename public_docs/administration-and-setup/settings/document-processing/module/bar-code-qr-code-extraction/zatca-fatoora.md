# ZATCA Fatoora（沙特阿拉伯）

{% hint style="info" %}
此页面是提取字段名称的参考，这些字段在文档 API 响应中返回。它主要对集成合作伙伴以及在导出和验证中映射字段有用。
{% endhint %}

## 概述

**ZATCA Fatoora** 是沙特阿拉伯天课、税务与海关管理局（Zakat, Tax and Customs Authority）规定的电子发票二维码。自 **2021 年 12 月（第一阶段）** 起，沙特境内开具的每张 B2C 发票都必须包含 Fatoora 二维码，其中包含五项核心发票字段；自 **2023 年 1 月（第二阶段）** 起，二维码还需包含加密签名封装。DocBits 可解码这两个阶段的二维码，并将第一阶段的所有付款字段作为具名属性返回到文档 API 响应中。

### 功能概述

ZATCA Fatoora 使用 **二进制 TLV** 格式（1 字节标签 ID、1 字节长度、值），并以 **Base64** 封装。所有文本均采用 UTF-8 编码，因此阿拉伯语供应商名称可以正确解码。提取器会将第一阶段的标签 1–5 提取为结构化字段；如果存在第二阶段的标签 6–9，则会将其提取为 Base64 字符串，供下游合规工具使用。**签名和哈希验证不在此功能范围内**；这类验证应由专用电子发票合规系统处理。


***

### 检测

- Base64 封装的二进制 TLV（标签 1–9，1 字节标签 ID + 1 字节长度 + 值）
- 阶段检测：仅包含标签 1–5 时，`zatca_phase = 1`；同时包含标签 6–9 时，`zatca_phase = 2`

### TLV 标签布局

| 标签 | 阶段 | 内容 |
|-----|-------|---------|
| 1 | 1 | 供应商名称（UTF-8，支持阿拉伯语） |
| 2 | 1 | 增值税登记号 |
| 3 | 1 | 发票时间戳（ISO 8601） |
| 4 | 1 | 发票总额 |
| 5 | 1 | 增值税总额 |
| 6 | 2 | XML 发票哈希（Base64） |
| 7 | 2 | 数字签名（Base64） |
| 8 | 2 | 公钥（Base64） |
| 9 | 2 | 证书签名（Base64） |

### 提取的字段

所有字段均使用 `zatca_` 前缀：

| 字段 | 描述 |
|-------|-------------|
| `zatca_seller_name` | 供应商名称（UTF-8） |
| `zatca_vat_number` | 增值税登记号 |
| `zatca_invoice_timestamp` | 发票日期/时间 |
| `zatca_invoice_total` | 发票总额（小数） |
| `zatca_vat_total` | 增值税总额（小数） |
| `zatca_phase` | `1`（第一阶段）或 `2`（第二阶段） |
| `zatca_invoice_hash` | XML 发票哈希——仅第二阶段提供，Base64 |
| `zatca_signature` | 数字签名——仅第二阶段提供，Base64 |
| `zatca_public_key` | 公钥——仅第二阶段提供，Base64 |
| `zatca_certificate_signature` | 证书签名——仅第二阶段提供，Base64 |

{% hint style="info" %}
**不在此功能范围内**：DocBits 不会验证加密签名、哈希或证书链。此类验证属于专门的合规工作，应由获得 ZATCA 认证的电子发票系统处理。
{% endhint %}

### API 响应示例（第一阶段）

```json
{
  "zatca_seller_name": "شركة أكمي التجارية",
  "zatca_vat_number": "300123456700003",
  "zatca_invoice_timestamp": "2026-04-24T10:00:00",
  "zatca_invoice_total": 115.00,
  "zatca_vat_total": 15.00,
  "zatca_phase": 1
}
```

### 如何启用

无需针对特定标准进行配置。解析由通用的 **Bar-Code / QR Code Extraction** 模块开关控制。步骤请参阅[如何启用条形码 / QR 码提取](README.md#how-to-enable-bar-code--qr-code-extraction)，所有付款 QR 码标准请参阅[概览](README.md#payment-qr-code-standards)。
