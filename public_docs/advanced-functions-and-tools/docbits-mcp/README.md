# DocBits MCP

A função profissional não atribui permissões. É preciso ter acesso às definições e o assistente ativo. No documento, o assistente de validação explica os campos que bloqueiam o processo. O MCP usa as permissões da conta ligada.

[Exemplos](examples.md) · [50 casos práticos por tarefa](../../practice/50-cases.md) · [Assistente de Configurações](../../administration-and-setup/settings/settings-assistant/README.md)

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/docbits-mcp-admin/v1/pt.mp4" %}

O DocBits expõe um servidor **Model Context Protocol (MCP)** que permite que assistentes de IA trabalhem com seus documentos, extração, busca, análises e configuração — diretamente a partir de um chat ou de uma sessão de programação. Qualquer cliente compatível com MCP pode se conectar: **Claude Code**, **Claude Desktop**, **Google Gemini CLI**, **OpenAI Codex** ou qualquer integração personalizada.

O servidor é montado na API do DocBits em `/v3/mcp` e tem o escopo da sua organização — cada chamada é executada com as permissões do usuário (ou da chave de API) que se conectou.

{% hint style="info" %}
**Endpoint — use a sua região (UE ou EUA):**

- Produção (UE) — `https://eu.api.docbits.com/v3/mcp`
- Produção (EUA) — `https://us.api.docbits.com/v3/mcp`

Veja [Configuração e Instalação](setup-and-configuration.md) para a matriz completa de hosts e como entrar com OAuth.
{% endhint %}

## O Que Você Pode Fazer?

Com o DocBits MCP, um assistente pode, em seu nome:

- **Encontrar e ler documentos** — listar, pesquisar (texto completo e por campos), abrir um documento, ler seu status, logs, imagens de página e pré-visualização de exportação
- **Trabalhar com dados extraídos** — ler campos e tabelas extraídos, corrigir valores de campos, extrair tabelas com IA, validar, aprovar e exportar para o seu ERP
- **Consultar o dashboard** — executar consultas do dashboard em linguagem natural e inspecionar os recursos de busca
- **Obter análises** — resumos executivos, taxas de sucesso, tendências de volume, principais tipos de documento e detalhes de tarefas pendentes
- **Tratar faturas eletrônicas (eDocs)** — listar tipos de documentos eletrônicos, testar e verificar documentos eletrônicos, gerenciar atributos de extração personalizados
- **Ler e alterar a configuração** — preferências da organização, tipos de documento, configurações de campos, usuários e cache
- **Verificar a saúde do sistema** — saúde da API e do Celery, usuário atual e informações da API

## Visão Geral das Ferramentas

O DocBits MCP agrupa bem mais de cem ferramentas nas categorias abaixo (o número exato cresce a cada versão; seu assistente lista o conjunto atual). A maioria espelha endpoints REST existentes do DocBits; consulte a [Referência da API](../../README.md) para detalhes de requisição/resposta. Um assistente escolhe automaticamente a ferramenta certa a partir do seu pedido; as tabelas são um mapa do que está disponível.

**Efeito** mostra se uma ferramenta apenas lê dados (*Leitura*) ou pode alterar algo (*Escrita*). As ferramentas de escrita alteram documentos, configurações ou regras da sua organização, ou iniciam um processamento. **Parâmetros principais** lista os parâmetros mais importantes; `*` indica um parâmetro obrigatório.

### Documentos e Processamento

