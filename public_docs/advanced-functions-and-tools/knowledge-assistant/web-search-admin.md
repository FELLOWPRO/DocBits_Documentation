# 启用并控制网络搜索

> 在设置、组织、功能中查看状态。"开启"表示组织已允许该功能。"关闭"时请检查前提条件。"尚不可用"表示您目前无法在此启用该功能。 在我们的测试环境中，自定义模型和 MCP 服务已启用。网页搜索、外部数据源、代码环境和渠道尚不可用。仅显示开关不能证明连接可用。 [管理](administration.md)

借助网络搜索，Company Brain 可以查找**互联网上的公开信息**。作为管理员，您可以**按组织**启用它。它**默认关闭**。您的用户可以在[在助手中使用网络搜索](web-search-use.md)中了解如何提问和阅读结果。

{% hint style="warning" %}
网络搜索是**尽力而为**的功能。结果是带有来自公共网站的简短文本片段的链接。它们未经验证，也不能取代在官方登记册中的查询。
{% endhint %}

{% hint style="info" %}
我们于 2026 年 11 月 28 日在 DocBits Local 测试安装上测量了此处描述的行为。网络搜索在您的环境中的可靠程度，不在本页涵盖范围内。
{% endhint %}

## 启用网络搜索

1. 打开 **Company Brain** → **设置**，选择 **Organisation** 选项卡。只有管理员能看到该选项卡。
2. 滚动到 **Functions**。
3. 启用 **Web search**。

该设置适用于整个组织。如果网络搜索处于关闭状态，助手会告诉用户，管理员可以在 **Functions** 下启用它。

界面上的提示写道：“The assistant may search the internet. Search queries leave DocBits.”只有在贵公司允许的情况下，才启用网络搜索。

## 无需确认的搜索

在 **Functions** 下还有第二个开关 **Web search without confirmation**。它要求网络搜索已开启，且默认关闭。

* **关闭（默认）：**在每次搜索之前，助手都会向用户显示搜索文本并请求确认（**Send** 或 **Don't send**）。在用户确认之前，任何内容都不会离开 DocBits。
* **开启：**来自用户问题的搜索文本会不经询问直接发送。根据界面上的提示，助手自己拟定的搜索文本仍然总是需要确认。

## 数据保护

* **搜索文本中不含长数字。**助手不得将较长的数字序列（例如发票号码、账号或 IBAN）写入搜索文本。搜索文本在发送前会经过检查。如果其中包含出于数据保护原因而不发送的字符或数字，则不会发送搜索，用户会看到一条消息。
* **搜索文本不会被记录。**
* **网络结果是未经验证的网络内容**，并带有来源。助手会指出来源；是否信任由用户决定。

## 提供方和尽力而为

默认情况下，网络搜索**通过 DocBits** 运行。您不需要密钥，也不需要搜索提供方的账号。

* 搜索**不使用密钥**，通过 DocBits 进行。它被标记为 **Best effort**：对于自动化查询，可能被拦截或不准确，此时搜索不会返回结果或结果很差。
* 结果由**链接和简短的文本片段**组成，而不是页面的文本。
* 无法在界面上更改提供方。使用您自己的搜索提供方和您自己的密钥已在**规划中**，但在界面中**尚不可用**。

## 限制

* **每个问题最多 3 次搜索。**被拒绝的搜索（**Don't send**）不计入这 3 次，最多 10 次拒绝。
* 网络搜索在 Smart Reasoning 模式下运行，在 Quick Answer 中关闭。请参阅[选择合适的智能体](choose-the-right-agent.md)。
* 网络搜索**不是登记册查询**，也**不提供法律意见**。

## 您的用户可能看到的消息

| 消息 | 含义 | 您可以做什么 |
| --- | --- | --- |
| Web search is not switched on for your organisation. An administrator can switch it on under Functions. | 开关处于关闭状态。 | 如果贵公司允许，请在 **Functions** 下启用 **Web search**。 |
| The search text contains characters or numbers that are not sent for data protection reasons. | 搜索文本包含较长的数字序列或其他字符。 | 用户应不带数字提问。 |
| The web search was not sent because it was not confirmed. | 用户选择了 **Don't send**，或没有确认。 | 无需操作；用户再次提问。 |
| Web search is not available right now. / The web search did not deliver a result. Please try again later. | 搜索服务没有响应或没有返回内容。尽力而为的搜索可能出现这种情况。 | 用户稍后再试。 |
| Too many web searches in a short time. | 搜索次数受到限制。 | 用户请稍等片刻。 |
| Web search is not allowed for this account. | 该账号可能不允许使用。 | 检查该账号的权限。 |

另请参阅：[在助手中使用网络搜索](web-search-use.md)、[任务及其所在位置](tasks-and-where-to-find-them.md)和[它能做什么、不能做什么](what-it-can-and-cannot-do.md)。
