# 合规文本搜索（反向征税）

{% hint style="info" %}
**前提条件：**必须为您的组织启用全文搜索（偏好设置 `OPENSEARCH_ENABLED`）；请参阅[全文搜索与向量搜索函数](../fulltext-search-functions.md)。
{% endhint %}

## 此脚本的作用是什么？

演示如何利用文档归档，查看某个供应商此前的发票上是否使用过“REVERSE CHARGE”之类的合规用语，并提示审核人员。由于归档搜索覆盖组织的**所有**文档，因此绝不能让它自行决定当前发票包含什么内容。

{% hint style="warning" %}
**不要根据归档设置税码。**`fulltext_search()` 会搜索所有文档。只要归档中有任何一张发票包含该用语，每张新发票的搜索都会返回命中。要检查**当前**文档是否包含该用语，请像[税码检测](tax-code-detection.md)中所示那样，用 `get_document_content()` 读取其自身的文本。
{% endhint %}

## 触发条件

文档类型为 **INVOICE** 时触发 `AFTER_FORMATTING`。触发方式在创建脚本时选择；请参阅[示例脚本](README.md#triggers)。

## 完整脚本

脚本查找**同一供应商**包含该用语的更早的发票，并且只显示提示。

```python
vendor = get_field_value(document_data, "supplier_name", "")

if vendor:
    earlier = fulltext_search(
        "REVERSE CHARGE",
        search_type="match_phrase",
        doc_type="INVOICE",
        vendor_name=vendor,
        size=5
    )

    current_doc_id = document_json["doc_id"]
    earlier = [d for d in earlier if d["doc_id"] != current_doc_id]

    if earlier:
        set_field_as_invalid(
            document_data, "tax_code",
            f"Earlier invoices of this supplier mention reverse charge (for example {earlier[0]['name']}) - please check the tax code"
        )
```

## 变体：模糊搜索（可容忍 OCR 错误）

使用 `search_type="fuzzy"`，还可以找到带有 OCR 误读的文本，例如“REVERS CHARG”（最多 2 个字符的差异）。它能找到更多结果，但也会产生更多误报。

```python
earlier = fulltext_search(
    "REVERSE CHARGE",
    search_type="fuzzy",
    doc_type="INVOICE",
    vendor_name=vendor,
    size=5
)
```

## 分步说明

1. **读取**当前文档的**供应商名称**。
2. 在归档中**搜索**该用语，仅限该供应商的发票。
3. 从命中结果中**排除当前文档**。
4. 在税码上**显示提示**，让审核人员检查税务处理。脚本不会更改税码。

## 使用的函数

- [fulltext\_search()](../fulltext-search-functions.md#fulltext\_search) — 在所有文档中搜索 OCR 文本
- [set\_field\_as\_invalid()](../field-functions.md#set\_field\_as\_invalid) — 显示验证消息
