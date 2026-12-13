# Configuração do WatchDog

**Configuração V2 antiga e configuração V3 atual**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-configuration-management-part1/v1/pt.mp4" %}

**Importar um arquivo V2 e criar uma configuração de importação**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-configuration-management-part2/v1/pt.mp4" %}

**Mapeamento BOD, sobreposições e configurações de exportação**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-configuration-management-part3/v1/pt.mp4" %}

**Como o WatchDog busca e recarrega a configuração**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-configuration-management-part4/v1/pt.mp4" %}

Este guia explica como configurar o serviço WatchDog no aplicativo DocBits. Todas as configurações são gerenciadas diretamente em **Configurações → Sistema e Administração → Watchdog**.

<figure><img src="../../../.gitbook/assets/watchdog-configuration-pt.svg" alt="Configuração do WatchDog: funções dos quatro separadores."><figcaption><p>Configuração do WatchDog: funções dos quatro separadores.</p></figcaption></figure>

---

## 1. Aba General

**A ideia, a aba General e os comandos**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-remote-management-part1/v1/pt.mp4" %}

**Reinício, atualização e como os comandos viajam**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-remote-management-part2/v1/pt.mp4" %}

**Regras de segurança, arquivos de reinício e trilha de auditoria**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-remote-management-part3/v1/pt.mp4" %}

A aba General oferece instruções de configuração, links de download e opções de atualização.

<figure><img src="../../../.gitbook/assets/watchdog_v2_01-20261207.png" alt="Aba General do WatchDog"><figcaption></figcaption></figure>

### 1.1 Download e configuração

* Baixe o `WatchDog.exe` mais recente diretamente na aba General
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
| On Startup Only | Verifica uma vez na inicialização |
| Hourly | A cada 3600 segundos |
| Daily | A cada 86400 segundos |
| Weekly | A cada 604800 segundos |

---

## 2. Aba Configurations

Crie e gerencie configurações de importação e exportação. Todas as configurações são criadas diretamente no DocBits — não são necessários arquivos de configuração locais.

<figure><img src="../../../.gitbook/assets/watchdog_v2_03.png" alt="Visão geral das configurações do WatchDog"><figcaption></figcaption></figure>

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

<figure><img src="../../../.gitbook/assets/watchdog_v2_02.png" alt="Configuração de importação do WatchDog"><figcaption></figcaption></figure>

| Campo | Descrição |
| :--- | :--- |
| **Name** | Nome de exibição desta configuração |
| **Watch Folder** | Diretório monitorado para novos documentos (obrigatório) |
| **Success Folder** | Para onde os arquivos são movidos após uma importação bem-sucedida |
| **Document Type** | INVOICE, CREDIT\_NOTE, PURCHASE\_ORDER etc. |
| **Sub-Organisation** | Opcional — encaminha os documentos para uma suborganização específica |

### 2.2 Configurações de exportação

**Noções básicas de exportação: encontrar trabalho e associar configurações**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-file-export-part1/v1/pt.mp4" %}

**Exportações para pasta e para Infor**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-file-export-part2/v1/pt.mp4" %}

**Exportações GLS840MI e API REST**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-file-export-part3/v1/pt.mp4" %}

**Status da exportação e resumo**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-file-export-part4/v1/pt.mp4" %}

Defina como e para onde os documentos processados são exportados.

> **Importante:** As configurações de exportação agora **exigem um tipo de documento** (`doc_type`). Configurações sem tipo de documento são rejeitadas pelo sistema.

| Campo | Descrição |
| :--- | :--- |
| **Name** | Nome de exibição desta configuração |
| **Document Type** | Obrigatório — INVOICE, CREDIT\_NOTE etc. |
| **Export Method** | Como os documentos são exportados (veja abaixo) |
| **Export Folder** | Diretório de destino para exportações em pasta |
| **Execution Order** | Prioridade quando várias configurações correspondem (padrão: 1) |
| **XSLT Template** | Opcional — modelo de transformação XML |

### 2.3 Métodos de exportação

| Método | Descrição |
| :--- | :--- |
| **Folder (watcher)** | Exporta PDF + XML para uma pasta local |
| **Infor IDM** | Envia para o Infor Document Management |
| **Infor BOD** | Envia BOD XML para o Infor ERP / SAP |
| **ION API** | Chama endpoints da API Infor ION |
| **GLS840MI** | Processamento em lote do M3 (via REST API) |
| **REST API** | Envia para uma API externa com autenticação ION OAuth |

