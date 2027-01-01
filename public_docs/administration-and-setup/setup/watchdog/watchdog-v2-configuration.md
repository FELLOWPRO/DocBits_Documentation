# Configuração do WatchDog

**Configuração V2 antiga e configuração V3 atual**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-configuration-management-part1/v1/pt.mp4" %}

**Importar um arquivo V2 e criar uma configuração de importação**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-configuration-management-part2/v1/pt.mp4" %}

**Mapeamento BOD, sobreposições e configurações de exportação**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-configuration-management-part3/v1/pt.mp4" %}

**Como o WatchDog busca e recarrega a configuração**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-configuration-management-part4/v1/pt.mp4" %}

Este guia explica como configurar o serviço WatchDog no aplicativo DocBits. Abra **Configurações** e procure **WatchDog**. Há quatro abas. O status do serviço fica em **Em geral** e as regras de exportação ficam em **Configurações**.

<figure><img src="../../../.gitbook/assets/watchdog-tabs-1164-pt.svg" alt="Onde encontro cada opção?"><figcaption><p>As quatro abas do WatchDog no DocBits.</p></figcaption></figure>

---

## 1. Aba Em geral <a href="#id-1.-aba-general" id="id-1.-aba-general"></a>

**A aba Em geral e os comandos do serviço**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-remote-management-part1/v1/pt.mp4" %}

**Reinício, atualização e como os comandos viajam**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-remote-management-part2/v1/pt.mp4" %}

**Regras de segurança, arquivos de reinício e trilha de auditoria**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-remote-management-part3/v1/pt.mp4" %}

A aba **Em geral** oferece instruções de configuração, links de download e opções de atualização.

<figure><img src="../../../.gitbook/assets/watchdog-download-1164-pt.png" alt="Baixe o WatchDog com o botão Baixe agora"><figcaption><p>A imagem mostra um ambiente de teste. Baixe o programa no ambiente DocBits da sua organização.</p></figcaption></figure>

### 1.1 Download e configuração

* Baixe o `WatchDog.exe` mais recente clicando em **Baixe agora**
* Copie a chave de API exibida
* Execute o comando de configuração em um Prompt de Comando como administrador:

```powershell
WatchDog.exe -api YOUR_API_KEY
```

### 1.2 Agenda de atualização automática

**De onde vêm as atualizações e o canal de lançamento**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-auto-update-part1/v1/pt.mp4" %}

**Atualizações automáticas e manuais, passo a passo**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-auto-update-part2/v1/pt.mp4" %}

**Verificação de integridade, reversão e após a atualização**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-auto-update-part3/v1/pt.mp4" %}

| Opção | Intervalo |
| :--- | :--- |
| Somente na inicialização | Verifica uma vez na inicialização |
| A cada hora | A cada 3600 segundos |
| Diariamente | A cada 86400 segundos |
| Semanalmente | A cada 604800 segundos |

---

## 2. Aba Configurações <a href="#id-2.-aba-configurations" id="id-2.-aba-configurations"></a>

Escolha **Nova configuração de importação** ou **Nova configuração de exportação**. Todas as configurações são criadas diretamente no DocBits — não são necessários arquivos de configuração locais.

<figure><img src="../../../.gitbook/assets/watchdog-config-1164-pt.png" alt="Aba Configurações com as opções de criar uma importação ou uma exportação"><figcaption><p>Confira a suborganização, o tipo de documento e o status de cada configuração.</p></figcaption></figure>

### 2.1 Configurações de importação

**Configurar uma importação e como o WatchDog percebe os arquivos**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-file-import-part1/v1/pt.mp4" %}

**Arquivos completos, novas tentativas e tipos de arquivo**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-file-import-part2/v1/pt.mp4" %}

**Arquivos Infor BOD e para onde vão depois**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-file-import-part3/v1/pt.mp4" %}

**Verificações de pastas e resumo**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-file-import-part4/v1/pt.mp4" %}

Defina onde o WatchDog monitora a chegada de novos documentos.

