# 供应商门户与 Infor CSD

[Infor CSD 发票集成](../../../infor-integration-and-configuration/exporting-to-infor/csd/README.md)使用现有供应商。向 DocBits 导入数据或向 ERP 发送发票，不等于通过门户创建或更新 ERP 供应商记录。

## 标准模板范围

[M3 模板](export-configuration-for-supplier-portal-for-m3.md)使用 `CRS620MI` 等 MI 程序和 M3 操作，并不是可直接用于 CSD 供应商创建或更新的映射。更改 URL 或使用发票映射不能替代供应商接口。

## 定义 ERP 回写

请记录并批准：

1. 目标公司、传输方式，以及支持的创建和更新操作。
2. 触发回写的门户审批状态，以及后续变更的处理方式。
3. 所需标识、名称、地址、联系人、税务及付款数据映射。
4. 标识分配系统、重复记录规则，以及创建与更新的判定。
5. ERP 响应、返回标识的存储，以及与正常导入流程的核对。
6. 错误处理责任，以及回写失败对审批状态的影响。

在非生产环境验证创建、后续修改和拒绝请求，并比较 ERP 记录与 DocBits 供应商。接口尚未约定并验证前，请在 ERP 中维护供应商，再导入 DocBits。
