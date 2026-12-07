# EMVCo MPM（商户展示二维码）

{% hint style="info" %}
此页面是提取字段名称的参考，这些字段在文档 API 响应中返回。它主要对集成合作伙伴以及在导出和验证中映射字段有用。
{% endhint %}

## 概述

**EMVCo MPM**（商户展示模式）是由 EMVCo 维护的全球二维码规范。EMVCo 也是芯片卡和非接触式支付标准的制定机构。十余种国家级即时支付方案共用同一种 TLV（标签-长度-值）封装，因此只需一个解析器，即可支持**巴西**的 **Pix**、**印度**的 **UPI**、**新加坡**的 **PayNow**、**泰国**的 **PromptPay**、**印度尼西亚**的 **QRIS**、**菲律宾**的 **QR Ph**、**越南**的 **VietQR**、**香港**的 **FPS**、**马来西亚**的 **DuitNow**、**新加坡**的 **NETS** 等多种方案。

这些代码仅在您的文档实际带有它们时才相关；系统会自动识别它们，否则将其忽略。

### 功能概览

所有 EMVCo MPM 载荷都采用相同的封装：以 `000201`（载荷格式指示器 = 01）开头，以 `6304<CRC>` 结尾，其中 `<CRC>` 是 4 位十六进制 CRC16-CCITT-FALSE 校验和。内部的 TLV 编码标签 26–51 包含**商户账户信息**模板，并通过 **GUI 子标签**进行标识。DocBits 正是通过该 GUI 标签来检测二维码所属的国家级方案。系统会验证 CRC，并以布尔值形式提供验证结果，方便商户检测遭到篡改或损坏的二维码。


***

### 检测

- 特征格式：以 `000201` 开头，并以 `6304<4-hex CRC16-CCITT-FALSE>` 结尾
- 通用 TLV（标签-长度-值）解码器会遍历所有标签
- 通过商户账户信息模板（标签 26–51）中的 **GUI 子标签**识别国家级方案

### 已识别的国家级方案

| GUI 子标签 | 方案 | 国家/地区 |
|-------------|--------|---------|
| `br.gov.bcb.pix` | **Pix** | 巴西 |
| `UPI` | **UPI** | 印度 |
| `SG.PAYNOW` | **PayNow / SGQR** | 新加坡 |
| `SG.COM.NETS` | **NETS** | 新加坡 |
| `HK.COM.HKICL.FPS` | **FPS** | 香港 |
| `ID.CO.QRIS.WWW` | **QRIS** | 印度尼西亚 |
| `COM.BDO.QRPH` / `COM.BPI.QRPH` / `PH.PPMI.P2MEMV` | **QR Ph** | 菲律宾 |
| `COM.QRCODE.TELLUSBANGKOK` + AID `A000000677010111` | **PromptPay** | 泰国 |
| `A000000727` | **VietQR** | 越南 |

即使 GUI / AID 值无法识别，内容仍会被解析；提取器会回退到通用 EMVCo MPM 字段集。

### 提取的字段

所有字段均使用 `emvmpm_` 前缀：

| 字段 | 描述 |
|-------|-------------|
| `emvmpm_scheme` | 检测到的国家级方案（例如 `pix`、`upi`、`paynow`、`qris`、`promptpay`、`vietqr`、`fps`、`qrph`、`nets`），或 `generic` |
| `emvmpm_merchant_name` | 商户名称（标签 59） |
| `emvmpm_merchant_city` | 商户所在城市（标签 60） |
| `emvmpm_country_code` | ISO 3166 alpha-2 国家/地区代码（标签 58） |
| `emvmpm_amount` | 交易金额（十进制，标签 54） |
| `emvmpm_currency` | alpha-3 货币代码（由标签 53 的数字代码转换而来） |
| `emvmpm_additional_data` | 嵌套对象：账单编号、参考标签、终端标签、交易用途（标签 62 子标签） |
| `emvmpm_crc16_valid` | 布尔值：CRC16 校验和匹配时为 `true` |

### 示例 API 响应（Pix）

```json
{
  "emvmpm_scheme": "pix",
  "emvmpm_merchant_name": "ACME COMERCIO LTDA",
  "emvmpm_merchant_city": "SAO PAULO",
  "emvmpm_country_code": "BR",
  "emvmpm_amount": 125.00,
  "emvmpm_currency": "BRL",
  "emvmpm_additional_data": {
    "reference_label": "PEDIDO-2026-0427"
  },
  "emvmpm_crc16_valid": true
}
```

### 如何启用

无需针对特定标准进行配置。解析由通用的 **Bar-Code / QR Code Extraction** 模块开关控制。步骤请参阅[如何启用条形码 / QR 码提取](README.md#how-to-enable-bar-code--qr-code-extraction)，所有付款 QR 码标准请参阅[概览](README.md#payment-qr-code-standards)。
