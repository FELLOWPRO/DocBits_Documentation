# 使用 DocBits API 导入和导出数据

使用 DocBits API 导入主数据，并在收到通知后获取已处理文档的数据。您的集成程序负责发送 API 请求，并将结果传输到目标系统。API 的交互式 Swagger 文档介绍了您的 DocBits 环境中可用的操作。

## 管理员和集成商检查清单 <a id="admin-and-integrator-checklist"></a>

**DocBits 管理员**

- 确定生产或沙盒环境、组织及任何子组织、文档类型和涉及的主数据集。提供具备所需文档和主数据访问权限的专用 API 密钥，并通过获准的安全渠道交付。明确负责人、轮换和撤销安排。
- 约定 Webhook 契约和接收端点，包括身份验证、载荷、触发事件和失败处理方式。先使用非生产数据测试。仅配置约定流程所需的集成。
- 确定所需的原始或已处理文件及附件、接收系统的字段映射，以及负责监控和解决故障的人员。

**客户集成商**

- 安全保存密钥并限制其使用，避免记录凭据或文档内容。确认连接及对目标组织和子组织的访问权限。
- 实现接收程序、API 调用、字段映射、下游传输、重复处理、错误监控和恢复。记录文档 ID 和传输结果，以便核对。
- 在测试环境中验证约定的触发条件和载荷，然后使用有代表性的记录测试上传、状态、获取、文件访问、主数据导入、回读和目标系统传输。

![DocBits API 集成的准备职责](../../.gitbook/assets/api-integration-setup-zh.png)

## 开始之前 <a id="before-you-start"></a>

