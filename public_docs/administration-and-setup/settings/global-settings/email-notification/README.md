# 电子邮件通知

<figure><img src="../../../../.gitbook/assets/site-complete-email-notifications-zh.png" alt="中文电子邮件通知列表，显示名称、文档类型、状态、延迟和收件人等列；规则及收件人数据已隐藏。"><figcaption><p>电子邮件通知页面列出了组织的所有通知规则。</p></figcaption></figure>

电子邮件通知会在文档达到某个状态并停留在该状态时告知相关人员，例如文档已准备好验证但无人处理。每个通知都是一条**规则**，将文档类型和文档状态与电子邮件模板及收件人关联起来。

该页面位于 **Settings → Communication & Notifications → Email Notification**。

## 工作原理

1. 为文档类型创建[电子邮件模板](../e-mail-templates.md)。模板提供主题和消息内容。
2. [配置通知规则](configuring-notifications.md)：选择文档类型、模板、状态、延迟和收件人。
3. [管理规则](managing-notifications.md)：激活、编辑、停用、删除规则，或打开其日志。

如果在所选延迟时间内文档状态没有变化，系统会在延迟结束后发送电子邮件。最短延迟为五分钟。

## 本节内容

* [配置通知](configuring-notifications.md)：规则的各个字段，以及编写良好规则的提示。
* [管理通知](managing-notifications.md)：一个示例，以及如何编辑、激活和检查规则。
* [故障排查](troubleshooting.md)：电子邮件未送达时应检查的内容。
