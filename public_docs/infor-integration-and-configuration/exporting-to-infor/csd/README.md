# Infor CSD 集成

Infor CSD 指 **Infor CloudSuite Distribution**，其文档也使用 **Distribution SX.e** 名称。本指南适用于基于 ION/BOD 的发票集成。

<figure><img src="../../../.gitbook/assets/ln-csd-integration-overview-zh.png" alt="示意图：主数据进入 DocBits，发票发送至 LN 或 CSD，供应商门户使用单独定义的接口。"><figcaption><p>通用示意图。必须针对约定的环境验证接口及接收方的业务结果。</p></figcaption></figure>

## 范围与前提条件

CSD 向 DocBits 提供约定的 vendor、采购订单及收货数据。DocBits 通过已批准的 ION 转换发送已验证发票。[供应商 BOD 导入指南](../../importing-customer-master-data/importing-via-the-api/supplier-bod.md)说明 DocBits 接收接口；请确认 CSD 实际发布的文档及其映射。

本指南涉及的导出类型没有单独的 CSD 选项。不要仅因 CSD 同属 Infor 而选择 M3 或 LN。确认公司、组织及子组织、现有 vendor、映射、接收端、IDM 使用情况和错误处理方式。

## 配置与验证

1. 准备 [ION 端点](../creating-an-ion-api-endpoint.md)、[凭据](../creating-an-ion-api-file.md)及 [BOD 映射](../creating-a-bod-mapping-file.md)。
2. 配置从 DocBits 经约定转换到 CSD 的流程。`CaptureDocument` 不会自动成为 CSD 发票。
3. 在**设置 → 文档处理 → 导出**中选择 **Infor ION**，若包含 IDM 则选择 **Infor IDM + ION BOD**。提供正确的凭据与映射。
4. 保存及激活前核对目标。测试一张非生产发票，检查 **Vendor Invoice Center Entry** 中的记录，以及 DocBits、ION 和所用 IDM 的结果。

## 无采购订单的发票

CSD 的 **Vendor Setup → eCommerce → Process Invoice Settings** 下有 **Allow Invoices Without Purchase Orders** 设置。禁用时，无订单发票可能被拒绝，且不生成 Vendor Invoice Center Entry 记录。如果存在 ship-from 记录，其设置优先。更改前请与 CSD 管理员确认业务流程；参阅 [Infor 字段说明](https://docs.infor.com/csdis/latest/en-us/useradminlib_csd_cloud/sxepgov/tfq1503926051241.html)。

还应核对发票类型、科目与维度。按照[检查清单](../integration-checklist.md)验证，并在重试前检查 ERP 结果。

## 供应商门户

发票集成本身不提供通过门户创建或更新 vendor 的能力。参阅[供应商门户与 Infor CSD](../../../administration-and-setup/settings/supplier-setting/export-configuration-for-supplier-portal-for-csd.md)。

[Infor LN 和 CSD 导出映射](../export-mapping-for-ln-and-csd.md)
