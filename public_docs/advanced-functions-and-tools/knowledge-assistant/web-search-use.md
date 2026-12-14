# 在助手中使用网络搜索

> 在设置、组织、功能中查看状态。"开启"表示组织已允许该功能。"关闭"时请检查前提条件。"尚不可用"表示您目前无法在此启用该功能。 在我们的测试环境中，自定义模型和 MCP 服务已启用。网页搜索、外部数据源、代码环境和渠道尚不可用。仅显示开关不能证明连接可用。 [管理](administration.md)

借助网络搜索，Company Brain 除了您自己的文档之外，还可以查找**互联网上的公开信息**，例如某家公司的当前地址或当前基准利率。管理员按组织启用。它**默认关闭**。本页面向**用户**；管理员可在[启用并控制网络搜索](web-search-admin.md)中找到相关设置。

{% hint style="warning" %}
网络搜索是**尽力而为**的功能。结果是带有来自公共网站的简短文本片段的链接。它们未经验证，也不能取代在官方登记册中的查询。请在结果指向的页面上核对每个数值。
{% endhint %}

{% hint style="info" %}
本页的示例是通用的。我们于 2026 年 11 月 28 日在 DocBits Local 测试安装上测量了此处描述的行为。网络搜索在您的问题和您的环境中的可靠程度，不在本页涵盖范围内。
{% endhint %}

## 一次搜索是怎样的

1. 您在 **Chat** 中提出一个需要公开信息的问题，例如：“该供应商的注册地址是什么？”
2. 助手提出一个搜索文本。除非管理员启用了 **Web search without confirmation**，否则您会看到该文本及问题“This search text will be sent to the web search:”，并选择 **Send** 或 **Don't send**。在您确认之前，任何内容都不会离开 DocBits。
3. 助手收到结果，并连同它所使用的来源一起作答。网络结果是指向公共页面的链接。

界面上提示，网络搜索在 Smart Reasoning 模式下运行，在 Quick Answer 中关闭。请参阅[选择合适的智能体](choose-the-right-agent.md)。

如果管理员启用了 **Web search without confirmation**，则来自您问题的搜索文本会不经询问直接发送。根据界面上的提示，助手自己拟定的搜索文本仍然总是需要确认。

## 您可以问什么

* **核查供应商：**您想与发票上的数据进行比较的供应商的公司名称和地址。
* **当前参考利率：**例如，在核对合同中的逾期利息条款时的当前基准利率。

在这两种情况下，网络结果都只是**提示**。在使用之前，请与原始来源进行比较。

## 来源

结果由**链接和简短的文本片段**组成，而不是页面的文本。助手会指出它所使用的来源。因此，利率或汇率之类的数值并不总是包含在片段中。如果缺少某个数值，助手会如实说明；请打开链接的页面并在那里阅读该数值。

网络结果是**未经验证的网络内容**。是否信任某个来源由您决定。

## 尽力而为的限制

* 搜索**不使用密钥**，通过 DocBits 进行，并被标记为 **Best effort**：对于自动化查询，可能被拦截或不准确，此时搜索不会返回结果或结果很差。
* 搜索可能没有结果、结果过时或结果错误。页面可能会拦截自动化查询。
* **每个问题最多 3 次搜索。**被拒绝的搜索（**Don't send**）不计入这 3 次，最多 10 次拒绝。

## 不能做到的事

* 网络搜索**不是登记册查询**。如需核查商业登记册、税号或增值税号，请使用官方登记册。
* 网络搜索**不提供法律意见**，也不做审批或付款决定。
* 助手不会阅读整个网站；它使用链接和简短片段。
* **搜索文本中不含长数字。**助手不得将较长的数字序列（例如发票号码、账号或 IBAN）写入搜索文本。请不带数字提问，例如只使用公司名称。

## 您可能看到的消息

| 消息 | 含义 | 该怎么做 |
| --- | --- | --- |
| Web search is not switched on for your organisation. An administrator can switch it on under Functions. | 开关处于关闭状态。 | 请询问管理员。 |
| The search text contains characters or numbers that are not sent for data protection reasons. | 搜索文本包含较长的数字序列或其他字符。 | 不带数字提问，例如只使用公司名称。 |
| The web search was not sent because it was not confirmed. | 您选择了 **Don't send**，或没有确认。 | 再次提问并确认搜索文本。 |
| Web search is not available right now. / The web search did not deliver a result. Please try again later. | 搜索服务没有响应或没有返回内容。尽力而为的搜索可能出现这种情况。 | 稍后再试，或直接在网站上查找该数值。 |
| Too many web searches in a short time. | 搜索次数受到限制。 | 请稍等片刻。 |
| Web search is not allowed for this account. | 您的账号不允许使用。 | 请询问管理员。 |

另请参阅：[启用并控制网络搜索](web-search-admin.md)、[任务及其所在位置](tasks-and-where-to-find-them.md)、[选择合适的智能体](choose-the-right-agent.md)和[它能做什么、不能做什么](what-it-can-and-cannot-do.md)。
