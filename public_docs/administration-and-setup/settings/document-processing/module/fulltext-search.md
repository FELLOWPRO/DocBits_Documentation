# 全文搜索

启用 **全文搜索** 后，您可以在 **仪表板** 中搜索文档正文和提取的字段。例如，输入 `total_amount > 5000`，即可查找总金额超过 5,000 的文档。

## 未启用模块时

未启用全文搜索时，仪表板搜索栏只能查询少量结构化字段。自由文本输入仅会匹配以下内容：

* `filename`
* 文档 `ID`
* `invoice_id`
* `purchase_order`

这些字段以外的内容都会被忽略。此时无法搜索文档内容，也不支持范围、运算符或智能筛选器。

## 启用模块后

启用全文搜索后，即可搜索文档中的所有提取字段，并将仪表板搜索栏升级为更丰富的查询语言。查询可以组合字段筛选条件、范围比较、逻辑运算符、相对日期和智能筛选器快捷方式。

<figure><img src="../../../../.gitbook/assets/settings-search-amount-query-zh-20270102.png" alt="中文仪表板搜索栏中输入的金额查询 total_amount > 5000 和文档内容搜索提示"><figcaption><p>在搜索栏中输入查询条件。匹配的文档数量取决于您有权查看的文档。</p></figcaption></figure>

### 按字段限定查询

在字段名称后加冒号，即可匹配特定提取字段。字段名称遵循 API 标识符约定（小写、snake\_case），适用于文档类型捕获的所有字段，包括供应商、发票元数据、行项目和自定义字段。

```
supplier_name: Acme
invoice_id: INV-1234
status: ready_for_validation
```

### 范围查询

对数字和日期字段使用比较运算符。支持开放式比较和有界范围。

```
total_amount > 5000
total_amount <= 10000
invoice_due_date between 2026-01-01, 2026-04-30
```

### 逻辑运算符

使用 `AND`、`OR` 和 `NOT` 组合子句，并用括号设置优先级。`IN` 列表可在单个字段中匹配集合中的任意值。

```
supplier_name: Acme AND total_amount > 1000
(status: ready_for_validation OR status: validated) AND invoice_date: this_month
NOT status: archived
status IN (ready_for_validation, exported)
```

### 相对日期

根据查询时间戳计算的时间表达式。可在需要日期的任何位置使用。

```
imported_on: today()
invoice_date: last_week
imported_on: this_quarter
```

### 智能筛选器

用于常见查询的单词快捷方式。可单独使用，也可作为较大表达式的一部分。

```
overdue
@User
#INV-1234
$5k+
```

* `overdue` — 已超过到期日的文档。
* `@User` — 按受派人筛选；将 `User` 替换为受派人的姓名。
* `#INV-1234` — 按文档标识符快速查找。
* `$5k+` — 查找金额大于 5,000 的文档，金额以文档所用币种计。

## 子功能

全文模块还包含两种专用搜索模式。两者都依赖已启用该模块，无法独立使用。

### 向量搜索

向量搜索会查找与查询在语义上相似的文档，而不只是词面匹配的文档。仪表板会将任何以 `vector:` 开头的查询视为向量搜索，通过文档嵌入进行搜索，并按相似度对结果排序。

```
vector: frozen food invoices
```

在 **全文搜索设置** 中，您可以单独开启或关闭 **向量索引**。禁用向量索引后，系统将停止为新文档生成嵌入，但会保留文本索引。

### AI 搜索

AI 搜索接受自然语言查询，并使用 LLM 提取结构化筛选条件，然后通过全文索引执行这些条件。请在查询前加上 `ai:`。

```
ai: invoices from Example over 1000 last quarter
```

如果您需要查找内容相似的文档，请使用向量搜索。如果您想用自然语言描述筛选条件，请使用 AI 搜索。AI 搜索没有单独的开关，而是通过现有的全文索引和向量索引执行。

在 **搜索设置** 中输入“全文”，打开 **系统与管理** → **系统许可证** → **全文搜索设置**。在 **文档索引** 中分别查看 **全文（文本）** 和 **向量索引** 的状态。

<figure><img src="../../../../.gitbook/assets/settings-search-indices-zh-20270102.png" alt="文档索引中并排显示的文档（精简版）、向量索引和全文（文本）"><figcaption><p>此例中的全文索引已完成，向量索引仍处于关闭状态。</p></figcaption></figure>

## 先决条件

* 后台需要运行 OpenSearch 服务来建立索引。
* 只有 **组织管理员** 可以启用或停用模块。
* 用户需要相应的访问权限。如果系统提示需要全文搜索模块，请让管理员检查模块状态和您的权限。

## 启用步骤

1. 打开 **设置** → **文档处理** → **模块** → **仪表盘与分析**。
2. 展开 **仪表板**，找到 **全文搜索**。如果开关已开启，请直接检查索引状态。
3. 如需首次启用，请打开开关，核对订阅信息后再确认。有关费用，请联系 DocBits 销售人员。
4. 首次启用时，系统会为所有现有文档重新建立索引。所需时间取决于文档数量。请在索引完成后再搜索历史文档。

<figure><img src="../../../../.gitbook/assets/settings-search-availability-zh-20270102.png" alt="仪表板设置中的全文搜索开关处于开启状态"><figcaption><p>此开关控制模块是否启用。请到全文搜索设置中查看索引进度。</p></figcaption></figure>

## 相关指南

* [全文搜索设置](../../log-settings/fulltext-search-settings.md)介绍如何管理索引和配置向量搜索。
* [全文搜索与向量搜索函数](../../global-settings/document-types/script/scripting-in-docbits/fulltext-search-functions.md)介绍如何在脚本中调用 `fulltext_search()` 和 `vector_search()`。
* [模块](README.md)列出了其他可选模块。