| Ferramenta | Descrição | Efeito | Parâmetros principais |
| --- | --- | --- | --- |
| `list_documents` | Lista os documentos da organização (com filtros) | Leitura | `limit`, `skip` |
| `get_document`<br>`get_document_by_name` | Abre um documento por ID ou nome de arquivo | Leitura<br>Leitura | `doc_id`\*<br>`name`\* |
| `upload_document` | Envia um novo documento para processamento | Escrita | `file_content_base64`, `file_name`, `doc_type`, `source` |
| `get_document_status` | Status atual de um documento no pipeline | Leitura | `doc_id`\* |
| `get_document_logs` | Entradas do log de processamento de um documento | Leitura | `doc_id`\*, `hours`, `services`, `log_level`, `limit` |
| `query_org_logs` | Percorre página por página os logs de serviço da organização | Leitura | `page` |
| `restart_document` | Executa novamente o pipeline de processamento | Escrita | `doc_id`\* |
| `delete_document` | Exclui um documento | Escrita | `doc_id`\* |
| `get_pending_documents_count` | Quantos documentos aguardam validação | Leitura | – |

### Extração e Validação

| Ferramenta | Descrição | Efeito | Parâmetros principais |
| --- | --- | --- | --- |
| `get_extracted_fields`<br>`get_document_fields` | Lê os campos de cabeçalho extraídos | Leitura<br>Leitura | `doc_id`\*<br>`doc_id`\* |
| `get_document_for_validation`<br>`get_next_document` | Abre um documento como a tela de validação o faz; busca o próximo da fila | Leitura<br>Leitura | `doc_id`\*<br>`current_doc_id`\*, `status`, `doc_type` |
| `get_page_image` | Imagem da página para verificações visuais | Leitura | `doc_id`\*, `page` |
| `update_document_fields` | Corrige ou define valores de campos | Escrita | `doc_id`\*, `fields`\*, `tables` |
| `validate_document` | Executa as regras de validação de campos | Escrita | `doc_id`\* |
| `approve_document` | Aprova um documento validado | Escrita | `doc_id`\*, `notes` |
| `validate_and_export` | Valida e depois exporta para o ERP | Escrita | `doc_id`\*, `ignore_field_validation_errors`, `status_after_export` |
| `get_export_preview` | Pré-visualiza o payload de exportação antes do envio | Leitura | `doc_id`\* |

### Extração de Tabelas

Tudo o que a tela de validação e as configurações de colunas de tabela podem fazer com tabelas de itens. As ferramentas de configuração alteram os tipos de documento da organização; as ferramentas de extração e correção atuam sobre um documento; as ferramentas de regras armazenam o que o DocBits aprendeu sobre um fornecedor.

#### Configuração

| Ferramenta | Descrição | Efeito | Parâmetros principais |
| --- | --- | --- | --- |
| `list_tables` | Todas as tabelas de itens da organização, incluindo as tabelas padrão herdadas | Leitura | – |
| `get_table_config` | Colunas de um tipo de documento, com os indicadores Required / Read Only / Hidden / Use AI | Leitura | `doc_type`\* |
| `create_table` | Adiciona uma segunda tabela de itens a um tipo de documento | Escrita | `doc_type_name`\*, `table_name`\* |
| `delete_table` | Remove uma tabela de itens e suas colunas de um tipo de documento; as tabelas padrão não podem ser excluídas | Escrita | `table_id`\* |
| `add_table_column` | Adiciona uma coluna a uma tabela | Escrita | `table_name`\*, `column_name`\*, `title`\*, `column_type`, `is_required`, `is_hidden` |
| `delete_table_column` | Remove uma coluna de uma tabela | Escrita | `column_id`\* |
| `set_ai_table_config` | Ativa ou desativa a extração de tabelas e a extração de tabelas por IA para a organização e define o modo de visão (`off`, `vision`, `hybrid`, `auto`) | Escrita | `enabled`, `use_vision`, `vision_mode` |

#### Extração

| Ferramenta | Descrição | Efeito | Parâmetros principais |
| --- | --- | --- | --- |
| `extract_table_ai` | Executa a extração de tabelas por IA em um documento (texto ou visão) | Escrita | `doc_id`\*, `table_name` |
| `extract_table_only` | Extrai a tabela sem tocar nos campos de cabeçalho (regras ou IA) | Escrita | `doc_id`\*, `mode`, `table_name` |
| `extract_table_nonai` | Extração baseada em regras a partir de coordenadas que você informa, o primeiro passo de um treinamento de tabela pela API | Escrita | `doc_id`\*, `table_extraction_data`\*, `table_name` |
| `get_extracted_tables` | Lê as tabelas de itens extraídas | Leitura | `doc_id`\*, `table_name` |