1. 向 DocBits 管理员获取**测试环境**的 API 基础 URL、Swagger/OpenAPI URL、[API 密钥](../../administration-and-setup/settings/global-settings/integration/api-key-management.md)和组织 ID。Webhook 和 API 请求必须使用相同的环境和组织。
2. 为集成账户授予相关文档和主数据的访问权限。将密钥保存在密钥管理系统中，不要将其写入源代码、截图或日志。
3. 打开[生产环境 Swagger](https://api.docbits.com/docs)，选择 **Authorize**，在 `X-API-KEY` 下输入 API 密钥本身，不要添加 `Bearer` 前缀，并查看各项操作的参数和响应。DocBits API 示例使用 `X-API-KEY` 请求头。如果操作或字段与下方示例不同，应以已部署版本的 Swagger 接口契约为准。
4. 与您的 DocBits 联系人约定 Webhook 目标地址和准确的通知契约。在实现接收程序之前，确认 finished 状态触发条件、传入通知的身份验证方式、文档 ID 字段、预期响应和失败处理方式。

下方示例使用 `DOCBITS_API_BASE_URL`、`DOCBITS_API_KEY` 和 `DOCBITS_ORG_ID` 环境变量，并使用 `DOC_ID` 表示通知中收到的文档 ID。请根据您的环境设置这些值。基础 URL 必须包含该环境特有的路径前缀；不要在末尾添加斜杠。

生产环境的 API 基础 URL 为 `https://api.docbits.com/prod-api`；[生产环境 OpenAPI 契约](https://api.docbits.com/prod-api/openapi.json)介绍了可用操作。其他环境请使用管理员提供的 URL。Swagger 支持交互操作：**Try it out** 开启编辑，**Execute** 会向所选环境发送真实请求。

使用只读调用确认连接和权限：

```bash
curl --fail-with-body --get "$DOCBITS_API_BASE_URL/document_type/get_document_types" \
  --data-urlencode "org_id=$DOCBITS_ORG_ID" \
  -H "X-API-KEY: $DOCBITS_API_KEY"
```

成功响应包含 `success: true` 和文档类型的 `data` 数组；请检查返回的类型和响应正文。连接成功本身并不证明您有权访问每个数据集或文档。

## 查找操作

下列路径均相对于 API 基础 URL。数据集和文档的访问取决于组织和权限。

| 方法和路径 | 必填输入 | 用途 |
| --- | --- | --- |
| `GET /document_type/get_document_types` | 已认证的密钥 | [测试连接](#before-you-start)并列出类型。 |
| `POST /document/process_documents` | 表单：`org_id`、`files` | [上传](#upload-a-document-and-check-its-status)一个或多个文件。 |
| `GET /document/status/by-id/{doc_id}` | 路径 `doc_id`，查询参数 `org_id` | [检查状态](#upload-a-document-and-check-its-status)。 |
| `GET /document/by-id/{doc_id}` | 路径 `doc_id`，查询参数 `org_id` | [获取提取数据](#export-receive-a-notification-and-retrieve-a-document)。 |
| `GET /master_data_lookup/get_dataset_types` | 已认证的密钥 | [列出数据集](#import-send-supplier-and-purchase-order-data)。 |
| `GET /master_data_lookup/get_dataset_fields` | 查询参数 `dataset_name` | [查看字段](#import-send-supplier-and-purchase-order-data)。 |
| `POST /master_data_lookup/import_data` | 表单 `data_type`，以及 `file` 或 `csv_data` 中的 CSV | [导入主数据](#import-send-supplier-and-purchase-order-data)。 |
| `GET /master_data_lookup/get_data` | 查询参数 `data_type` | [读取一页数据](#read-back-and-reconcile)。 |
| `GET /master_data_lookup/download_csv` | 查询参数 `data_type`，设置 `delimiter` | [下载 CSV](#read-back-and-reconcile)。 |
| `GET /resource/document/{doc_id}/{filename}` | 路径 `doc_id`、`filename`；用于身份验证的查询参数 `token` | [获取文件](#export-receive-a-notification-and-retrieve-a-document)。 |

## 上传文档并检查状态 <a id="upload-a-document-and-check-its-status"></a>

上传是单独的入站流程。使用获准的测试 PDF `invoice.pdf` 发送 multipart 请求。上传更多文件时重复使用 `files`。`org_id` 和 `files` 为必填项；可选的 `sub_org_id` 必须属于该组织。

```bash
curl --fail-with-body --request POST \
  "$DOCBITS_API_BASE_URL/document/process_documents" \
  -H "X-API-KEY: $DOCBITS_API_KEY" \
  -F "org_id=$DOCBITS_ORG_ID" \
  -F "files=@invoice.pdf;type=application/pdf"
```

响应是按文件列出的结果列表；请保存每个返回的 `doc_id`，并检查每个结果中的错误。返回的 ID 标识已提交的文档，并不表示处理或导出已经完成。重试时，`X-Idempotency-Key` 提供**尽力而为**的重复保护，而非恰好执行一次的保证：OpenAPI 契约描述的是基于 Redis、保护失效时仍继续处理的实现。请跟踪提交，并在重新发送之前调查不确定的结果。

要检查已知 ID 而不获取完整提取数据：

```bash
curl --fail-with-body --get \
  "$DOCBITS_API_BASE_URL/document/status/by-id/$DOC_ID" \
  --data-urlencode "org_id=$DOCBITS_ORG_ID" \
  -H "X-API-KEY: $DOCBITS_API_KEY"
```

成功响应的简化结构如下；实际状态和文件名取决于文档：

```json
{"success": true, "status": "<status>", "name": "<filename>", "is_locked": false}
```

文档不存在时可能返回 `{"success": false, "message": "No record found"}`。同时检查响应正文和 HTTP 状态。仅按约定频率轮询，并在出错或超时时停止或升级处理。不要将文档改为 finished 作为接收确认。

## 导出：接收通知并获取文档 <a id="export-receive-a-notification-and-retrieve-a-document"></a>

![Webhook 通知和文档获取流程](../../.gitbook/assets/api-integration-export-zh.png)

**区分两种 Webhook 流程。** 已配置的 DocBits 导出 Webhook 可以在导出过程中以 JSON 发送转换后的文档数据；它并不自动等同于仅包含 ID 的 finished 状态通知。它可能在最终进入 finished 状态之前执行。请及时接收并确认请求，将工作加入异步队列，不要在请求内等待 finished：导出可能需要收到您的响应才能完成。对于包含 ID 的 finished 状态通知，请与 DocBits 约定并配置具体的触发条件和载荷。不要假定标准导出 Webhook 采用该契约。管理操作 `POST /export-configurations/webhook` 属于单独的配置契约；使用前请在 Swagger 中查看其结构定义和权限。

通知用于提示您的集成程序获取文档。对于已完成文档的处理流程，请配置约定的 Webhook，并使用通知提供的文档 ID。必须针对您的配置确认准确的 JSON 结构和投递行为；不要假定通知本身包含提取数据或文档文件。

1. 按照约定的契约接收通知并验证其身份。提取文档 ID，并将其与事件一起记录，以便排查问题。
2. 使用文档 ID 和组织 ID 获取文档。通过程序构建请求时，请对参数值进行 URL 编码：

   ```bash
   curl --fail-with-body --get \
     "$DOCBITS_API_BASE_URL/document/by-id/$DOC_ID" \
     --data-urlencode "org_id=$DOCBITS_ORG_ID" \
     -H "X-API-KEY: $DOCBITS_API_KEY"
   ```

3. 在您环境的 Swagger 中查看响应，并将提取的头部字段、表格、文档类型和状态与 DocBits 中的文档进行比较。只有返回的状态是预期的 finished 状态时，才继续执行已完成文档的导出；请调查意外的状态。映射接收系统需要的字段。检查响应正文中的错误，包括 HTTP 状态为 200 时出现的 `success: false`。仅有成功的 HTTP 响应并不能证明向下游的传输已经成功。
4. 如需文档文件，请在 Swagger 中查看 `GET /resource/document/{doc_id}/{filename}`。它接收 `token`、`org_id` 和可选的 `download` 查询参数，并返回文件流。此路由使用与 API 密钥请求头认证相同的令牌验证器来验证查询令牌；该文件路由不会单独读取 `X-API-KEY` 请求头。请与 DocBits 确认您环境接受的凭据和准确文件名。使用获准的令牌和文件名测试时，请设置 `DOCBITS_FILE_TOKEN`，并将 `DOCBITS_FILENAME` 导出为环境变量，然后在构建 URL 之前对路径部分进行 URL 编码：

   ```bash
   ENCODED_FILENAME=$(python3 -c 'import os, urllib.parse; print(urllib.parse.quote(os.environ["DOCBITS_FILENAME"], safe=""))')
   curl --fail-with-body --get \
     "$DOCBITS_API_BASE_URL/resource/document/$DOC_ID/$ENCODED_FILENAME" \
     --data-urlencode "org_id=$DOCBITS_ORG_ID" \
     --data-urlencode "token=$DOCBITS_FILE_TOKEN" \
     --data-urlencode "download=true" \
     --output downloaded-document
   ```

   查询凭据可能出现在客户端进程参数、代理日志、浏览器历史记录和监控系统中；请限制访问并进行脱敏。确认哪个文件代表原始或已处理文档，以及是否需要附件。实现可能尝试其他文件路径，因此请验证返回内容，不要仅根据请求的文件名推断文件来源。
5. 将数据和文件传输到目标系统，并使用 DocBits 文档 ID 记录结果。确保接收程序和下游传输能够处理重复通知；重复传输之前，检查目标系统中是否已存在该文档。

使用一个已知处于 finished 状态的文档进行端到端测试。比较 DocBits、Webhook、API 响应和目标系统中的 ID 及提取值。还应测试文档不存在或无访问权限、目标系统临时故障以及重复通知的情况。约定如何识别并恢复遗漏或失败的通知；不要假定 DocBits 具有某种特定的重试策略。

## 导入：发送供应商和采购订单数据 <a id="import-send-supplier-and-purchase-order-data"></a>

![主数据导入和验证流程](../../.gitbook/assets/api-integration-import-zh.png)

主数据导入以 multipart 表单数据接收 CSV。调用系统负责提供数据；在此流程中，DocBits 不会主动从源系统拉取数据。导入使用与已认证 API 密钥关联的组织；在权限允许时，可以通过可选的 `sub_org_id` 选择子组织。在 Swagger 中查找 `POST /master_data_lookup/import_data`，并检查您环境中的结构定义和支持的类型。

| 表单字段 | 用途 |
| --- | --- |
| `data_type` | 选择 `supplier` 或 `purchase_order`。 |
| `file` | 要导入的 CSV 文件。使用文件时，请将 `csv_data` 留空：非空的 `csv_data` 优先于文件。 |
| `delimiter` | CSV 分隔符：`,` 或 `;`。请与文件使用的分隔符保持一致。 |
| `replace_all` | 默认值为 `false`。`true` 会在导入前删除所选类型的现有数据；对于供应商和采购订单，这可能影响组织中已有的记录。不要将其用于增量导入。 |
| `on_conflict` | 默认值为 `REPLACE`；在支持的情况下，`IGNORE` 跳过已有记录。这并不能阻止 `replace_all=true` 时的删除行为。请确认已部署版本中的实际行为。 |
| `sub_org_id` | 可选的子组织范围。请与管理员确认预期范围和访问权限。 |

首先查询可用的数据集和字段。例如，列出数据集，然后查看供应商数据集：

```bash
curl --fail-with-body --get "$DOCBITS_API_BASE_URL/master_data_lookup/get_dataset_types" \
  -H "X-API-KEY: $DOCBITS_API_KEY"
curl --fail-with-body --get "$DOCBITS_API_BASE_URL/master_data_lookup/get_dataset_fields" \
  --data-urlencode "dataset_name=supplier" \
  -H "X-API-KEY: $DOCBITS_API_KEY"
```

如果涉及子组织，请在适用的 GET 请求中添加 `--data-urlencode "sub_org_id=$DOCBITS_SUB_ORG_ID"`，并在导入中加入 `-F "sub_org_id=$DOCBITS_SUB_ORG_ID"`。请在您自己的环境中确认数据集名称、字段映射和权限。

### 设计供应商和订单数据流 <a id="design-the-supplier-and-order-feed"></a>

首先定义稳定的标识符，以及每个源字段到 DocBits 的映射。先导入供应商，再导入订单，并确认相应供应商已存在。与 DocBits 管理员约定在您的配置中订单的 `supplier_id` 如何引用供应商；不要假定源 ERP 标识符会自动匹配。典型映射计划如下：

| 源值 | 供应商 CSV | 采购订单 CSV | 集成检查 |
| --- | --- | --- | --- |
| 供应商标识符 | `supplier_number` | `supplier_id` | 导入订单之前，在 DocBits 中确认标识符关系。 |
| 供应商名称 | `supplier_name` | `supplier_name` | 名称应与所识别的供应商保持一致。 |
| 公司/客户标识符 | `customer_number` | 按约定的映射填写 | 保持组织和公司范围一致。 |
| 订单标识符 | — | `purchase_order_number` | 使用稳定值，并在每条明细中重复填写。 |
| 明细标识符 | — | `line_number` | 为每条订单明细使用稳定且不同的值。 |
| 物料、数量、单位和价格 | — | `item_id`、`quantity`、`unit_of_measure`、`unit_price` | 映射源单位和小数，并在 DocBits 中验证匹配。 |

首次加载时，先测试小批次、验证记录，然后通过可控批次扩大范围。定期更新时，使用 `replace_all=false` 发送已更改的记录，并明确选择冲突处理行为。`REPLACE` 不是部分 PATCH：导入器根据所提供行设置映射值，因此省略的字段可能会将现有值覆盖为空值。更新时发送完整的约定记录，并在已部署版本上测试。此导入器不会自动删除后续 CSV 中省略的现有采购订单明细；请为删除或关闭的明细约定并测试单独的生命周期策略。增量更新应避免使用 `replace_all=true`：它会在加载之前删除所选现有数据集，即使同时使用 `IGNORE` 也一样。

先使用一个已获批准的小型测试文件。例如，将以下内容保存为 `suppliers.csv`，并将虚构值替换为合适的测试数据：

```csv
customer_number,supplier_number,supplier_name,country_code
TEST-CUSTOMER,SUP-001,Example Supplier,DE
```

以增量导入方式发送该文件：

```bash
curl --fail-with-body --request POST \
  "$DOCBITS_API_BASE_URL/master_data_lookup/import_data" \
  -H "X-API-KEY: $DOCBITS_API_KEY" \
  -F "data_type=supplier" \
  -F "file=@suppliers.csv;type=text/csv" \
  -F "delimiter=," \
  -F "replace_all=false" \
  -F "on_conflict=REPLACE"
```

对于采购订单，请创建单独的 CSV 文件，例如 `purchase-orders.csv`。每一行代表一条订单明细。每个订单的第一行提供头部字段值；请在每条明细中重复相同的订单号并保持头部值一致。以下字段仅用于说明，并非完整的生产环境映射：

```csv
purchase_order_number,supplier_id,supplier_name,line_number,item_id,description,quantity,unit_of_measure,unit_price,currency
PO-001,SUP-001,Example Supplier,10,ITEM-001,Example item,2,EA,12.50,EUR
PO-001,SUP-001,Example Supplier,20,ITEM-002,Second item,1,EA,5.00,EUR
```

使用以下请求发送采购订单：

```bash
curl --fail-with-body --request POST \
  "$DOCBITS_API_BASE_URL/master_data_lookup/import_data" \
  -H "X-API-KEY: $DOCBITS_API_KEY" \
  -F "data_type=purchase_order" \
  -F "file=@purchase-orders.csv;type=text/csv" \
  -F "delimiter=," \
  -F "replace_all=false" \
  -F "on_conflict=REPLACE"
```

请查阅 [CSV 字段参考](../importing-supplier-and-purchase-order-data-into-docbits-from-csv-files.md#csv-specifications-for-purchase-order)，并获取适用于您组织的完整字段映射，尤其是供应商标识符、单位、状态和明细行标识符。在自动执行更多导入之前，请在 DocBits 中验证创建的订单头部及每条明细。

对于包含两条明细的新采购订单，实现会将头部和两条明细计为三条插入记录。导入返回 JSON 成功标志和消息，例如新增一条供应商记录时：`{"success": true, "message": "Record(s) inserted: 1,  updated: 0 successfully"}`；数量包含在消息中。同时检查响应正文和 HTTP 状态，包括成功标志、错误以及插入/更新数量。在 DocBits 中检查实际供应商或采购订单及其明细，然后再次执行一次受控导入，验证所选冲突处理方式的行为。保留源系统标识符并比较记录数量，以便调查失败或不完整的批次。只有在验证映射和更新行为之后，才应在客户的集成程序中安排后续导入。

### 回读并核对 <a id="read-back-and-reconcile"></a>

获取第一页供应商记录；使用 `purchase_order` 查看订单。按每页大小增加 `skip`，直到检查完所有相关页面。使用与导入相同的组织，以及适用时的子组织。比较稳定 ID 和实际字段，而不只是行数。在您环境的 Swagger 中确认过滤方式和响应结构；主数据读取可能使用缓存。

```bash
curl --fail-with-body --get "$DOCBITS_API_BASE_URL/master_data_lookup/get_data" \
  --data-urlencode "data_type=supplier" \
  --data-urlencode "skip=0" \
  --data-urlencode "limit=10" \
  -H "X-API-KEY: $DOCBITS_API_KEY"
```

如需 CSV 快照，以下操作会将响应写入本地文件；请选择合适的数据集和分隔符。已检查的实现将此导出限制为 100,000 条记录。更大范围的核对请使用分页的 `get_data`。在将文件作为核对证据之前，请检查内容和范围：

```bash
curl --fail-with-body --get "$DOCBITS_API_BASE_URL/master_data_lookup/download_csv" \
  --data-urlencode "data_type=supplier" \
  --data-urlencode "delimiter=," \
  -H "X-API-KEY: $DOCBITS_API_KEY" \
  --output suppliers-export.csv
```

## 故障排查 <a id="troubleshooting"></a>

| 现象 | 检查内容 |
| --- | --- |
| 身份验证或访问错误 | 基础 URL、环境、密钥、组织和权限；在 Swagger 中确认该操作的身份验证方式。 |
| 找不到文档 | 通知中的 ID、组织、环境和文档访问权限。 |
| CSV 被拒绝或仅检测到一列 | 文件编码、列标题名称和所选分隔符。发送文件时，请将 `csv_data` 留空。 |
| 导入已被接受，但数据缺失或不符合预期 | 响应正文和数量、组织/子组织、字段映射及冲突设置；在 DocBits 中检查记录。 |
| 已收到通知，但目标系统为空 | 通过文档 ID 关联记录；分别检查获取、映射和向目标系统传输的过程。 |

请求支持时，请提供环境、操作、时间戳、文档或批次标识符，以及已去除敏感信息的错误响应。不要分享 API 密钥或未脱敏的敏感文档数据。集成实施和协助以双方约定的服务范围为准。

## 验证范围

操作路径和参数已与发布的生产 OpenAPI 契约及实现进行核对。示例尚未使用真实凭据在客户组织中执行；请在测试环境中验证凭据、权限、Webhook 行为和文件选择。
