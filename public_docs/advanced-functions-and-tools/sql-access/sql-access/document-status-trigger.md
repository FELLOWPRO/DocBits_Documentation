# 文档状态触发器

## 表 `public.document_status_trigger`

### 列

* `id`：内部字段
* `org_id`：组织 ID
* `trigger_doc_type`：内部字段
* `trigger_doc_status`：内部字段
* `trigger_url`：内部字段
* `is_active`：布尔值
* `created_by`：整数
* `created_on`：带时区的时间戳
* `last_modified_on`：带时区的时间戳
* `is_deleted`：布尔值

### 分析与说明

## `public.document_status_trigger` 表的技术文档

### 简介

`public.document_status_trigger` 表用于管理和跟踪组织内文档的状态。该表似乎用于处理与文档处理相关的触发器，可能应用于工作流系统。它记录文档类型及其状态变更信息，并可通过指定的 URL 触发操作或工作流。

### 列说明

#### id

* **含义**：此列存储表中每条记录的唯一标识符。
* **作用**：主键。
* **典型内容**：UUID 字符串，例如 `8103b700-c03c-40cb-9322-e9e1ddbe0cb1`。

#### org\_id

* **含义**：表示组织的唯一标识符。
* **作用**：外键，关联到组织实体。
* **典型内容**：UUID 字符串，例如 `23f3d697-7411-4c95-981d-faf089d266be`。

#### trigger\_doc\_type

* **含义**：指定与触发器关联的文档类型。
* **作用**：指示文档类型的描述性字段。
* **典型内容**：文档类型名称，例如 `INVOICE`。

#### trigger\_doc\_status

* **含义**：表示激活触发器的特定文档状态。
* **作用**：描述文档状态的字段。
* **典型内容**：状态描述，例如 `approved_pending_second_approval`。

#### trigger\_url

* **含义**：当文档状态满足特定条件时触发的 URL。
* **作用**：用于工作流自动化的技术字段。
* **典型内容**：URL，例如 `https://test-wf-stage.workflow.polydocs.io/webhook/3c3ab41b-a1d9-40a9-8e33-2968d33c989e/webhook`。

#### is\_active

* **含义**：表示触发器当前是否处于启用状态。
* **作用**：用于管理触发器状态的技术字段。
* **典型内容**：布尔值 `True` 或 `False`。

#### created\_by

* **含义**：标识创建该记录的用户。
* **作用**：关联到用户实体的外键。
* **典型内容**：整数用户 ID，例如 `1`。

#### created\_on

* **含义**：记录创建时间的时间戳。
* **作用**：用于审计和跟踪变更的技术字段。
* **典型内容**：带时区的时间戳，例如 `2022-09-16 07:26:55 UTC`。

#### last\_modified\_on

* **含义**：记录最后修改时间的时间戳。
* **作用**：用于审计和跟踪变更的技术字段。
* **典型内容**：带时区的时间戳；如果未修改，则可能为 `None`。

#### is\_deleted

* **含义**：标记该记录是否被视为已删除或未启用。
* **作用**：用于软删除的技术字段。
* **典型内容**：布尔值 `True` 或 `False`。

此表为在组织的工作流系统中管理文档状态及相关触发器提供了结构化方式，确保文档在不同状态间流转时可以自动执行相应操作。

**相关指南** · [public.document_log](public.document_log.md) · [SQL 访问](README.md)
