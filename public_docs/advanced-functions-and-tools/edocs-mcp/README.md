# eDocs MCP

A API do DocBits expõe um servidor **Model Context Protocol (MCP)** com ferramentas para inspecionar e personalizar o processamento de documentos eletrónicos (eDoc). Qualquer cliente compatível com MCP — Claude Code, Claude Desktop ou integrações personalizadas — pode ligar-se e usar essas ferramentas.

## O que pode fazer?

Com as ferramentas do eDocs MCP pode:

- **Inspecionar** como qualquer tipo de documento eletrónico é classificado e quais regras de extração se aplicam
- **Testar** documentos em todo o pipeline de processamento sem gravar na base de dados
- **Criar regras personalizadas** para a sua organização — pré-visualizações XSLT, caminhos de extração, transformações
- **Atualizar** uma regra personalizada com uma nova versão (com ou sem ativação imediata)
- **Eliminar** uma regra personalizada para voltar à predefinição integrada
- **Verificar** se todas as fixtures de eDoc suportadas são processadas corretamente

## Modelo de Permissões

O DocBits vem com uma biblioteca de regras predefinidas integradas, partilhadas por todos os clientes. Estas regras usam o ID de organização reservado `00000000-0000-0000-0000-000000000000`.

**As regras predefinidas são imutáveis via MCP.** Cada ferramenta de gravação verifica o ID da sua organização antes de fazer qualquer pedido. Se ele corresponder à organização predefinida, a operação é rejeitada imediatamente — nenhuma chamada à API é feita.

Os clientes só podem criar, alterar ou eliminar regras **dentro da sua própria organização**. Quando existe uma regra personalizada para a sua organização, ela tem precedência sobre a predefinida. Eliminar uma regra personalizada restaura automaticamente o comportamento predefinido.

```
Your org rule  ──► used if present
      │
      ▼ (if absent)
Default rule   ──► built-in, immutable via MCP
```

## Visão Geral das Ferramentas

**Efeito** mostra se uma ferramenta apenas lê dados (*Leitura*) ou pode alterar algo (*Escrita*). As ferramentas de escrita alteram documentos, configurações ou regras da sua organização, ou iniciam um processamento. **Parâmetros principais** lista os parâmetros mais importantes; `*` indica um parâmetro obrigatório.

### Inspeção (só de leitura)

| Ferramenta | Descrição | Efeito | Parâmetros principais |
| --- | --- | --- | --- |
| `test_electronic_document` | Simulação (dry-run) do pipeline completo de eDoc — classificação, extração, pré-visualização — sem gravar | Leitura | `file_content_base64`, `file_name`, `doc_type` |
| `list_electronic_document_types` | Lista todos os tipos de eDoc suportados com o estado da configuração | Leitura | – |
| `get_extraction_rules` | Mostra as regras XPath usadas para extrair os campos de um determinado tipo de documento | Leitura | `electronic_document_type`\*, `doc_type_key` |
| `get_extracted_fields` | Obtém os campos de cabeçalho extraídos de um documento processado | Leitura | `doc_id`\* |
| `get_extracted_tables` | Obtém os itens de linha extraídos de um documento processado | Leitura | `doc_id`\*, `table_name` |
| `get_preview_pdf` | Recupera o PDF de pré-visualização renderizado por XSLT de um documento | Leitura | `doc_id`\* |
| `get_preview_image` | Recupera uma imagem de página renderizada de um documento processado | Leitura | `doc_id`\*, `page` |
| `extract_edoc_table` | Extrai um ficheiro XML/EDI que fornece e devolve os campos como uma tabela plana, junto com a regra que produziu cada um | Leitura | `file_content_base64`\*, `file_name`, `doc_type` |
| `compare_edoc_extraction` | Compara a extração predefinida e a sua extração personalizada (e, opcionalmente, uma regra candidata) num documento | Leitura | `electronic_document_type`\*, `doc_id`\*, `candidate_value`, `doc_type_key` |

### Personalização (ao nível da organização, organização predefinida bloqueada)