<figure><img src="../../../.gitbook/assets/watchdog-import-1164-pt.png" alt="Nova configuração de importação com as pastas de monitoramento e de sucesso" width="600"><figcaption><p>O WatchDog lê os arquivos da pasta monitorada. Se você definir uma pasta de sucesso, ele moverá os arquivos para lá após a importação.</p></figcaption></figure>

| Campo | Descrição |
| :--- | :--- |
| **Nome da configuração** | Nome de exibição desta configuração |
| **Caminho da pasta de monitoramento** | Diretório monitorado para novos documentos (obrigatório) |
| **Caminho da pasta de sucesso** | Para onde os arquivos são movidos após uma importação bem-sucedida |
| **Tipo de documento** | INVOICE, CREDIT\_NOTE, PURCHASE\_ORDER etc. |
| **Suborganização** | Opcional — encaminha os documentos para uma suborganização específica |

### 2.2 Configurações de exportação

**Noções básicas de exportação: encontrar trabalho e associar configurações**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-file-export-part1/v1/pt.mp4" %}

**Exportações para pasta e para Infor**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-file-export-part2/v1/pt.mp4" %}

**Exportações GLS840MI e API REST**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-file-export-part3/v1/pt.mp4" %}

**Status da exportação e resumo**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-file-export-part4/v1/pt.mp4" %}

Selecione o **Tipo de documento**. Em **Exportar**, escolha a opção do WatchDog, exibida nesta versão como **Cão de guarda**. Em **Exportação XML**, informe o caminho completo da pasta de destino.

> **Importante:** As configurações de exportação agora **exigem um tipo de documento** (`doc_type`). Configurações sem tipo de documento são rejeitadas pelo sistema.

| Campo | Descrição |
| :--- | :--- |
| **Título da configuração** | Nome de exibição desta configuração |
| **Tipo de documento** | Obrigatório — INVOICE, CREDIT\_NOTE etc. |
| **Exportar** | Como os documentos são exportados (veja abaixo) |
| **Exportação XML** | Diretório de destino para exportações em pasta |
| **Ordem de execução** | Prioridade quando várias configurações correspondem (padrão: 1) |
| **Modelo XSLT** | Opcional — modelo de transformação XML |

### 2.3 Métodos de exportação

| Método | Descrição |
| :--- | :--- |
| **Pasta local via WatchDog** | Salva o XML na pasta indicada. Para incluir o PDF, ative **Exportar PDF** |
| **Infor IDM** | Envia para o Infor Document Management |
| **Infor BOD** | Envia BOD XML para o Infor ERP / SAP |
| **ION API** | Chama endpoints da API Infor ION |
| **GLS840MI** | Processamento em lote do M3 (via REST API) |
| **REST API** | Envia para uma API externa com autenticação ION OAuth |

<figure><img src="../../../.gitbook/assets/watchdog-export-1164-pt.png" alt="Configuração de exportação com destino do XML e opção Exportar PDF"><figcaption><p>A opção “Cão de guarda” no campo Exportar corresponde ao WatchDog. Ative Exportar PDF para salvar também uma cópia em PDF.</p></figcaption></figure>

### 2.4 Opções de processamento

* **Separador por código de barras:** divide automaticamente documentos de várias páginas com base em códigos de barras
* **DocBits Operator:** habilita tarefas de automação do navegador

---

## 3. Status do serviço na aba Em geral <a href="#id-3.-aba-status" id="id-3.-aba-status"></a>

**Heartbeat e o cartão de status**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-monitoring-logging-part1/v1/pt.mp4" %}

**Logs locais e o que é enviado ao DocBits**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-monitoring-logging-part2/v1/pt.mp4" %}

**Detecção de falhas, alertas e a aba Registros**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-monitoring-logging-part3/v1/pt.mp4" %}

Monitore a integridade e a atividade do serviço WatchDog.

<figure><img src="../../../.gitbook/assets/watchdog-online-1164-pt.png" alt="Status do serviço WatchDog com a última conexão, a versão e os recursos do sistema"><figcaption><p>O campo “Disco grátis” indica o espaço livre em disco. Para confirmar o recebimento de um documento, consulte a aba Registros.</p></figcaption></figure>