#### Correção

| Ferramenta | Descrição | Efeito | Parâmetros principais |
| --- | --- | --- | --- |
| `preview_ai_table_formatting` | Mostra o que uma alteração de formatação faria em uma tabela de IA, sem salvar o documento nem uma regra | Leitura | `doc_id`\*, `data`\*, `ai_tags`, `column_mapping_indexes`, `column_origins`, `columns_to_hide` |
| `apply_ai_table_formatting` | Reformata uma tabela de IA: adiciona instruções de IA, remapeia ou oculta colunas | Escrita | `doc_id`\*, `data`\*, `ai_tags`, `column_mapping_indexes`, `column_origins`, `columns_to_hide` |
| `apply_table_feedback` | Aplica a correção de um usuário a uma tabela de IA ou a uma tabela baseada em regras | Escrita | `doc_id`\*, `table`\*, `mode`, `table_name`, `feedback`, `ai_tags` |
| `remap_table_columns` | Altera qual coluna extraída alimenta qual coluna configurada; somente para tabelas baseadas em regras | Escrita | `doc_id`\*, `data`\*, `table_name`, `column_mapping_indexes`, `column_origins`, `columns_to_hide` |

#### Regras

| Ferramenta | Descrição | Efeito | Parâmetros principais |
| --- | --- | --- | --- |
| `list_table_rules` | Todas as regras de tabela salvas que se aplicam a um documento | Leitura | `doc_id`\* |
| `save_table_rules` | Salva as regras de coordenadas de `extract_table_nonai` para o layout do fornecedor | Escrita | `doc_id`\*, `tables`\*, `doc_type`\* |
| `save_table_training_rules` | Salva a tabela final corrigida como regra, para que o próximo documento desse layout seja extraído da mesma forma | Escrita | `doc_id`\*, `table`\*, `doc_type` |
| `delete_table_training_rules` | Remove as regras salvas de um fornecedor; o próximo documento volta a usar a IA | Escrita | `doc_id`\* |

#### Relatório

| Ferramenta | Descrição | Efeito | Parâmetros principais |
| --- | --- | --- | --- |
| `get_table_extraction_report` | Como a tabela de um documento, ou as tabelas de um fornecedor, foram extraídas (regras, IA, modelo), com pré-visualização | Leitura | `doc_id`, `supplier_number`, `scope`, `mode`, `start_date` |
| `list_table_report_suppliers` | Fornecedores para os quais você pode gerar o relatório | Leitura | `limit`, `include_configuration` |
| `explain_table_extraction` | Explica como a tabela de IA de um documento obteve seus valores: configuração, execução, mapeamento de colunas e recomendações | Leitura | `doc_id`\*, `table_name`, `language` |
| `compare_table_extraction_models` | Extrai um documento de um fornecedor com os níveis Full, Fast e Nexus e compara as tabelas; nada é salvo, as chamadas de IA são cobradas | Leitura | `supplier_number`\*, `doc_id`, `table_name`, `page` |

### Busca e Dashboard

| Ferramenta | Descrição | Efeito | Parâmetros principais |
| --- | --- | --- | --- |
| `search_documents`<br>`search_documents_by_name` | Busca em texto completo e por nome de arquivo | Leitura<br>Leitura | `keyword`, `limit`, `raw_query`, `is_fulltext`<br>`name`\*, `limit` |
| `query_document_dashboard` | Consulta do dashboard em linguagem natural | Leitura | `order_by_field`, `search`, `doc_type`, `limit` |
| `explain_document_dashboard_query` | Mostra como uma consulta foi interpretada | Leitura | `order_by_field`, `search`, `doc_type` |
| `get_search_capabilities` | Quais recursos de busca a organização habilitou | Leitura | – |
| `diagnose_document_search` | Por que um documento aparece ou não em uma determinada busca, clássica vs. texto completo, lado a lado | Leitura | `doc_id`\*, `raw_query`\*, `expected_org_id`\* |
| `inspect_document_search_index` | Se um documento está presente nos índices de documento, de texto e vetorial, e quando cada um foi gravado | Leitura | `doc_id`\*, `expected_org_id`\* |
| `get_dashboard_columns` | Lê as colunas exibidas no dashboard de documentos | Leitura | `dashboard_type`, `doc_type` |

