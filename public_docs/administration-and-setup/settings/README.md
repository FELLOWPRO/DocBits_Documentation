# Configurações

[Configuração e aceitação](../../practice/implementation.md) · [Teste de Automação de Faturas com DocBits](../../end-user-and-partner-section/partner-section/invoice-automation-testing-with-docbits.md)

[Infor LN](../../practice/erp-ln.md) · [Infor M3](../../practice/erp-m3.md) · [Infor CSD](../../practice/erp-csd.md) · [SAP](../../practice/erp-sap.md)

Verifique diariamente as importações e exportações pendentes. Semanalmente, agrupe os erros por origem e regra. Mensalmente, reveja as permissões dos grupos e as delegações. Registe a organização, o valor anterior e o efeito esperado de cada alteração.

[O que pretende fazer no DocBits?](../../practice/README.md) · [Assistente de Configurações](settings-assistant/README.md) · [50 casos práticos por tarefa](../../practice/50-cases.md)

Precisa de ajuda com uma definição? Pergunte ao [Settings Assistant](settings-assistant/README.md).

## Vídeo tutorial: visão geral das Configurações e módulos

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/settings-hub-modules-admin/v1/pt.mp4" %}
Visão geral das configurações e módulos no DocBits
{% endembed %}

O vídeo mostra os cinco grupos da visão geral das Configurações, a pesquisa e os atalhos, e o que as três páginas de módulos controlam.

<figure><img src="../../.gitbook/assets/site-extra-settings-overview-pt.png" alt="Visão geral das Configurações com os cinco grupos, o campo de pesquisa e os Quick Links"><figcaption><p>A visão geral das Configurações com os seus cinco grupos e os Quick Links.</p></figcaption></figure>

**Settings** é onde os administradores configuram o DocBits para a sua organização: quem pode trabalhar nele, como os documentos são importados, processados e exportados, que mensagens são enviadas e como o DocBits se liga a outros sistemas. As Configurações destinam-se a administradores. Uma alteração afeta os documentos em produção e os outros utilizadores assim que é guardada, por isso teste novas configurações primeiro numa organização de teste.

## Por onde começar?

| Quero... | Abrir Settings → | Página |
|---|---|---|
| Alterar o nome da empresa, o endereço ou os identificadores legais | Organization & Access → Company Information | [Company Information](global-settings/company-information/README.md) |
| Adicionar um utilizador ou alterar uma função | Organization & Access → Users | [Users](global-settings/groups-users-and-permissions/users/README.md) |
| Limitar quem vê que documentos | Organization & Access → Groups and Permissions | [Groups and Permissions](global-settings/groups-users-and-permissions/groups-and-permissions/README.md) |
| Dar à aplicação as cores da minha empresa | Organization & Access → Appearance | [Appearance](appearance.md) |
| Configurar um novo tipo de documento (campos, tabelas, scripts) | Document Processing → Document Types | [Document Types](global-settings/document-types/README.md) |
| Receber documentos por e-mail, FTP ou carregamento | Document Processing → Import | [Import](document-processing/import/README.md) |
| Enviar os documentos processados para o ERP | Document Processing → Export | [Export](document-processing/export/README.md) |
| Obter uma chave de API ou configurar o início de sessão único | System & Administration → Integration & SSO | [Integration](global-settings/integration/README.md) |
| Conectar o Infor ION ou o Vertex Tax | Sistema e administração → Integrações de terceiros | [Integrações de terceiros](third-party-integrations.md) |
| Alterar quem recebe os alertas por e-mail | Communication & Notifications → Email Notification | [Email Notification](global-settings/email-notification/README.md) |

Use o campo de pesquisa no topo da visão geral das Configurações para encontrar qualquer página pelo nome; os Quick Links saltam para as páginas mais usadas.

## Os cinco grupos

O menu à esquerda e a visão geral agrupam as páginas por finalidade. Algumas páginas têm subpáginas; por exemplo, Document Types contém Classification and Extraction e OCR Settings.

## 1. Organização e Acesso

Faça a gestão do perfil da sua empresa e controle quem pode aceder a quê.

* **Company Information**: nome da empresa, endereço, NIF e outros identificadores legais. Consulte [Company Information](global-settings/company-information/README.md).
* **Users**: adicione, edite ou desative contas de utilizador e atribua funções (Admin, System Admin). Consulte [Users](global-settings/groups-users-and-permissions/users/README.md).
* **Sub-Organizations**: crie e faça a gestão de sub-organizações para configurações com várias entidades. Consulte [Sub-Organizations](global-settings/groups-users-and-permissions/sub-organizations/README.md).
* **Groups and Permissions**: defina grupos de utilizadores e configure permissões detalhadas para cada grupo. Consulte [Groups and Permissions](global-settings/groups-users-and-permissions/groups-and-permissions/README.md).
* **Subscription Plan**: o seu plano, as aplicações incluídas e a sua utilização. Consulte [Subscription Plan](global-settings/subscription-plan/README.md).
* **Infrastructure**: os componentes do DocBits e a região em que a sua organização funciona. Consulte [Infrastructure](infrastructure.md).
* **Appearance**: as cores, o raio dos cantos, a densidade e o tipo de letra da organização; toda a aplicação segue este tema em modo claro e escuro. Consulte [Appearance](appearance.md).

## 2. Processamento de documentos

