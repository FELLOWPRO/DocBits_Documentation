# 供应商和采购订单

## **连接点**

要稍后创建数据流，您需要创建 DocBits API 连接点。

在 InforOS 中，导航至 ION Desk → Connect → Connection Points

![ION Desk 导航，连接分组已展开，包含数据流、API 流、映射、连接点和文件模板条目](https://lh7-us.googleusercontent.com/ySRjNzMXFzwSOYKx9hnlKLPHPuXpmfTvRADBfV6cpT8ajiEUbS4oXpd9InhXG09mHLakhqBTJMH4yQJNG5z9RXmbAjh8YbuGhxnXSeooIH\_r3RAGOvJE6Ok67ST\_272zFfhB\_TTFYg3b-NwFq0CAv2o)

在此处创建一个新的连接点。

![ION Desk 的连接点页面，导航中连接分组已打开，面包屑为主页和连接点](https://lh7-us.googleusercontent.com/ZDv-F3iayFqnsvVLlAE1kr0NNncsvuYtzcE\_WQj-0ONoE7McRl-f6\_DDH9ErQ0KLspZFFJ43t5EfnPBJjVg25YISMEQ--X4MmK6SVWzB60-Fq6mtwdhiOBwSnL-8vASXsto9iab0dnve6eeG8yuqNoI)

**选择 API**

为连接点命名，并填写能说明其性质和环境的描述。在 Connection 选项卡下，导入为当前环境创建的服务账户。

![API 连接点对话框 DocBits-DEV-Demo-Import，包含用法、连接和文档选项卡，名称为 DocBits-DEV-Demo-Import，身份验证条目为 DocBits-DEV-Demo-Import Service Account，逻辑 ID 为 infor.api.docbits-dev-demo-import](https://lh7-us.googleusercontent.com/UCuGTwKARn3auhYdDDUbQ78Ok3qBNE1KpGEMealfPvgRju4VRLn2AfKaL5tLDcAh00poLHNQU-Q6koBhG5RdxK4CJrrL6Qeb4D52qnhw3aG1LZniuzHRXwOyzGcJvRnQtLGbp6PIseXvWxHlk-AMlz0)

接下来，切换到 Documents 选项卡。您需要将以下 BOD 添加到连接点。并非所有 BOD 都是供应商和采购订单主数据所必需的，但在实施自动会计等其他功能时会很有用。

![连接点的文档选项卡，包含 Acknowledge.SupplierInvoice、Sync.ChartOfAccounts、Sync.PurchaseOrder、Sync.RemitToPartyMaster 和 Sync.SupplierPartyMaster 等 BOD，每行都有一个复选框](https://lh7-us.googleusercontent.com/25Hizkx23i1c8-QHSrE7mPAH7zW6ux9iHTcP8\_l6EJJy548CvuNPF1R86Fuqx5iYZP9HF-Z4G6hntkaUtlOMetHIzAVZyBM6VIQ-vsvy6P5YBuAj4yscdJe8ySOHwIRQwFpShRiFGC83v467LLBaXq8)

目前我们只关注必要的 BOD：Sync.RemitToPartyMasterData、Sync.SupplierPartyMaster 和 Sync.PurchaseOrder。

* Sync.RemitToPartyMasterData 和 Sync.SupplierPartyMaster

这两个 BOD 的配置应类似于以下示例（API Call Name 各不相同）

![BOD 配置，包含输入文档、ION API、请求参数、请求体和设置选项卡，以及 API 调用名称 Sync.SupplierPartyMaster、产品 DocBits-DEV 和操作 POST CustomerApi/DocBits-DEV/prod/import/supplier_bod](https://lh7-us.googleusercontent.com/1SeyL73b7K9vxkTzKk-pumRleoY1sx9MVwgEBMZ-oUf6GXG2C7fKIRMbnhWHHhIQhUDBS3oKQidrQIN08FZ\_7eKEt1Yp0cRqnsDlv1R5ShdZdNKmaXmU\_19DAVtiT3U0m2qm4cBOj9FcnT0eyawfJXk)

* Sync.PurchaseOrder

此 BOD 的配置应类似于以下示例

![BOD 配置，包含输入文档、ION API、请求参数、请求体和设置选项卡，以及 API 调用名称 Sync.PurchaseOrder、产品 DocBits-DEV 和操作 POST CustomerApi/DocBits-DEV/prod/import/purchase_order_bod](https://lh7-us.googleusercontent.com/ljXpQxwepI3u6kcITZfACV9yYL1ZZZtBbWimkXW6aWFTI-yd7Gajrxw2pwxdcF1Xv3KoGDalq72yXvaipjQ-OmbcTzJ0PUUKnmE0pBa5pASEPg0amqKSbU82ZDOKr5alWXynAd53IM2i9HgZ1CsYIB4)

配置好这些 BOD 后，点击返回按钮右侧的图标即可保存连接点。

## **数据流**

数据流应类似于以下示例

![ION Desk 中的数据流，左侧为 M3 节点，中间为多个 DocBits 节点 DocBits-DEV-P、DocBits-DEV-S 和 DocBits-DEV-D，一个结束节点以及带是与否分支的条件](https://lh7-us.googleusercontent.com/BtszuCXPwv-WYCGtnd\_beU9t0uNntEu6U2iCSstxu1GAziuCfFafQdy2LKZkYw4kbQVfzI5lBYYajOeNwXkn84xy7AXWlCFX4GLo6dukWtfkFPMsXaPga0EkbnrI0bHSKqezXsvYJKymemZYDySIfA8)

（DocBits API 数量较多，是因为每个连接都代表不同的环境。因此，您拥有的环境数量不同，数据流也可能略有不同。）

本说明以有四个独立环境为例。

### **M3**

数据流从您的 M3 应用程序开始

### **筛选器**

筛选器的配置如下所示

![过滤属性面板，包含属性、特性和条件选项卡，名称和说明字段为空](https://lh7-us.googleusercontent.com/-rMMaL3ToAoxqMFXybclIcd61H4S25HI90xnHANGl3J7ldZ374\_T2V0q\_\_QSwuNSuXfu829G7kYRCfVslx-l9b1j5LAVKonCQqO3aK2FuWNwmtyvytAF6PaIv8jiEJhhxSwU47eKEo1ozbzyndSW7BY)

![过滤属性面板，特性选项卡已打开，行包括 ChartOfAccounts 的 AccountingEntityID_3、PurchaseOrder 的 AccountingEntityID、RemitToPartyMaster 的 AccountingEntityID_1 和 SupplierPartyMaster 的 AccountingEntityID_2，类型均为 STRING，路径为 DataArea/*/AccountingEntityID](https://lh7-us.googleusercontent.com/npa9V37wV661zRD-pccafrGqw4hRb-Tk7iZ84UyyjE0gtfAcI1ma6\_QWS3iEcBW35trveCG3CnXiZAnFIQyYM278XYJqIuzQh3SUmbAxLCmyTCHkiOhpDJwSfFDJtc8PlcbrmrBdZLACsK3B8sCSyDA)

![过滤属性面板，条件选项卡已打开，文档为 ChartOfAccounts，条件为未过滤，行 DIV780AAA 的表达式为 AccountingEntityID_3 等于 780_AAA](https://lh7-us.googleusercontent.com/saiZJD9diyo2JC-XV0vYCboPZJP-87zDH7LIGuBNMNzhL5alDZkShpCARfYd21oroC8eYBfYdckJiONty9IuOc7zHkIIlUWNqoxnPfygEc1R1Tnjt1KPZpSTr7-RLaa5lqS3\_2DPj96aV0vLdZk2tzw)

（会计实体 ID 当然需要是您组织的唯一 ID）

### **DocBits API**

在此处添加一个应用程序，并选择之前创建的 DocBits API。

### **文件**

配置如下所示

![数据流细节，左侧为 M3 节点，还有条件节点和 DocBits 节点，开始和结束标记，以及包含 Sync.ChartOfAccounts、Sync.PurchaseOrder、Sync.RemitToPartyMaster 和 Sync.SupplierPartyMaster 的文档面板](https://lh7-us.googleusercontent.com/GLI8kFjQHePMo4ZBWIR1WPNAhkvmtG0BfYADpdlmNqEFMYJclMInVYmKPdaElPLyPR5qtkWOKTnqDFXMDV2pML3igNOFyFj3R9fj2XHRAs6-Rl3KWz4a8-ednk15wyLDJUziAR6ZT4GjuZO2ANw1ymY)

## **M3 BOD 触发**

导航至 Infor M3 应用程序。

进入主菜单后，按 Command + R 打开命令提示搜索框。然后输入 evs006 并搜索。

![Infor M3 中的搜索并启动对话框，包含用于输入命令的搜索字段](https://lh7-us.googleusercontent.com/Vn2WD1-8RuDURsYmzrTARO4mBafwhBUvDImM3z2Nd\_hDnVRWjbHgOoplV8QhBC9QtslnWqZyJNIhudvGFGaEl5S-qgloKn0rpwQsF0EuVnrzVplg1urqvSQ9fNa5Qetx8TwLuxZzL3N7wHz9kX4xr\_o)

进入此页面后，您需要将 SupplierPartyMaster、RemitToPartyMaster 和 PurchaseOrder 添加到列表中。

BOD noun: SupplierPartyMaster

Table: CIDMAS

BOD noun: RemitToPartyMaster

Table: CIDMAS

BOD noun: PurchaseOrder

Table: MPHEAD

每种情况下，您都需要点击加号图标将其添加到列表中。

![EVS006 面板标题，包含操作、选项、相关和工具菜单以及 BOD 名词、BOD 变体和 BOD 说明列](https://lh7-us.googleusercontent.com/3y5xAtk4nSc5Eqk-vOJLL59jQHc1w-Fmtn0PIjSiBWTeOo974zg4UjjrK890MjfnsU1a4UtiSqtwcNlHmr6el6GRBd8GrSN\_ZlPk3W\_IQIVcppHOYwnAzHEgRF22JmeRRkJSHotXvd3k\_94\_pYjt6Uw)

添加每个 BOD 后，右键点击该 BOD 的 BOD noun，然后选择 Related → Run

![Infor M3 中的相关菜单，包含向下钻取、选择、运行、更改、历史记录、复制、删除、显示等条目及对应快捷键](https://lh7-us.googleusercontent.com/HjkKvk7khjPgpjXmfyTyOLE2vNeB2qt2oN9ShOmrQiYhhvokRlBaZ0rlPtbwWUld54EhUJZLK0OVNGH\_eIYzFj22XgFHZccEM9g2nVQ\_5BgouHYoMfzfWYQVwluSdcednqrjilSByCdt44ytHgfCNyo)

您将进入以下菜单。在此处将 BOD verb 更改为 Sync，然后点击 NEXT 以触发 BOD。

![EVS007 初始加载作业打开面板，包含表 CIDMAS、BOD 名词 SupplierPartyMaster、作业号 243249962976569068、状态 1-待处理以及设为 Sync 的 BOD 动词](https://lh7-us.googleusercontent.com/FoJTP89zGI0FwRTyLjkIKfW75MbCrvcvqD\_ka--G1SFdzIhBAp7dq63\_WKMIEC-ouCHWA7sRd25rWfWclZJmWd7SGIZLwnSQ4id3nq82hOuFV9-mzMHAtGlhfCKtYwcQnrLyMSsrTmKNyME7lpYSeNA)

触发 BOD 后，您会收到确认通知。

如果操作成功，供应商和采购订单表现在应该会显示在 Settings → Master Data Lookup 下。

**相关指南** · [M3](README.md) · [字段映射](../field-mappings.md)
