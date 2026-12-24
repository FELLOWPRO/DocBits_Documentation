# Exemplos

Depois de o DocBits MCP estar ligado (consulte [Configuração e instalação](setup-and-configuration.md)), fala com o seu assistente em linguagem natural — é ele que escolhe as ferramentas do DocBits adequadas. Abaixo encontram-se situações realistas do dia a dia dos clientes, com o tipo de pedido que escreveria e as ferramentas que o assistente utiliza nos bastidores.

{% hint style="info" %}
Funcionam da mesma forma no Claude Code, no Gemini CLI e no Codex — os pedidos são em linguagem natural, não comandos.
{% endhint %}

## Ajuda rápida no chat do DocBits

Abra as **Configurações** do DocBits e clique na **lâmpada**. Faça uma pergunta breve na página relevante e pressione **Enter**. Não é preciso saber o nome da ferramenta. As imagens mostram a navegação em uma organização de teste e não comprovam que uma ferramenta MCP foi executada.

A pergunta depende da sua tarefa. O chat requer acesso às configurações e o assistente deve estar ativo. Apenas administradores da organização podem confirmar as alterações propostas. Se não tiver acesso, encaminhe a pergunta ao administrador. O assistente de validação do documento explica os campos que bloqueiam o processo e não altera as configurações.

### Cliente · faltam faturas

> Onde verifico falhas de importação FTP e o intervalo entre tentativas? Não mostre dados de conexão nem altere nada.

Abra a página de importação e pergunte sobre os erros de FTP. Acesse a configuração pelo cartão e confira a conexão e a última importação. A ausência de erros de autenticação não garante o sucesso da importação.

<figure><img src="../../.gitbook/assets/mcp-assistant-a04-20261212-pt.png" alt="Assistente de configurações · Onde verifico falhas de importação FTP e o intervalo entre tentativas?" width="375"><figcaption><p>Assistente de configurações · Onde verifico falhas de importação FTP e o intervalo entre tentativas?</p></figcaption></figure>

### Consultoria júnior · configurar notas de crédito

> Onde encontro as configurações dos campos das notas de crédito (CREDIT_NOTE)? Mostre o link sem alterar nada.

Na página de tipos de documento, pergunte onde estão os campos das notas de crédito. Abra o cartão de campos e confira o grupo correspondente antes de criar um campo.

<figure><img src="../../.gitbook/assets/mcp-assistant-a03-20261212-pt.png" alt="Assistente de configurações · Onde encontro as configurações dos campos das notas de crédito (CREDIT_NOTE)?" width="375"><figcaption><p>Assistente de configurações · Onde encontro as configurações dos campos das notas de crédito (CREDIT_NOTE)?</p></figcaption></figure>

### Consultoria sênior · verificar uma regra

> Onde está o registro de execução das regras de validação personalizadas (Rule Execution Log)? Mostre o link sem alterar nada.

Abra o registro indicado e procure a execução pelo ID do documento. Identifique a regra que sinalizou o campo antes de considerar uma alteração.

<figure><img src="../../.gitbook/assets/mcp-assistant-u04-20261212-pt.png" alt="Assistente de configurações · Onde está o registro de execução das regras de validação personalizadas (Rule Execution Log)?" width="375"><figcaption><p>Assistente de configurações · Onde está o registro de execução das regras de validação personalizadas (Rule Execution Log)?</p></figcaption></figure>

### Consultoria sênior · divergência em um pedido

> Onde verifico as tolerâncias de quantidade e preço unitário na associação de pedidos (PO Matching)? Não altere nada.

Abra as configurações do tipo de documento. Compare as tolerâncias de quantidade e preço unitário com o documento. Verifique a unidade de medida antes de alterar os limites.

<figure><img src="../../.gitbook/assets/mcp-assistant-s11-20261212-pt.png" alt="Assistente de configurações · Onde verifico as tolerâncias de quantidade e preço unitário na associação de pedidos (PO Matching)?" width="375"><figcaption><p>Assistente de configurações · Onde verifico as tolerâncias de quantidade e preço unitário na associação de pedidos (PO Matching)?</p></figcaption></figure>

### Administração da organização · alterar a extração de códigos QR

> Proponha desativar a extração de códigos QR (QR_CODE_EXTRACTION). Mostre a alteração para confirmação.

Peça ao assistente que mostre o que mudaria ao desativar a extração de códigos QR. O nome técnico na imagem é opcional. O link abre a página de configuração. **Aplicar** abre a prévia.

