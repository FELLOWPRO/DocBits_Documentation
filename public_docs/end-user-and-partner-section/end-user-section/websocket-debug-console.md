# 检查 WebSocket 连接

只有刷新[仪表板](dashboard/README.md)后才能看到新文档？如果列表或计数停止更新，管理员可以在提交工单前或应支持团队的要求使用 **WebSocket Debug Console** 排查原因。

## 打开控制台

以管理员身份登录。在快速搜索中查找 **WebSocket Debug Console**，或在当前环境中打开 `/debug-websocket`，例如 `https://sandbox.docbits.com/debug-websocket`。如果遇到其他连接问题，可以使用[调试收集器](technical-support-in-docbits/debug-collector.md)记录当前会话的网络请求、错误和环境信息。

<figure><img src="../../.gitbook/assets/diagnostic-socket-zh-20261231.png" alt="WebSocket Diagnostics 中的连接状态、身份验证、数据来源和手动测试"><figcaption><p>将个人资料的语言设为中文后，这些按钮仍显示英文。图中已遮挡部分连接和会话信息。</p></figcaption></figure>

## 确认能否收到更新

在 **WebSocket Diagnostics** 中对照以下三项信息。

1. **Connection Status** 显示连接地址和状态。**Connecting...** 表示正在尝试连接，**Connected** 表示连接已建立，**Error** 表示发生错误。
2. **Authentication** 显示会话是否通过身份验证以及令牌的长度。如果同时出现 **Connected** 和 **Not authenticated**，说明连接已建立，但会话尚未通过身份验证。这可能就是收不到更新的原因。
3. **Dashboard Data Flow** 显示数据来源、上次更新时间、文档数量和内部标志的状态。**HTTPS API** 表示仪表板通过单独的请求获取数据，**WebSocket** 表示使用实时连接。

**Real-time Logs (Last 10)** 最多显示十条消息，最新的排在最前面。蓝色表示一般信息，绿色表示成功，橙色表示警告，红色表示错误。请先保存有用的消息，再点击 **Clear Logs** 清空列表并重现问题。

## 执行测试

| Manual Testing 中的按钮 | 结果 |
| --- | --- |
| **Test WebSocket Connection** | 重新建立连接并记录结果。请再次检查身份验证状态。 |
| **Request Dashboard Data** | 通过实时连接请求仪表板数据。请将响应与预期显示的文档进行比较。 |
| **Export Diagnostics** | 下载包含连接状态、近期消息和数据流信息的 JSON 文件。 |

在 **Live Testing** 中可以逐步测试。

- **WebSocket Endpoint** 显示当前使用的地址。**Test Endpoint Accessibility** 发送普通的网络请求。即使服务器有响应，也无法保证能收到实时更新。
- 可以在 **Dashboard Data Request** 中以 JSON 格式输入筛选条件。使用 `{}` 测试不加额外筛选条件的情况。如果响应中的文档数为零，请检查组织、权限和筛选条件。
- 在 **Channel Subscription** 中，点击 **Subscribe** 订阅频道，点击 **Unsubscribe** 取消订阅。默认频道为 `dashboard`。未订阅时，无法收到该频道的更新。
- **Last Response** 以 JSON 格式显示最近一次响应、时间戳和可能出现的错误。

## 准备支持工单

测试连接并请求数据后，请查看近期消息。移除导出文件和所复制响应中的敏感信息。[创建工单](technical-support-in-docbits/create-a-ticket.md)时，请说明问题发生的时间、预期结果和实际结果，并附上相关数据。
