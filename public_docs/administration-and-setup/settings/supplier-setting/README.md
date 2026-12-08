# 供应商设置

**Settings** 中的 **Supplier Settings** 组用于配置供应商门户：供应商如何注册、他们看到什么、收到哪些电子邮件、他们的数据如何到达您的 ERP 系统，以及您的哪些员工管理哪些供应商。供应商门户投入使用后，该组对管理员可用；整体流程请参阅[供应商门户](../../setup/supplier-portal/README.md)。

请从 **设置 → Supplier Settings** 打开。

| 页面 | 您配置的内容 |
| --- | --- |
| [供应商常规设置](supplier-general-settings.md) | 供应商邀请的附加字段、注册状态工作流以及谁批准每个状态、供应商 ID 分组、门户徽标、政策和隐私声明，以及注册的参考文档。 |
| [电子邮件模板](editing-email-templates.md) | 供应商门户发送给供应商的电子邮件的措辞和版式。 |
| [供应商布局](supplier-layout.md) | 供应商和您内部的供应商管理员工看到的表单：显示哪些字段，以及哪些字段为必填、只读或隐藏。 |
| [导出配置](export-configuration-for-supplier-portal-for-m3.md) | 门户中的供应商数据如何写入您的 ERP 系统。 |
| [供应商权限](supplier-permissions.md) | 供应商组，以及您的哪些用户映射到哪些供应商组。 |

新设置的典型顺序：先定义供应商组和用户映射，再调整布局和常规设置，然后调整电子邮件模板，最后使用测试供应商检查导出配置。

## Infor LN 与 Infor CSD

请参阅[供应商门户与 Infor LN](export-configuration-for-supplier-portal-for-ln.md)和[供应商门户与 Infor CSD](export-configuration-for-supplier-portal-for-csd.md)。导入供应商和导出发票，与通过门户在 ERP 中创建或更新供应商是不同的流程。