<figure><img src="../../.gitbook/assets/mcp-assistant-a02-20261212-pt.png" alt="Administração da organização · alterar a extração de códigos QR" width="375"><figcaption><p>Administração da organização · alterar a extração de códigos QR</p></figcaption></figure>

<figure><img src="../../.gitbook/assets/mcp-assistant-confirm-20261212-pt.png" alt="Prévia da extração de códigos QR para toda a organização" width="375"><figcaption><p>Prévia da extração de códigos QR para toda a organização</p></figcaption></figure>

Confira a organização e a mudança de **Ativado para Desligado**. Ao cancelar, como neste exemplo, o valor permanece igual. Confirme apenas depois de verificar e aprovar a alteração. Consulte o valor novamente e confira o prazo para desfazer, se a opção estiver disponível.

## Ver os exemplos em vídeo

Consulte [O DocBits MCP na prática](video-examples/README.md): trabalho diário, administração, planeamento de Workflow e informações do Infor com gráficos e briefings matinais.

## Fazer a triagem da fila de trabalho

> *"Quantos documentos estão à espera de validação e de que tipos são?"*

Utiliza `get_pending_documents_count`, `get_pending_tasks_detail`, `get_top_document_types`. O assistente resume o trabalho pendente e pode aprofundar qualquer documento.

> *"Mostre-me as faturas que deram erro hoje e diga-me porquê."*

Utiliza `search_documents` / `query_document_dashboard` + `get_document_logs` para encontrar os documentos com erro e explicar a falha a partir dos registos.

## Encontrar e inspecionar um documento

> *"Abra a fatura INV-2026-00231 e mostre os campos extraídos e as linhas de item."*

Utiliza `get_document_by_name`, `get_extracted_fields`, `get_extracted_tables`. O assistente devolve os dados do cabeçalho e a tabela, e pode obter a imagem da página com `get_page_image` se quiser ver a origem.

> *"Pesquise todos os documentos do fornecedor 'ACME GmbH' do mês passado acima de €10.000."*

Utiliza `search_documents` / `query_document_dashboard` com filtros por campo.

## Corrigir e aprovar

> *"No documento 84213, defina o número de PO como 4500098123 e a data de vencimento como 2026-07-15 e, em seguida, valide-o."*

Utiliza `update_document_fields` e depois `validate_document`. O assistente comunica quaisquer erros de validação para que os possa corrigir.

> *"Valide e exporte o documento 84213 para o ERP, mas mostre-me primeiro a pré-visualização da exportação."*

Utiliza `get_export_preview` e, depois de confirmar, `validate_and_export`.

## Corrigir uma extração de tabela

> *"A tabela de linhas de item desta guia de entrega tem duas linhas em falta: volte a extraí-la com IA, oculte a coluna *Charges* e mantenha isso para as próximas guias de entrega com este layout."*

Utiliza `extract_table_ai` para voltar a executar a tabela de IA no documento, `apply_ai_table_formatting` para ocultar a coluna e `save_table_training_rules` para guardar o resultado para o layout reconhecido; a guia de entrega seguinte com este layout é extraída da mesma forma. `get_extracted_tables` mostra a tabela final. Útil para documentos em que a extração baseada em regras não detetou linhas.

## Análises e relatórios

> *"Dê-me um resumo executivo deste mês: tendência de volume, taxa touchless e os 5 principais tipos de documento."*

Utiliza `get_executive_summary`, `get_volume_trends`, `get_success_rates`, `get_top_document_types`. Ideal para uma atualização rápida à gestão sem abrir o Dashboard.

## Faturação eletrónica (eDocs)

> *"Que formatos de fatura eletrónica estão ativados para nós e este ficheiro ZUGFeRD é extraído corretamente?"*

Utiliza `list_electronic_document_types` + `test_electronic_document` e, em seguida, `verify_electronic_documents` para confirmar os campos extraídos.

## Alterações de configuração

> *"Ative a extração de códigos QR para a nossa organização e confirme que a preferência está definida."*

