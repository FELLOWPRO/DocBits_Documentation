# IDM ACL Updater

## 概述

Infor IDM 中的 ACL（访问控制列表）定义了谁可以查看或处理某份文档。IDM ACL Updater 模块管理 DocBits 导出到 Infor IDM 的文档的 ACL。它保存一个映射：从 Infor 文档类型及其旧 ACL 状态映射到新的 ACL 状态，使导出的文档获得正确的访问权限。

例如，某个映射可以规定：带有 ACL 状态“A”的某一 IDM 文档类型的文档，在导出后获得状态“B”（这些值仅为示意；请使用您的 IDM 中定义的 ACL 名称）。

## 激活说明

要激活 IDM ACL Updater 模块：

1. 前往**设置 → 文档处理 → 模块 → Document Integration**（侧边栏分组**文档处理**）。
2. 在 **Document Type** 部分，开启 **IDM ACL Updater**。
3. 选择要使用的 **ION-Mapping File**。

使用设置搜索可以快速找到该条目：输入 `IDM ACL`。

<figure><img src="../../../../.gitbook/assets/idm-acl-updater-module-en.png" alt="Document Integration 设置，IDM ACL Updater 开关已开启，显示 ION-Mapping File 字段和 ACL 映射表"><figcaption><p><em>图示语言 · 英语</em> — 该模块位于 Document Integration 的 Document Type 部分。开启后，会显示 ION-Mapping File 字段和映射表。</p></figcaption></figure>

### 添加 ACL 信息

开关下方的表格列出了组织已有的映射。它有 **Infor-Doctype**、**Old-ACL** 和 **New-ACL** 列，每行都有一个删除操作。

要添加映射，请选择 **Add** 并填写对话框：

* **IDM Document Type**
* **Current IDM ACL status**
* **New IDM ACL status**

选择 **Save** 保存映射，或选择 **Cancel** 关闭对话框而不保存。

{% hint style="warning" %}
错误的映射会使导出的文档在 Infor IDM 中获得错误的访问权限。请先用非关键文档类型测试映射。
{% endhint %}

<figure><img src="../../../../.gitbook/assets/idm-acl-mapping-dialog-en.png" alt="Add IDM ACL Mapping 对话框，包含 IDM Document Type、Current IDM ACL status 和 New IDM ACL status 字段，以及 Cancel 和 Save 按钮"><figcaption><p><em>图示语言 · 英语</em> — 在 Add IDM ACL Mapping 对话框中输入新的映射。</p></figcaption></figure>

**相关指南** · [模块](README.md)
