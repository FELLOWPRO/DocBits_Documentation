# DocFlow MCP

O DocFlow expõe um servidor **Model Context Protocol (MCP)** que permite que assistentes de IA gerenciem workflows e cards de parceiros de forma programática. Qualquer cliente compatível com MCP — Claude Code, Claude Desktop, OpenAI Codex ou integrações personalizadas — pode se conectar e usar essas ferramentas.

## O Que Você Pode Fazer?

Com o DocFlow MCP você pode:

- **Listar, criar, atualizar e excluir** workflows avançados
- **Testar workflows** com documentos reais ou simulados
- **Criar cards personalizados** usando o Partner Card SDK
- **Validar, testar, aprovar e gerenciar** submissões de cards de parceiros
- **Importar cards** diretamente de repositórios GitHub

## Visão Geral das Ferramentas

O DocFlow MCP agrupa as suas ferramentas nas seguintes categorias. Os próprios workflows são criados e editados no designer do DocFlow; o MCP lê, testa, executa e exclui-os. A maioria das ferramentas de workflow e do Card SDK replica endpoints REST existentes — consulte a referência da API para essas. As categorias abaixo abrangem a superfície específica do MCP e os conceitos de workflow necessários para o utilizar.

### Gerenciamento de Workflows

| Ferramenta | Descrição |
|------|-------------|
| `list_workflows` | Listar todos os workflows da organização atual |
| `get_workflow` | Obter detalhes de um workflow específico por ID |
| `delete_workflow` | Excluir um workflow por ID |
| `list_workflow_variables` / `set_workflow_variable` | Ler e definir variáveis de workflow |

### Teste de Workflows

| Ferramenta | Descrição |
|------|-------------|
| `test_advanced_workflow` | Testar a execução de um workflow avançado com documento opcional |
| `run_workflow_with_assertions` | Popular variáveis, executar um workflow com o executor real e verificar o resultado |
| `list_test_scenarios` | Listar todos os cenários de teste de workflow |
| `list_cards` | Listar cards/ações de workflow disponíveis |
| `search_workflow_logs` / `get_workflow_log_detail` | Localizar e inspecionar execuções de workflow |

### Gerenciamento do Card SDK

| Ferramenta | Descrição |
|------|-------------|
| `sdk_list_submissions` | Listar todas as submissões de cards de parceiros |
| `sdk_get_submission_status` | Obter o status de validação de uma submissão |
| `sdk_approve_card` | Aprovar um card de parceiro validado (admin) |
| `sdk_reject_card` | Rejeitar uma submissão de card de parceiro (admin) |
| `sdk_delete_submission` | Desativar ou excluir uma submissão (admin) |
| `sdk_list_cards_picker` | Listar todos os cards habilitados com flags de função |

### Desenvolvimento do Card SDK

| Ferramenta | Descrição |
|------|-------------|
| `sdk_create_card` | Criar um novo card de parceiro a partir de código-fonte |
| `sdk_validate_card` | Executar o pipeline de validação sem salvar |
| `sdk_test_card` | Executar um card em um ambiente isolado (sandbox) |
| `sdk_import_github` | Importar um app de parceiro do GitHub |

## Primeiros Passos

1. [Configure seu cliente MCP](setup-and-configuration.md)
2. Aprenda sobre as [Ferramentas de Workflow](workflow-tools.md)
3. Explore as [Ferramentas do Card SDK](card-sdk-tools.md)
4. Siga os [Exemplos](examples.md) completos

{% hint style="info" %}
O DocFlow MCP usa transporte **Streamable HTTP**. O endpoint do servidor é `/v3/mcp/` no host do DocFlow (por exemplo, `https://docflow.docbits.com/v3/mcp/`). Consulte [Configuração e Instalação](setup-and-configuration.md) para a lista completa de URLs.
{% endhint %}