Utiliza `set_preference` (que limpa a cache automaticamente) + `get_preference` para confirmar. As chaves para a extração de documentos estão listadas em [Chaves de preferência](../../administration-and-setup/settings/document-processing/classification-and-extraction/README.md#chaves-de-preferencia).

> *"Liste os nossos tipos de documento e mostre as definições de campos de 'Invoice'."*

Utiliza `list_document_types` + `get_field_settings`.

## Verificar configurações e diagnosticar problemas com o MCP

Consulte as ferramentas disponíveis na sua conexão. Elas dependem da versão, das permissões e dos módulos ativos. As capturas de tela mostram onde conferir os resultados no DocBits. Confirme cada alteração separadamente, inclusive ao desfazê-la.

### Quais tipos de documento seriam alterados?

> Mostre as configurações das notas de crédito e uma prévia das alterações. Aguarde minha autorização.

![Tipos de documento com controles separados para ativação e extração](../../.gitbook/assets/doctypes-activation-20261207-pt.png)

Confira a linha e o controle. Se o valor atual mudar, solicite outra prévia.

| Tarefa|Ferramentas MCP |
| --- | --- |
| Localizar uma configuração|`find_setting` localiza configurações. `run_config_checks` verifica a configuração atual. `search_docs` pesquisa a ajuda pública. |
| Alterar um valor|`apply_setting` exibe a prévia. Após a confirmação, `confirm_setting_change` salva o valor. `undo_setting_change` restaura o valor anterior. |
| Alterar configurações relacionadas|Verifique o alcance com `preview_settings_action`. Confirme com `confirm_settings_action` e use `undo_settings_action` para desfazer a alteração após autorização. |

### Por que faltam importações?

> Compare as falhas de e-mail e FTP sem revelar dados da conexão nem fazer alterações.

![Opções de importação FTP para selecionar arquivos e repetir tentativas](../../.gitbook/assets/import-ftp-wizard-options-20261207-pt.png)

Verifique o padrão do nome do arquivo e o intervalo entre tentativas. O resumo da conexão omite caminhos e padrões.

| Tarefa|Ferramentas MCP |
| --- | --- |
| Verificar as fontes|`read_import_email` lista as caixas de correio. `read_import_ftp` mostra o estado do FTP e as tentativas com falha. Compare com a última importação bem-sucedida. |

### Por que o campo foi sinalizado?

> Mostre os resultados registrados para esta fatura. Teste uma regra sem salvar alterações.

![Registro de execução de regras com filtros de documento e resultado](../../.gitbook/assets/rule-execution-logs-dashboard-dialog-20261207-pt.png)

No NOVA, use o ID do documento para localizar a execução. Uma regra ativa pode não ter sido executada.

| Tarefa|Ferramentas MCP |
| --- | --- |
| Verificar os resultados|`list_validation_rules` lista as regras do tipo de documento. `explain_document_rules` explica os resultados registrados. |
| Testar uma regra|Passe `document_id` e apenas um dos parâmetros `rule_id` ou `rule` para `test_validation_rule`. Consulte as propostas de melhoria separadamente com `list_improvement_requests`. |

### Por que o pedido não foi associado?

> Verifique se o pedido chegou e mostre divergências recorrentes para este fornecedor. Mantenha as tolerâncias atuais.

![Configurações do pedido com tolerâncias de quantidade e preço unitário](../../.gitbook/assets/doc-type-settings-po-card-20261207-pt.png)

Verifique a unidade de medida antes de considerar um aumento da tolerância.

| Tarefa|Ferramentas MCP |
| --- | --- |
| Verificar a importação|`get_po_sync_status` busca o número exato do pedido. `read_po_matching` mostra as configurações atuais de associação. |
| Identificar padrões|`touchless_get_po_match_patterns` usa `supplier_key` para analisar falhas de associação automática resolvidas manualmente nos últimos 90 dias. |

## Estado e diagnóstico

> *"A API do DocBits e o worker de processamento estão operacionais neste momento? Com que utilizador estou ligado?"*

Utiliza `check_api_health`, `check_celery_health`, `get_current_user`.

---

## Dicas

- **Seja específico quanto ao documento** — um ID ou um nome de ficheiro exato é o mais rápido; caso contrário, o assistente pesquisa primeiro.
- **Peça uma pré-visualização antes de exportar** — `get_export_preview` mostra um resumo dos campos de cabeçalho e das linhas com correspondência antes de `validate_and_export` iniciar a exportação. Não é o ficheiro enviado para o ERP.
- **As permissões aplicam-se** — o assistente só pode fazer o que o seu utilizador do DocBits ou a sua chave de API estiver autorizado a fazer. As aprovações e exportações respeitam o seu perfil e as ACL.
- **Cuidado em produção** — o MCP atua sobre dados reais. Em ambientes de cliente/produção, prefira ações de leitura/pré-visualização e confirme antes de aprovar, exportar ou eliminar.
