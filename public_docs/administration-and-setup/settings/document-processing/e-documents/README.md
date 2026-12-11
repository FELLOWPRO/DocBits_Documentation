# 电子文档

DocBits 会根据官方标准——**XRechnung**、**ZUGFeRD** 和 **Factur-X**——验证收到的电子发票（e-invoice），并将发现的问题转交给相应的处理人员。这些标准描述了发票文件内部的结构化数据，使发票无需手动重新录入即可处理。**电子文档**设置组（**设置 → 文档处理 → 电子文档**）包含以下页面：

* [**电子发票验证**](validation-rules/) — 选择接受哪些电子发票版本和配置文件，并为组织设置每条验证规则的严重级别。
* [**验证报告**](validation-rules/validation-report.md) — 发票未通过验证时用户会看到的内容：通俗易懂的问题说明、后续步骤，以及拒绝文档的选项。
* [**按文档类型验证**](validation-rules/validation-per-document-type.md) — 管理员可按文档类型启用验证并设置是否阻止处理，同时查看变更日志。
* [**通知路由**](notification-routing.md) — 在侧边栏中显示为**行动**；决定将哪些问题转交给哪个处理方（自动化代理）进行后续跟进。
* [**税码映射**](tax-code-mapping.md) — 导出前，将电子发票的增值税类别映射为 ERP 的税码。

这些设置共同决定收到的**电子发票中哪些情况算作问题**，以及**由谁处理**。

## 启用或停用电子发票验证 <a id="enable-or-disable-e-invoice-validation"></a>

只有在**为文档类型启用电子发票验证**后，电子文档页面才会生效。总开关位于文档类型本身。

前往**设置 → 文档处理 → 文档类型**，选择**发票**卡片上的齿轮图标（**更多设置**），然后打开**电子发票验证**卡片。

<figure><img src="../../../../.gitbook/assets/site-complete-einvoice-validation-controls-zh.png" alt="发票文档类型上的电子发票验证开关"><figcaption><p>按文档类型开启或关闭电子发票验证，并可选择通知供应商</p></figcaption></figure>

* **验证收到的电子发票**

  如果报告中有错误，发票却仍在继续处理，请检查该文档类型的**阻塞**开关。关闭此开关后，DocBits 会记录错误并继续处理发票。 [使用 KoSIT 规则验证电子发票](validation-rules/)
* **拒绝时通知供应商**

  即使关闭阻塞，也请检查此项。您可以在**行动**中指定处理各类问题的代理。 手动拒绝只保存原因，不发送邮件。联系供应商前，请确认自动验证是否已触发通知。 [通知路由](notification-routing.md)

> 此处描述的开关适用于**发票**文档类型。电子发票验证页面上的[按文档类型验证](validation-rules/validation-per-document-type.md)表格显示每种文档类型的验证状态，并让管理员还能决定未通过检查时是否阻止该文档。

也可以通过**全局快速搜索**直接跳转到此处：在 DocBits 的任意位置按 <kbd>Cmd</kbd> + <kbd>K</kbd>（Windows 和 Linux 上按 <kbd>Ctrl</kbd> + <kbd>K</kbd>），然后输入 _e-invoice_。

<figure><img src="../../../../.gitbook/assets/site-complete-einvoice-command-search-zh.png" alt="全局快速搜索跳转到电子发票验证"><figcaption><p>在快速搜索中输入 e-invoice，即可直接跳转到该开关。</p></figcaption></figure>

有关 ERP 税码转换，请参阅[将电子发票税类别映射到 ERP 税码](tax-code-mapping.md)。
