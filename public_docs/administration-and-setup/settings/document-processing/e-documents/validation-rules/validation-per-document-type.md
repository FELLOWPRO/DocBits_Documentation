# 按文档类型验证

管理员可针对每种文档类型决定 DocBits 是否验证收到的电子发票，以及检查未通过时是否阻止该文档。每项更改都会经过确认并写入[变更日志](validation-change-log.md)。

> 只有**组织管理员**可以更改这些设置。

## 表格

前往**设置 → 文档处理 → 电子文档 → 电子发票验证**。**规则和政策**选项卡首先显示 **Validation for each document type** 表格。

<figure><img src="../../../../../.gitbook/assets/einvoice-validation-settings-zh-20261104.png" alt="按文档类型设置验证与阻止处理"><figcaption><p>带有已启用和阻塞开关的表格。</p></figcaption></figure>

表格有四列：**Document Type**、**已启用**、**阻塞**和 **Accepted Versions And Profiles**。文档类型以其显示名称显示，例如发票或贷项通知单。

| 开关         | 功能                                                                                                                                                                                                         |
| ------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| **已启用**   | DocBits 会验证此文档类型的每份收到的电子发票，并保存[验证报告](validation-report.md)。                                                                                                                        |
| **阻塞**     | 严重级别为错误的校验问题会停止该文档，其状态变为 **Error**。关闭阻塞后，DocBits 会保存报告并继续处理该文档。只有在**已启用**开启时，才能开启**阻塞**。 |

两个开关都显示 **On** 或 **Off**。**Accepted Versions And Profiles** 列显示适用于该文档类型的已接受 XRechnung 版本和 ZUGFeRD / Factur-X 规范配置，具体设置见[验证设置和接受的版本](validation-setup.md)。如果某种文档类型设有子类型设置，表格中会在旁边显示说明“Subtype settings override this policy.”。

何时更改：对经常以电子发票形式到达的文档类型，请开启**已启用**。当您信任这些规则，并希望在无效发票进入流程之前将其拦截时，再开启**阻塞**。**阻塞**的风险：有错误的发票在被更正或被拒绝之前不会被处理，因此如果不确定，请先关闭**阻塞**（参见设置向导中的 **Migration / Testing**）。

## 更改设置

1. 选择要更改的开关。
2. DocBits 会显示 **Confirm validation change**，其中包含文档类型和更改内容，例如 _Invoice: Blocking → On_，以及一行说明将会发生什么，例如“New documents of this type are checked.”。

<figure><img src="../../../../../.gitbook/assets/einvoice-validation-confirm-zh.png" alt="“Confirm validation change”对话框"><figcaption><p>每项更改都需要确认</p></figcaption></figure>

3. 阅读说明：**Already saved reports do not change.** 此更改仅适用于新的检查，包括重新启动文档处理时执行的检查。
4. 选择 **Confirm change**，或选择 **Cancel** 以保留原设置。

如果您没有相应权限，DocBits 会提示需要组织管理员，且不会进行任何更改。

## 相关页面

* [电子发票验证](./)
* [变更日志](validation-change-log.md)
* [验证设置和接受的版本](validation-setup.md)
* [验证报告](validation-report.md)
* [启用或停用电子发票验证](../#enable-or-disable-e-invoice-validation)