### Touchless Intelligence

Por que os documentos precisam de intervenção humana e o que mudar para que menos documentos precisem. Todas as ferramentas aqui são somente leitura, exceto `touchless_apply_change`, que grava exatamente uma alteração de configuração previamente pré-visualizada.

| Ferramenta | Descrição | Efeito | Parâmetros principais |
| --- | --- | --- | --- |
| `touchless_get_summary` | Painel touchless da organização: quantos documentos passaram sem intervenção, por período e segmento | Leitura | `period`, `doc_type` |
| `touchless_list_segments` | Valores pelos quais você pode segmentar os números (fornecedor, tipo de documento, …) | Leitura | `field`, `period`, `doc_type` |
| `touchless_rank_supplier_opportunities` | Fornecedores classificados pela quantidade de trabalho manual que causam | Leitura | `period`, `limit`, `offset`, `order_by_field` |
| `touchless_diagnose_supplier` | Por que os documentos de um fornecedor param para um humano | Leitura | `supplier_key`\*, `period`, `window` |
| `touchless_get_issue_cluster` | Um problema recorrente e os documentos que ele afetou | Leitura | `issue_signature`\*, `window`, `limit`, `offset` |
| `touchless_get_document_trace` | Histórico touchless completo de um documento | Leitura | `doc_id`\* |
| `touchless_explain_pipeline` | Em que ponto do pipeline um documento ou um cluster parou | Leitura | exatamente um de `doc_id`, `issue_signature`; `window` |
| `touchless_explain_po_match`<br>`touchless_get_po_match_evidence` | Por que o PO Matching foi bem-sucedido ou falhou, com o conjunto de regras e o cálculo das tolerâncias | Leitura<br>Leitura | exatamente um de `doc_id`, `issue_signature`; `window`<br>`issue_signature`\*, `window` |
| `touchless_get_recommendations` | O que mudar, e não apenas o que deu errado | Leitura | `supplier_key`, `window` |
| `touchless_list_change_proposals` | Alterações de configuração que aumentariam a taxa touchless, com o ganho esperado | Leitura | `issue_signature`, `window`, `min_lift_pp` |
| `touchless_preview_change` | Simulação de uma proposta: nada é gravado | Leitura | `proposal_id`\*, `issue_signature`\*, `overrides`, `window` |
| `touchless_apply_change` | Aplica à organização uma proposta previamente pré-visualizada | Escrita | `proposal_id`\*, `preview_token`\*, `issue_signature`\*, `overrides`, `window` |
| `touchless_verify_change` | Quanto uma alteração aplicada acabou valendo | Leitura | `change_id`\*, `window` |

O ciclo completo, da identificação de um problema à verificação de uma alteração aplicada, está descrito em [Touchless MCP](../../administration-and-setup/analytics-dashboard/touchless-intelligence/touchless-mcp.md).

### Análises e BI

| Ferramenta | Descrição | Efeito | Parâmetros principais |
| --- | --- | --- | --- |
| `get_executive_summary` | KPIs de alto nível da organização | Leitura | `period` |
| `get_success_rates` | Taxas touchless / straight-through | Leitura | `period` |
| `get_volume_trends` | Volume de documentos ao longo do tempo | Leitura | `period`, `step` |
| `get_top_document_types` | Tipos de documento mais frequentes | Leitura | `period` |
| `get_pending_tasks_detail` | Detalhes do trabalho pendente | Leitura | `max_age_hours` |