<figure><img src="../../../.gitbook/assets/watchdog_v2_04.png" alt="Configuração de exportação do WatchDog"><figcaption></figcaption></figure>

### 2.4 Opções de processamento

* **Barcode Divider:** divide automaticamente documentos de várias páginas com base em códigos de barras
* **DocBits Operator:** habilita tarefas de automação do navegador

---

## 3. Aba Status

**Heartbeat e o cartão de status**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-monitoring-logging-part1/v1/pt.mp4" %}

**Logs locais e o que é enviado ao DocBits**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-monitoring-logging-part2/v1/pt.mp4" %}

**Detecção de falhas, alertas e a aba Logs**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-monitoring-logging-part3/v1/pt.mp4" %}

Monitore a integridade e a atividade do serviço WatchDog.

<figure><img src="../../../.gitbook/assets/watchdog_v2_status.png" alt="Status do serviço WatchDog"><figcaption></figcaption></figure>

### Informações de status

| Campo | Descrição |
| :--- | :--- |
| **Online/Offline** | Status atual da conexão (limite de heartbeat de 30 s) |
| **Version** | Versão instalada do WatchDog |
| **Version First Seen** | Quando esta versão foi reportada pela primeira vez |
| **Last Restart** | Data e hora da última reinicialização do serviço |
| **Auto-Update Enabled** | Indica se as atualizações automáticas estão ativas |
| **Latest Version** | Versão mais recente disponível |
| **Latest Version Checked At** | Quando a versão mais recente foi verificada pela última vez |
| **System Info** | Caminho de instalação, RAM livre, espaço livre em disco |

### Indicador de integridade

| Status | Significado |
| :--- | :--- |
| ✅ **Online** | O WatchDog está conectado e ativo |
| ⚠️ **Offline** | Nenhum heartbeat recebido há mais de 30 segundos |
| ❌ **Not Installed** | O WatchDog nunca se conectou a esta organização |

---

## 4. Aba Logs

Veja todos os eventos do WatchDog armazenados no OpenSearch.

<figure><img src="../../../.gitbook/assets/watchdog_v2_05-20261207.png" alt="Logs do WatchDog"><figcaption></figcaption></figure>

* Filtre por data, tipo de evento ou palavras-chave
* Tipos de evento: `FILE_IMPORT_STARTED`, `FILE_IMPORT_COMPLETED`, `FILE_IMPORT_FAILED`, `EXPORT_STARTED`, `EXPORT_COMPLETED`, `EXPORT_FAILED`, `FOLDER_VALIDATION_FAILED`, `CONFIG_LOADED`, `SERVICE_RESTART_INITIATED`, `SERVICE_RESTART_COMPLETED`

---

## 5. Aba XSLT Templates

**O que é um modelo, criação e validação**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-xslt-templates-part1/v1/pt.mp4" %}

**Análise de campos, segurança e entrada do modelo**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-xslt-templates-part2/v1/pt.mp4" %}

**Atribuir modelos, processo na exportação e API**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-xslt-templates-part3/v1/pt.mp4" %}

Gerencie os modelos de transformação XSLT usados nas exportações XML.

<figure><img src="../../../.gitbook/assets/watchdog_v2_06-20261207.png" alt="Lista de modelos XSLT"><figcaption></figcaption></figure>

* Faça upload e edite modelos XSLT
* **Validação em tempo real** — teste os modelos com um XML de exemplo, com análise de campos
* Vincule modelos a configurações de exportação
* Veja a contagem de uso (quais configurações usam cada modelo)

<figure><img src="../../../.gitbook/assets/watchdog_v2_07.png" alt="Editor de modelos XSLT"><figcaption></figcaption></figure>

---

## 6. Aba Configurações de exportação

Visão geral de todas as configurações de exportação ativas com o status da conexão.

* Monitore a data e hora da última conexão bem-sucedida
* Gerencie as configurações diretamente na lista (editar, copiar, excluir)
* Copie configurações em lote entre suborganizações

**Guias relacionados** · [WatchDog](README.md)
