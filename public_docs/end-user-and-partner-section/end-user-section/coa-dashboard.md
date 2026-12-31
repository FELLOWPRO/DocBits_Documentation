# Certificados de análise no painel COA

Precisa de confirmar os resultados de um certificado de análise (COA)? O painel COA reúne os certificados da sua organização a que tem acesso. Se souber o identificador do documento, pode localizar diretamente o certificado.

## Verificar o acesso

A sua organização tem de ativar a opção `COA_DASHBOARD`. Se a entrada não aparecer no menu ou vir uma mensagem em vez da lista, peça ao administrador que verifique a opção e as suas permissões. Se necessário, contacte o [suporte técnico](technical-support-in-docbits/README.md).

<figure><img src="../../.gitbook/assets/diagnostic-coa-pt-20261231.png" alt="Mensagem de acesso recusado ao painel COA"><figcaption><p>Quando o acesso está bloqueado, o botão à esquerda permite voltar ao painel principal.</p></figcaption></figure>

## Procurar um certificado

1. Introduza o identificador do documento. A lista é atualizada à medida que escreve. Cada nova pesquisa começa na primeira página.
2. Para filtrar por estado, selecione o ícone dos controlos deslizantes junto à pesquisa. Para voltar a ver todos os certificados, limpe os filtros no mesmo menu ou selecione o total acima da lista.
3. O botão de atualização junto às definições das colunas recarrega a lista com os filtros ativos. Por baixo da tabela pode mudar de página e escolher entre 10, 20, 25 ou 50 documentos por página.

## Interpretar as colunas

A tabela apresenta **dados fictícios**. Use os nomes dos campos para identificar as colunas correspondentes.

| Campo | Significado | Exemplo |
| --- | --- | --- |
| `Document_id` | Identificador único do certificado | COA-001 |
| `Status` | Estado do processamento numa etiqueta colorida | Em verificação |
| `Filename` | Nome do ficheiro carregado | Amostra-001.pdf |
| `Created_on` | Data e hora de criação | 12/10/2026 às 09:30 |
| `Sub_org_name` | Suborganização a que pertence o certificado | Laboratório Norte |

Ordene a lista com as setas dos cabeçalhos. Arraste as colunas para mudar a sua posição. O DocBits guarda a disposição na sua conta. O ícone das colunas junto à pesquisa permite [mostrar ou ocultar colunas](dashboard/change-document-columns.md).

## Verificar os dados

Selecione a linha do certificado. No [ecrã de validação](validation-screen/README.md), em `/certificate-of-analysis/:id`, pode verificar os valores extraídos, associar códigos de barras aos campos e guardar ou exportar o documento.

Consulte também a [visão geral do painel](dashboard/README.md) e as instruções para [filtrar documentos](dashboard/filtering-documents.md).