### Documentos Eletrônicos (faturas eletrônicas)

| Ferramenta | Descrição | Efeito | Parâmetros principais |
| --- | --- | --- | --- |
| `list_electronic_document_types` | Formatos de fatura eletrônica suportados (ZUGFeRD, XRechnung, Factur-X, UBL, …) | Leitura | – |
| `test_electronic_document` | Classifica e extrai um documento eletrônico de exemplo | Leitura | `file_content_base64`, `file_name`, `doc_type` |
| `verify_electronic_documents`<br>`validate_all_edocs` | Verifica a extração de documentos eletrônicos | Escrita<br>Leitura | `limit`, `fixture_filter`, `pdf_only`<br>`fixture_filter`, `limit` |
| `list_edoc_custom_attributes`<br>`create_edoc_custom_attribute` | Gerencia atributos de extração personalizados | Leitura<br>Escrita | `electronic_document_type`\*, `doc_type_key`<br>`electronic_document_type`\*, `attribute_name`\*, `attribute_value`\*, `doc_type_key` |

### Dados Mestres

| Ferramenta | Descrição | Efeito | Parâmetros principais |
| --- | --- | --- | --- |
| `get_supplier_invoice` | Lê os dados persistidos da fatura de fornecedor (BOD) por fatura, fornecedor ou documento | Leitura | exatamente um de `invoice_id`, `supplier_id`, `document_id` |

### Configuração, Administração e Saúde

| Ferramenta | Descrição | Efeito | Parâmetros principais |
| --- | --- | --- | --- |
| `get_preferences`<br>`get_preference`<br>`set_preference` | Lê e altera as preferências da organização | Leitura<br>Leitura<br>Escrita | –<br>`key`\*<br>`key`\*, `value`\* |
| `list_document_types`<br>`get_field_settings` | Inspeciona a configuração dos tipos de documento e dos campos | Leitura<br>Leitura | –<br>`doc_type`\*, `profile` |
| `list_users` | Lista os usuários da organização | Leitura | – |
| `clear_org_cache` | Limpa a configuração em cache | Escrita | – |
| `check_api_health`<br>`check_celery_health` | Saúde dos serviços | Leitura<br>Leitura | –<br>– |
| `get_current_user`<br>`get_api_info` | Identidade e metadados da API | Leitura<br>Leitura | –<br>– |

As chaves para a extração de documentos estão listadas em [Chaves de preferência](../../administration-and-setup/settings/document-processing/classification-and-extraction/README.md#preference-keys).

## Próximos passos

- [**Configuração e Instalação**](setup-and-configuration.md) — conecte o Claude Code, o Gemini CLI ou o Codex (com login ou chave de API)
- [**Exemplos**](examples.md) — coisas reais que os clientes pedem ao assistente
- [**Documentos Eletrônicos (eDocs)**](../edocs-mcp/README.md) — aprofundamento nas ferramentas de eDoc: inspecionar/testar o processamento de faturas eletrônicas e gerenciar regras personalizadas de extração/pré-visualização (mesmo endpoint, mesmo login)
- [**Workflows e Cards (DocFlow)**](docflow-mcp/README.md) — gerencie workflows avançados e cards de parceiros

{% hint style="info" %}
**Um único MCP para tudo.** As ferramentas de eDoc e as ferramentas de **Workflows e Cards (DocFlow)** são executadas no **mesmo** endpoint `api.docbits.com/v3/mcp`, com o mesmo login do DocBits. As ferramentas do DocFlow aparecem ali com o prefixo `docflow_` (por exemplo `docflow_list_workflows`); a página do DocFlow as documenta pelos nomes simples. Conectar-se diretamente ao host do DocFlow continua possível, mas não é mais necessário.
{% endhint %}

[Configurar o DocBits com Claude ou Codex](configuration-with-claude-or-codex.md): ligação, prompts, pré-visualizações, alterações versionadas, verificações e reversão.
