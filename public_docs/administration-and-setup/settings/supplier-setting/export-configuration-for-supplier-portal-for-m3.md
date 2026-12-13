# 供应商门户导出配置

<figure><img src="../../../.gitbook/assets/prior-t014-zh.png" alt="供应商门户的导出配置。 品牌 ION 在界面中误译为“离子”；“节省”实际表示保存。"><figcaption><p>供应商门户的导出配置。 品牌 ION 在界面中误译为“离子”；“节省”实际表示保存。</p></figcaption></figure>

## 概述

当供应商在供应商门户中注册或更改其数据时，DocBits 可以在您的 ERP 系统中创建或更新该供应商。**导出配置**定义具体方式：调用哪个 ERP 程序、哪个门户字段写入哪个 ERP 字段，以及添加哪些固定值或计算值。该配置是一个 JSON 文件，因此通常由既了解门户字段又了解 ERP 字段的集成顾问或 DocBits 管理员准备。本页的示例使用 Infor ERP 的接口（程序 `CRS620MI`）。

请在 **设置 → Supplier Settings → Export Configuration** 中打开。该页面对管理员可用。

## 上传或更改配置

1. 打开 **Export Configuration**。
2. 在左侧面板中，**ION-Mapping File**、**IDM Mapping File** 和 **Supplier Details Mapping** 各部分都有一个 **URL** 字段。前两个还允许您上传映射文件。如果之前上传过文件，**Download** 按钮可让您取回它。
3. JSON 配置本身显示在右侧的编辑器中。请在那里编辑，或将其替换为默认模板。
4. 选择 **Save** 应用配置。

编辑器中的其他按钮：

* **Use Default Template** 将当前内容替换为 DocBits 提供的默认配置模板。请谨慎使用，因为您在编辑器中所做的更改会被替换。
* **Format** 重新格式化 JSON，使其更易阅读。

{% hint style="warning" %}
该配置控制写入您 ERP 系统的内容。请先在非生产环境中使用测试供应商测试更改，并在更改之前保留一份可正常工作的配置副本。
{% endhint %}

## 配置文件结构

该文件是一个 JSON 列表。每个条目是针对一个 ERP 程序的映射，并定义要运行的操作、要映射的字段以及任何条件。

| 键 | 含义 | 示例 |
| --- | --- | --- |
| `program` | 此映射适用的 ERP 程序。 | `"program": "CRS620MI"` |
| `actions` | 用于添加和更新记录的 ERP 操作。 | `"add": "AddSupplier"`、`"update": "UpdSupplier"` |
| `mapping` | 字段映射列表。 | 见下文。 |
| `loop_on` | 针对门户数据中列表的每个项目重复该映射，例如每个地址或联系人参考。 | `"loop_on": "address_details"` |

### 字段映射条目

| 键 | 含义 |
| --- | --- |
| `erp_field_name` | ERP 系统中的字段名称。 |
| `value_field_name` | 供应商门户中对应的字段名称。 |
| `main_value_field` | 主供应商记录的字段，在循环内使用。 |
| `value` | 固定值，在没有门户字段时使用。 |
| `if_conditions` | 可选条件，根据某个门户字段改变值。 |
| `value_field_calculated` | 运行时计算的值，例如 `now()` 表示当前日期。 |
| `mapping_field_name` 和 `mapping_list` | 使用列表将门户值转换为 ERP 值。 |

示例：

```json
{
    "erp_field_name": "SUNO",
    "value_field_name": "supplier_number"
}
```

随供应商组变化的固定值（`SUTY` 为 `0`，但对于组 `FRT` 则为 `5`）：

```json
{
    "erp_field_name": "SUTY",
    "value": "0",
    "if_conditions": [{
        "field_name": "supplier_group",
        "field_value": "FRT",
        "then_value": "5"
    }]
}
```

计算值：

```json
{
    "erp_field_name": "STDT",
    "value_field_calculated": "now()"
}
```

通过列表转换的值：

```json
{
    "erp_field_name": "RFID",
    "mapping_field_name": "reference_type",
    "mapping_list": {
        "10": "PURCHASING",
        "15": "DLVRY PHN#",
        "20": "COA",
        "25": "QA",
        "30": "FINANCE",
        "35": "SALES"
    }
}
```

## 下面的完整示例做了什么

