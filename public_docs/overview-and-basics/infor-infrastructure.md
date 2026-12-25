# Infor 基础设施

### 开放 443 端口与安全通信

我们深知安全传输数据的重要性。因此，我们使用开放的 443 端口（HTTPS 的标准端口），确保传输的所有数据都经过加密并受到保护。通过 SSL 保护的连接，确保您的数据在整个流程的每一步都安全无虞。

<figure><img src="../.gitbook/assets/secure.svg" alt="Open Port 443 & Secure Communication - DocBits"><figcaption><p>安全的数据传输</p></figcaption></figure>

### 与数据库通信

在数据库通信方面，我们绝不冒险。我们的 Kubernetes 环境与数据库位于同一个虚拟私有云 (VPC) 中。这意味着我们只通过本地 IP 访问数据库，确保传输的数据始终留在本地网络内。这就像为您的数据开辟了一条专用高速公路。

### 空间

使用 Docbits 处理文档轻松便捷。所有上传的文档都会安全地存储在专用的“Space”中。我们使用 SSL 加密数据流量，并要求通过多个密钥访问文件，确保您的文档安全如保险库。

### 流量安全

与服务器的通信仅使用 HTTPS，数据在传输过程中经过加密。

### Infor Cloud

<figure><img src="../.gitbook/assets/DocBits_II_infra_cloud.webp" alt="Cloud architecture diagram: browser and Infor LN or M3 connect through a firewall on port 443 to a Kubernetes cluster with S3 storage and PostgreSQL"><figcaption></figcaption></figure>

### Infor 本地部署

灵活性至关重要，因此我们同时提供云端和本地部署解决方案。使用本地部署选项时，无需开放任何端口，从而确保您的网络安全不受影响。无论您使用云端，还是选择在本地部署，我们都能为您提供支持。

<figure><img src="../.gitbook/assets/DocBits_II_infra-on-prem-1024x355.webp" alt="On-premise architecture diagram: local file storage, watchdog, scanner and local Infor connect through a cloud firewall on port 443 and Kubernetes"><figcaption></figcaption></figure>

**相关指南** · [将 DocBits 与 Infor SSO 连接](../advanced-functions-and-tools/course/connect-docbits-with-infor-sso.md) · [基础设施](../administration-and-setup/settings/infrastructure.md)
