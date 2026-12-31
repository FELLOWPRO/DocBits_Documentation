# 检查 PWA 缓存

更新后，DocBits 页面一片空白，或者仍在加载旧文件？管理员可以在出现问题的浏览器中检查已加载的版本、缓存和 Service Worker 注册情况。这些信息有助于排查问题，单凭某一项数值还无法确定原因。

## 打开诊断页面

在相应环境中打开 `/debug/pwa-cache-status`。生产环境的地址为 `https://app.docbits.com/debug/pwa-cache-status`。侧边栏中没有这个入口。你也可以在仪表板中按 **Ctrl + K**（macOS 上按 **Cmd + K**）打开[全局快速搜索](../global-quick-search.md)，搜索 **PWA Cache Status**，选中结果后按回车键。

<figure><img src="../../../.gitbook/assets/diagnostic-pwa-zh-20261231.png" alt="Service Worker、版本和缓存的诊断信息及四个维护按钮"><figcaption><p>将个人资料的语言设为中文后，这些按钮仍显示英文。图中的缓存名称已遮挡。版本和数量因浏览器及环境而异。</p></figcaption></figure>

## 解读检查结果

- 在 **Service Worker** 区域，**Available** 表示浏览器是否支持此功能。**Registrations** 是当前来源的注册数量。**Yes** 仅表示浏览器支持此功能。它无法证明 PWA 已安装、当前页面由 Service Worker 控制或应用运行正常。
- **Version** 将已加载的版本（**Current**）与浏览器中保存的参考版本（**Stored**）进行比较。只有两个值都已知且不同时，**Mismatch** 才会显示 **Yes**。如果 **Current** 为空或 **Stored** 显示 **Not set**，即使仍在使用旧文件，也可能显示 **No**。
- **Cached Items** 列出当前来源在 CacheStorage 中的缓存名称和数量。**No caches found** 仅指该列表为空。统计范围不包括缓存中的单个文件、普通 HTTP 缓存或浏览器的其他数据。

浏览器不支持某项功能或读取失败时，也可能出现空值或数量为零的情况。

## 选择维护操作

**注意**　协议、主机名和端口共同确定来源。清理操作会影响同一来源下的所有路径，也可能删除其他应用的离线资源。下次加载页面可能需要更长时间，并且可能需要联网。

| 按钮 | 作用 |
| --- | --- |
| **Reload Page** | 正常重新加载页面。浏览器仍可能使用缓存和 Service Worker。 |
| **Clear All Caches** | 尝试删除当前来源在 CacheStorage 中的所有缓存，然后刷新诊断信息。 |
| **Unregister Service Workers** | 尝试注销当前来源的所有 Service Worker，然后刷新页面上的诊断信息。请再次核对注册数量。 |
| **Emergency Cleanup** | 尝试执行上述两项清理操作，并安排一次正常的页面重新加载。只有两项操作都成功且当前版本已知时，DocBits 才会尝试保存新的参考版本。写入也可能失败。如果清理失败，原有的参考版本会保留。 |

## 页面仍然空白时如何处理

1. 记下 **Current**、**Stored** 和 **Mismatch** 的值、注册数量及缓存名称。
2. 先尝试 **Reload Page**。
3. 如果页面仍然空白，请检查来源并评估可能丢失的数据。确认可以删除后，点击 **Clear All Caches**，重新加载页面并比较检查结果。
4. 仅在页面持续空白时使用 **Emergency Cleanup**。即使系统提示成功或自动重新加载了页面，也要再次核对各项数值。
5. 如果操作失败，请保留原参考版本以便排查。按 **Ctrl + Shift + P** 打开[调试收集器](debug-collector.md)，将报告发给支持团队前请先移除敏感信息。