### Informações de status

| Campo | Descrição |
| :--- | :--- |
| **Visto pela última vez** | Quando o serviço se comunicou com o DocBits pela última vez |
| **Versão atual** | Versão instalada do WatchDog |
| **RAM livre** | Memória disponível no computador que executa o serviço |
| **Disco grátis** | Espaço livre no disco desse computador, em GB |

Para investigar reinicializações e atualizações, procure os eventos correspondentes em **Registros**. A [FAQ do administrador](watchdog-admin-faq.md) também descreve os campos técnicos de status.

### Indicador de integridade

| Status | Significado |
| :--- | :--- |
| ✅ **Online** | O WatchDog está conectado e ativo |
| ⚠️ **Offline** | Nenhum heartbeat recebido há mais de 30 segundos |
| ❌ **Não instalado** | O WatchDog nunca se conectou a esta organização |

---

## 4. Aba Registros <a href="#id-4.-aba-logs" id="id-4.-aba-logs"></a>

Veja todos os eventos do WatchDog armazenados no OpenSearch.

<figure><img src="../../../.gitbook/assets/watchdog-logs-1164-pt.png" alt="Pesquisa de registros com filtros de nível de log e intervalo de tempo"><figcaption><p>Pesquise o ID do documento no período em que ocorreu o envio. Verifique se o registro indica conclusão ou falha.</p></figcaption></figure>

* Digite um termo em **Pesquisar registros**. Restrinja os resultados por **Nível de Log** e **Intervalo de tempo**.
* Tipos de evento: `FILE_IMPORT_STARTED`, `FILE_IMPORT_COMPLETED`, `FILE_IMPORT_FAILED`, `EXPORT_STARTED`, `EXPORT_COMPLETED`, `EXPORT_FAILED`, `FOLDER_VALIDATION_FAILED`, `CONFIG_LOADED`, `SERVICE_RESTART_INITIATED`, `SERVICE_RESTART_COMPLETED`

---

## 5. Aba Modelos XSLT <a href="#id-5.-aba-xslt-templates" id="id-5.-aba-xslt-templates"></a>

**O que é um modelo, criação e validação**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-xslt-templates-part1/v1/pt.mp4" %}

**Análise de campos, segurança e entrada do modelo**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-xslt-templates-part2/v1/pt.mp4" %}

**Atribuir modelos, processo na exportação e API**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-xslt-templates-part3/v1/pt.mp4" %}

Gerencie os modelos de transformação XSLT usados nas exportações XML.

<figure><img src="../../../.gitbook/assets/watchdog-xslt-1164-pt.png" alt="Aba Modelos XSLT com o botão Novo modelo"><figcaption><p>Clique em Novo modelo para preparar a transformação do XML de saída.</p></figcaption></figure>

* Clique em **Novo modelo**, informe o **Nome do modelo** e preencha **Conteúdo XSLT**.
* **Validação em tempo real** — teste os modelos com um XML de exemplo, com análise de campos
* Vincule modelos a configurações de exportação
* Veja a contagem de uso (quais configurações usam cada modelo)

<figure><img src="../../../.gitbook/assets/watchdog-editor-1164-pt.png" alt="Editor com nome do modelo, tipo de documento e conteúdo XSLT"><figcaption><p>Em Validar em relação a, selecione o tipo de documento. Depois clique em Validar XSLT.</p></figcaption></figure>

---

## 6. Exportações na aba Configurações <a href="#id-6.-aba-configuracoes-de-exportacao" id="id-6.-aba-configuracoes-de-exportacao"></a>

Na aba **Configurações**, localize a exportação pelo nome. Confira o status da regra, a suborganização e o tipo de documento. Use as ações da linha para gerenciar a configuração. Para confirmar quando o serviço se conectou pela última vez, volte a **Em geral**.

**Guias relacionados** · [WatchDog](README.md)