| Ferramenta | Descrição | Efeito | Parâmetros principais |
| --- | --- | --- | --- |
| `list_edoc_custom_attributes` | Lista as substituições personalizadas da sua organização em comparação com as predefinições integradas para um tipo de documento | Leitura | `electronic_document_type`\*, `doc_type_key` |
| `create_edoc_custom_attribute` | Cria uma nova regra personalizada (EXTRACTION_PATHS, TRANSFORMATION ou PREVIEW) | Escrita | `electronic_document_type`\*, `attribute_name`\*, `attribute_value`\*, `doc_type_key` |
| `update_edoc_custom_attribute` | Adiciona uma nova versão de uma regra personalizada, opcionalmente ativando-a imediatamente | Escrita | `attribute_id`\*, `new_value`\*, `activate` |
| `delete_edoc_custom_attribute` | Elimina uma regra personalizada — o sistema volta automaticamente à regra predefinida | Escrita | `attribute_id`\* |
| `preview_edoc_custom_xslt` | Simulação (dry-run) de uma transformação XSLT num documento XML antes de a ativar | Leitura | `attribute_id`\*, `candidate_value`\*, `doc_id`\* |
| `get_edoc_attribute_source` | Obtém o código-fonte editável de um atributo (PREVIEW, EXTRACTION_PATHS, TRANSFORMATION) para o alterar | Leitura | `electronic_document_type`\*, `attribute_name`\*, `doc_type_key`, `source` |
| `list_edoc_attribute_versions` | Histórico de versões de um atributo personalizado: rascunhos e a versão ativa | Leitura | `attribute_id`\*, `include_values` |
| `activate_edoc_attribute_version` | Ativa uma versão ou rascunho específico (é assim que se faz um rollback) | Escrita | `attribute_id`\*, `draft_id`\* |
| `delete_edoc_attribute_draft` | Elimina um rascunho que nunca foi ativado | Escrita | `attribute_id`\*, `draft_id`\* |

### Verificação

| Ferramenta | Descrição | Efeito | Parâmetros principais |
| --- | --- | --- | --- |
| `verify_electronic_documents` | Envia fixtures e verifica de ponta a ponta a classificação, a extração e a pré-visualização | Escrita | `limit`, `fixture_filter`, `pdf_only` |
| `validate_all_edocs` | Executa todas as fixtures de eDoc num pipeline de simulação (dry-run) e comunica os problemas | Leitura | `fixture_filter`, `limit` |

## Tipos de Atributos

Cada regra personalizável tem um tipo e um formato específicos:

| Nome do atributo | Formato | Finalidade |
|----------------|--------|---------|
| `EXTRACTION_PATHS` | JSON | Expressões XPath que mapeiam nós XML para campos do DocBits |
| `TRANSFORMATION` | XSLT | Folha de estilo aplicada ao XML antes da extração |
| `PREVIEW` | XSLT | Folha de estilo que renderiza a pré-visualização em PDF legível por humanos |
| `STRUCTURE_DESCRIPTOR` | JSON | Mapa de estrutura apenas para documentos EDI |

A ferramenta `create_edoc_custom_attribute` infere automaticamente o formato correto a partir do nome do atributo.

## Início Rápido

### Liste o que a sua organização personalizou

```
list_edoc_custom_attributes
  electronic_document_type: "XRECHNUNG 2.1 CII"
```

Devolve duas listas: `custom` (as substituições da sua organização) e `default` (as regras partilhadas que herda).

### Crie uma pré-visualização personalizada para o XRechnung

```
create_edoc_custom_attribute
  electronic_document_type: "XRECHNUNG 2.1 CII"
  attribute_name: "PREVIEW"
  attribute_value: "<xsl:stylesheet ...>...</xsl:stylesheet>"
```

Devolve o novo `attribute_id` — guarde-o para atualizações e eliminação.

### Atualize uma regra personalizada existente

```
update_edoc_custom_attribute
  attribute_id: "069cd17c-673c-7c94-8000-b512417eefe3"
  new_value: "<xsl:stylesheet ...>...</xsl:stylesheet>"
  activate: true
```

Cria uma nova versão e ativa-a. A versão anterior é mantida no histórico.

### Volte à predefinição

```
delete_edoc_custom_attribute
  attribute_id: "069cd17c-673c-7c94-8000-b512417eefe3"
```

Remove a substituição personalizada. O sistema volta imediatamente à regra predefinida integrada.

## Regras de Segurança

| Ação | Permitida |
|--------|---------|
| Ler as regras predefinidas | ✅ Sim |
| Criar uma regra personalizada para a sua organização | ✅ Sim |
| Atualizar uma regra personalizada da sua organização | ✅ Sim |
| Eliminar uma regra personalizada da sua organização | ✅ Sim |
| Modificar ou eliminar as regras predefinidas | ❌ **Nunca** — bloqueado na camada MCP |

Tentar gravar em `00000000-0000-0000-0000-000000000000` devolve:

```json
{
  "error": true,
  "blocked": true,
  "detail": "Writing to the default org is forbidden via MCP. Default rules are immutable and shared across all customers."
}
```

## Regras efetivas e ativação

Se uma nota de crédito eletrónica aparecer como Invoice, siga o [guia de resolução de problemas de classificação](../../administration-and-setup/settings/global-settings/document-types/edi/credit-note-recognized-as-invoice.md). Este explica como verificar a origem personalizada ou predefinida efetivamente utilizada, os códigos de tipo, os Extraction Paths e a ativação segura.

[Configurar o DocBits com Claude ou Codex](../docbits-mcp/configuration-with-claude-or-codex.md): ligação, prompts, pré-visualizações, alterações versionadas, verificações e reversão.
