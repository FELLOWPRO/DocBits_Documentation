# Infor LN 集成

DocBits 可从 LN 导入供应商及采购订单，并向 LN 导出发票。通过门户回写供应商属于单独的集成。

<figure><img src="../../../.gitbook/assets/ln-csd-integration-overview-zh.png" alt="示意图：主数据进入 DocBits，发票发送至 LN 或 CSD，供应商门户使用单独定义的接口。"><figcaption><p>通用示意图。必须针对约定的环境验证接口及接收方的业务结果。</p></figcaption></figure>

## 数据流与前提条件

按照 [LN 导入指南](../../importing-customer-master-data/ln/suppliers-and-purchase-orders/README.md)导入现有数据，并根据流程需要包含收货数据。确认环境、财务公司及物流公司、DocBits 组织及子组织、供应商标识。检查币种、税、科目、维度以及订单、行和收货引用。

## 配置发票

1. 在目标组织打开**设置 → 文档处理 → 导出**，选择正确的文档类型和子组织。
2. LN API 路径使用 **Infor IDM + LN**，提供 ION 凭据、IDM 映射及 LN 映射。其操作为 `ExternalInvoiceRegistration`；参阅[映射示例](example-export-ln/README.md)。
3. BOD 路径使用 **Infor ION** 或 **Infor IDM + ION BOD**，提供已批准的 BOD 映射及 LN 接收流程。参阅 [LN 配置](ln-configuration.md)。
4. 核对并保存。使用非生产发票测试，检查 DocBits、所用的 ION/IDM 以及 LN 中的结果。

LN API 映射与 BOD 映射不能互换。[检查清单](../integration-checklist.md)涵盖字段、验收及诊断。HTTP 500 可参考 [LN 错误指南](../../../overview-and-basics/faq/infor-ln-ln-integration/export-error-error-exporting-document-to-ln.-status-code-500/README.md)。

## 供应商门户

导出发票不会创建供应商。M3 模板调用 `CRS620MI` 等 M3 程序，修改 URL 不会使其成为 LN 接口。参阅[供应商门户与 Infor LN](../../../administration-and-setup/settings/supplier-setting/export-configuration-for-supplier-portal-for-ln.md)。

[Infor LN 和 CSD 导出映射](../export-mapping-for-ln-and-csd.md)
