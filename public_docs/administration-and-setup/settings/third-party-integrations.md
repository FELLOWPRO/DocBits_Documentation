# 第三方集成

通过**第三方集成**，您可以将 DocBits 连接到 Infor ION 和 Vertex Tax 等外部系统。只有组织管理员可以修改连接。

打开**设置**，在侧边栏的**系统与管理**下选择**第三方集成**。每项集成都有一张单独的卡片。选择**添加集成**即可查看可用的集成类型，以及哪些类型已经建立了连接。

<figure><img src="../../.gitbook/assets/third-party-integrations-infor-sidebar-zh.png" alt="侧边栏中“集成和单点登录”下方的“第三方集成”已选中" width="242"><figcaption></figcaption></figure>

## Infor ION

选择 **Infor ION**。DocBits 通过 Infor ION API Gateway 读取 Infor M3、LN 或 CSD 等 ERP 系统中的数据，也可以在 Infor Document Management (IDM) 中查找文档。**连接名称**为选填项。建议使用团队容易识别的名称，例如 `Infor PROD`。

### 选择连接类型

在 **How should DocBits connect to Infor?** 下选择 DocBits 访问 Infor 时使用的身份验证方式。

| 连接类型 | 前提条件 | 身份验证方式 |
|---|---|---|
| **Infor APIs** | Infor API Gateway | 整个组织共用一个服务账户 |
| **Infor MCP servers** | Infor Velocity Suite | 每位用户使用自己的 Infor 账户 |

卡片上会显示当前使用的连接类型。一次只能启用一种类型。切换后，点击**保存**才会生效。DocBits 会保留原有配置，方便您以后切换回来。

### 配置 Infor API

1. 根据需要填写连接名称。
2. 将 Infor ION API 提供的 `.ionapi` 文件拖到**证书**区域，或点击该区域选择文件。DocBits 只接受此扩展名的文件。文件会发送到服务器，页面不会显示文件内容。您可以稍后替换或删除文件。
3. 在 **Infor systems** 下启用需要查询的系统。
   * **Infor LN** 支持查询订单、收货记录、物料和业务伙伴。
   * **Infor M3** 支持查询订单、交货记录、物料和供应商。
   * **Infor Document Management (IDM)** 可与上述任一系统配合使用，支持查询文档详情。
4. 为每个已启用的系统填写公司信息。如果使用 M3，请根据需要填写分部。CSD 公司标识符最多可包含八个字母或数字。要删除已保存的值，请清空字段并保存更改。
5. 先点击**保存**，再点击**测试连接**。测试使用上次保存的配置。

已有的 **Infor CSD**（CloudSuite Distribution，原名 SX.e）连接仍然有效。目前尚不支持逐个启用 CSD 的 API。

**连接状态**卡片会显示连接是否正常、等待测试、出现错误或尚未配置。您还可以查看 Infor 租户、主机、上次测试时间和凭据加密状态。如果服务器没有加密密钥，DocBits 会以明文形式存储凭据。密钥可用后，下次保存连接时，DocBits 会对凭据进行加密。

### 选择允许读取的 API

如果您更改了 **Infor systems** 下的选择，请点击**保存**刷新**可用的API**列表。默认情况下，所有 API 均处于关闭状态。每个 API 都标有风险等级，分为低、中、高三级。高风险 API 可以读取价格、付款信息等敏感数据，请仅在需要时启用。

**每次打开或关闭 API 开关时，系统都会立即保存更改。** 无需点击**保存**。DocBits 使用连接的服务账户以只读方式访问数据。组织管理员可以通过 DocBits 的 MCP 接口查询这些数据。

<figure><img src="../../.gitbook/assets/third-party-integrations-infor-apis-zh.png" alt="“可用的API”区域说明了只读权限，并提示每次切换开关都会立即保存" width="800"><figcaption></figcaption></figure>

### 配置 Infor MCP 服务器

选择 **Infor MCP servers**，然后从 Infor 环境提供的服务器中启用所需的服务器。

* **Infor LN** 支持查询订单、物料和业务伙伴。
* **Infor M3** 支持查询 M3 数据。请先在 Infor 中启用相应的工具。
* **Infor IDM** 支持搜索文档。

点击**保存**。每位用户使用自己的 Infor 账户登录，无需提供 `.ionapi` 文件。

### 删除连接

点击**删除**将清除 Infor API 的凭据和设置。要再次使用该连接，必须重新配置。如果组织使用 Infor MCP 服务器，这些服务器将继续运行。

## Vertex Tax

打开**设置** → **第三方集成** → **Vertex Tax**，然后按照[验证 Vertex Tax](global-settings/document-types/more-settings/vertex-tax-verification.md) 页面上的说明操作。
