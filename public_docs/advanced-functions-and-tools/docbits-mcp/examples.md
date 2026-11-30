# Exemplos

Depois de o DocBits MCP estar ligado (consulte [Configuração e instalação](setup-and-configuration.md)), fala com o seu assistente em linguagem natural — é ele que escolhe as ferramentas do DocBits adequadas. Abaixo encontram-se situações realistas do dia a dia dos clientes, com o tipo de pedido que escreveria e as ferramentas que o assistente utiliza nos bastidores.

{% hint style="info" %}
Funcionam da mesma forma no Claude Code, no Gemini CLI e no Codex — os pedidos são em linguagem natural, não comandos.
{% endhint %}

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

> *"A tabela de linhas de item desta guia de entrega tem duas linhas em falta: volte a extraí-la com IA, oculte a coluna *Charges* e mantenha isso para este fornecedor."*

Utiliza `extract_table_ai` para voltar a executar a tabela de IA no documento, `apply_ai_table_formatting` para ocultar a coluna e `save_table_training_rules` para guardar o resultado para o fornecedor; a guia de entrega seguinte desse fornecedor é extraída da mesma forma. `get_extracted_tables` mostra a tabela final. Útil para documentos em que a extração baseada em regras não detetou linhas.

## Análises e relatórios

> *"Dê-me um resumo executivo deste mês: tendência de volume, taxa touchless e os 5 principais tipos de documento."*

Utiliza `get_executive_summary`, `get_volume_trends`, `get_success_rates`, `get_top_document_types`. Ideal para uma atualização rápida à gestão sem abrir o Dashboard.

## Faturação eletrónica (eDocs)

> *"Que formatos de fatura eletrónica estão ativados para nós e este ficheiro ZUGFeRD é extraído corretamente?"*

Utiliza `list_electronic_document_types` + `test_electronic_document` e, em seguida, `verify_electronic_documents` para confirmar os campos extraídos.

## Dados mestres e enriquecimento de fornecedores

> *"Adicione um novo fornecedor (nome, IVA, IBAN) aos dados mestres e, em seguida, volte a executar o Lookup de fornecedor no documento 84500."*

Utiliza `upsert_vendor_master_data` + `trigger_supplier_lookup`.

## Alterações de configuração

> *"Ative a extração de códigos QR para a nossa organização e confirme que a preferência está definida."*

Utiliza `set_preference` (que limpa a cache automaticamente) + `get_preference` para confirmar.

> *"Liste os nossos tipos de documento e mostre as definições de campos de 'Invoice'."*

Utiliza `list_document_types` + `get_field_settings`.

## Estado e diagnóstico

> *"A API do DocBits e o worker de processamento estão operacionais neste momento? Com que utilizador estou ligado?"*

Utiliza `check_api_health`, `check_celery_health`, `get_current_user`.

---

## Dicas

- **Seja específico quanto ao documento** — um ID ou um nome de ficheiro exato é o mais rápido; caso contrário, o assistente pesquisa primeiro.
- **Peça uma pré-visualização antes de exportar** — `get_export_preview` permite confirmar o payload do ERP antes de `validate_and_export` o enviar.
- **As permissões aplicam-se** — o assistente só pode fazer o que o seu utilizador do DocBits ou a sua chave de API estiver autorizado a fazer. As aprovações e exportações respeitam o seu perfil e as ACL.
- **Cuidado em produção** — o MCP atua sobre dados reais. Em ambientes de cliente/produção, prefira ações de leitura/pré-visualização e confirme antes de aprovar, exportar ou eliminar.