| 映射 | ERP 操作 | 使用的门户数据 |
| --- | --- | --- |
| 供应商 | `AddSupplier`、`UpdSupplier` | 供应商编号（`SUNO`）、名称（`SUNM`）、国家/地区（`CSCD`）、税号（`TINO`），以及固定值和条件值。 |
| 地址（`loop_on: address_details`） | 添加和更新均使用 `AddAddress` | 供应商编号、地址（`ADR1`）、城市（`TOWN`）、邮政编码（`PONO`）；起始日期使用 `now()` 计算。 |
| 参考信息（`loop_on: reference_details`） | 添加和更新均使用 `AddSupplierRef` | 供应商编号、参考类型、名称、电话和电子邮件；参考类型通过列表转换。 |

## 完整示例

```json
[{
    "program": "CRS620MI",
    "actions": {
        "add": "AddSupplier",
        "update": "UpdSupplier"
    },
    "mapping": [{
        "erp_field_name": "SUNO",
        "value_field_name": "supplier_number"
    }, {
        "erp_field_name": "SUNM",
        "value_field_name": "name"
    }, {
        "erp_field_name": "SUTY",
        "value": "0",
        "if_conditions": [{
            "field_name": "supplier_group",
            "field_value": "FRT",
            "then_value": "5"
        }]
    }, {
        "erp_field_name": "CSCD",
        "value_field_name": "supplier_country"
    }, {
        "erp_field_name": "DTFM",
        "value_field_name": "date_format"
    }, {
        "erp_field_name": "ORTY",
        "value": "F20"
    }, {
        "erp_field_name": "DT4T",
        "value": "1"
    }, {
        "erp_field_name": "DTCD",
        "value": "2"
    }, {
        "erp_field_name": "CUCD",
        "value_field_name": "currency"
    }, {
        "erp_field_name": "TINO",
        "value_field_name": "tax_id"
    }, {
        "erp_field_name": "PHNO",
        "value_field_name": "supplier_phone"
    }, {
        "erp_field_name": "CRTP",
        "value": "1"
    }, {
        "erp_field_name": "ATPR",
        "value": "1"
    }, {
        "erp_field_name": "SUCL",
        "value_field_name": "supplier_group"
    }, {
        "erp_field_name": "LNCD",
        "value_field_name": "language"
    }, {
        "erp_field_name": "CONO",
        "value": "100"
    }, {
        "erp_field_name": "TEDL",
        "value": "FOB"
    }, {
        "erp_field_name": "TEPY",
        "value_field_name": "payment_term"
    }, {
        "erp_field_name": "TEPA",
        "value": "001"
    }, {
        "erp_field_name": "PYME",
        "value": "CRP"
    }]
}, {
    "program": "CRS620MI",
    "loop_on": "address_details",
    "actions": {
        "add": "AddAddress",
        "update": "AddAddress"
    },
    "mapping": [{
        "erp_field_name": "SUNO",
        "main_value_field": "supplier_number"
    }, {
        "erp_field_name": "ADTE",
        "value_field_name": "address_type"
    }, {
        "erp_field_name": "ADID",
        "value_field_name": "address_type",
        "if_conditions": [{
            "field_name": "address_type",
            "field_value": "10",
            "then_value": ""
        }]
    }, {
        "erp_field_name": "STDT",
        "value_field_calculated": "now()"
    }, {
        "erp_field_name": "ADR1",
        "value_field_name": "address"
    }, {
        "erp_field_name": "TOWN",
        "value_field_name": "city"
    }, {
        "erp_field_name": "ECAR",
        "value_field_name": "state"
    }, {
        "erp_field_name": "PONO",
        "value_field_name": "postal_code"
    }, {
        "erp_field_name": "CSCD",
        "value_field_name": "supplier_country"
    }]
}, {
    "program": "CRS620MI",
    "loop_on": "reference_details",
    "actions": {
        "add": "AddSupplierRef",
        "update": "AddSupplierRef"
    },
    "mapping": [{
        "erp_field_name": "SUNO",
        "main_value_field": "supplier_number"
    }, {
        "erp_field_name": "RFTY",
        "value_field_name": "reference_type"
    }, {
        "erp_field_name": "RFID",
        "mapping_field_name": "reference_type",
        "mapping_list": {
            "10": "PURCHASING",
            "15": "DLVRY PHN#",
            "20": "COA",
            "25": "QA",
            "30": "FINANCE",
            "35": "SALES"
        }
    }, {
        "erp_field_name": "YRE1",
        "value_field_name": "reference_name"
    }, {
        "erp_field_name": "PHNO",
        "value_field_name": "telephone_no"
    }, {
        "erp_field_name": "EMAL",
        "value_field_name": "email_address"
    }]
}]
```

**相关指南** · [供应商设置](README.md)