Configure como os documentos são importados, processados e exportados.

* **Documents Expiry**: defina regras de eliminação automática de documentos (por exemplo, eliminar após 48 horas ou 1 semana). Consulte [Documents Expiry](document-processing/documents-expiry.md).
* **Document Types**: defina e configure os tipos de documento que o DocBits processa (Invoices, Orders, Delivery Notes e assim por diante), incluindo campos, colunas de tabela e scripts. Consulte [Document Types](global-settings/document-types/README.md).
  * **Classification and Extraction**: separação de documentos, formato de valores, métodos de extração de tabelas, regras de classificação e modelos de IA. Consulte [Classification and Extraction](document-processing/classification-and-extraction/README.md).
  * **OCR Settings**: limites de qualidade do OCR, uso de E-Text, versão de AI OCR e comportamento da extração de tabelas. Consulte [OCR Settings](document-processing/ocr-settings.md).
* **Import**: como os documentos entram no DocBits, por e-mail (IMAP/Office 365), FTP ou carregamento de ficheiros, incluindo tipos de ficheiro e limites de páginas. Consulte [Import](document-processing/import/README.md).
* **Lookup Master Data**: como os dados extraídos são validados face aos dados mestres do seu ERP (por exemplo, contas de fornecedor e encomendas). Consulte [Master Data Lookup](document-processing/master-data-lookup.md).
  * **List of Values**: listas de valores predefinidos usadas nas listas pendentes e na validação de dados. Consulte [List of Values](document-processing/list-of-values.md).
  * **Rule Management**: regras de resolução de conflitos para a reconciliação de faturas com encomendas, incluindo tolerâncias e fluxos de aprovação. Consulte [Rule Manager](document-processing/rule-manager/README.md).
* **E-Documents**: regras de validação, encaminhamento de notificações e mapeamento de códigos de IVA para faturas eletrónicas. Consulte [E-Documents](document-processing/e-documents/README.md).
* **Export**: como e para onde são enviados os documentos processados, por Webhook, SFTP, SMB ou integrações Infor (IDM, ION, M3). Os destinos Infor ERP / SAP são configurados aqui. Consulte [Export](document-processing/export/README.md).
* **Due Date Calculation**: como são calculadas as datas de vencimento da fatura e do desconto. Consulte [Due Date Calculation](document-processing/due-date-calculation.md).
* **Module**: ative ou desative funcionalidades opcionais, como PO Dashboard, Auto Accounting, Supplier Portal, Workflow Builder e QR-Code Extraction. Consulte [Module](document-processing/module/README.md).
* **Decision Trees**: lógica de decisão baseada em regras criada com um designer visual, com várias policies (Unique, First, Priority, Collect e outras). Consulte [Decision Trees](document-processing/decision-trees/README.md).

## 3. Comunicação e notificações

Controle como o DocBits comunica com os utilizadores.

* **Email Notification**: alertas por e-mail para eventos de processamento de documentos e alterações de estado. Consulte [Email Notification](global-settings/email-notification/README.md).
* **Email Templates**: modelos de e-mail reutilizáveis para notificações, organizados por tipo de documento. Consulte [E-Mail templates](global-settings/e-mail-templates.md).

## 4. Sistema e administração

Faça a gestão das integrações, monitorize a atividade do sistema e mantenha a segurança.

* **Integration & SSO**: chaves de API para integrações externas e Single Sign-On com fornecedores de identidade. Consulte [Integration](global-settings/integration/README.md).
* **[Integrações de terceiros](third-party-integrations.md)** – Configure as conexões com o Infor ION e o Vertex Tax e escolha quais dados do Infor o DocBits pode consultar.
* **Watchdog**: importação automática de documentos a partir de diretórios locais. Consulte [Watchdog](../setup/watchdog/README.md).
* **Dashboard**: comportamento do painel, como filtros, definições de exportação, permissões de ações e apresentação de estados. Consulte [Dashboard](global-settings/dashboard/README.md).
* **Activity & Audit**: eventos do sistema e trilhos de auditoria de inícios de sessão e alterações na sua organização. Consulte [Access Audit](log-settings/access-audit.md) e [Analytics](log-settings/analytics.md).
* **System Licenses**: informações sobre licenças de API e a sua utilização. Consulte [System Licenses](api-licenses.md).
  * **Cache Management**: intervalos automáticos de limpeza da cache (TTL). Consulte [Cache Management](cache-management.md).
  * **Fulltext Search Settings**: pesquisa de texto integral nos seus documentos e dados (requer o módulo Fulltext Search). Consulte [Fulltext Search Settings](log-settings/fulltext-search-settings.md).

## 5. Definições de fornecedores

Configure o Supplier Portal e os fluxos relacionados com fornecedores. Consulte [Supplier Settings](supplier-setting/README.md).

* **Supplier General Settings**: campos de convite, estados do fluxo (Not Invited, Open, Pending Registration, Approved, Rejected) e definições de aprovação.
* **Email Templates**: modelos de e-mail para a comunicação com fornecedores.
* **Supplier Layout**: layout e aparência do Supplier Portal.
* **Export Configuration**: como os dados dos fornecedores são exportados para sistemas externos.
* **Supplier Group**: grupos que categorizam os seus fornecedores.
* **User and Supplier Group Mapping**: associe utilizadores internos a grupos de fornecedores para controlar a visibilidade e o acesso.
