# Touchless Intelligence: diagnóstico de fornecedores e clusters de problemas

<!-- touchless-admin-video-v2-20261104:start -->
**Capítulo do vídeo (versão de revisão):** [Investigar problemas recorrentes](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/touchless-intelligence-preview-admin/v2/pt.html#chapter=06).
<!-- touchless-admin-video-v2-20261104:end -->


Clique em um fornecedor na fila para abrir a sua página de diagnóstico.

<figure><img src="../../../.gitbook/assets/touchless-supplier-detail-pt.png" alt="A página Supplier Diagnosis com cartões de resultados, tendência e dois clusters de problemas"><figcaption><p>A página Supplier Diagnosis: cartões de resultados, tendência com seletor de período e dois clusters de problemas ordenados por ganho esperado. Organização de exemplo com dados de demonstração; os nomes dos fornecedores são fictícios.</p></figcaption></figure>

A página mostra:

* **Quatro cartões de resultados finais**: Pure Touchless, AP Touchless, AP assisted e exceção de processo; cada um abre os documentos.
* **A tendência** com o seu próprio seletor de período: 30 dias, 90 dias, 6 meses, 1 ano ou um intervalo personalizado (até dois anos). Isso altera apenas o gráfico.
* **Clusters de problemas** (veja abaixo).
* **Change history** (histórico de alterações): as alterações que você aplicou para este fornecedor e o que elas fizeram.
* **Recent examples** (exemplos recentes): documentos de exemplo, em duas abas: **Needed attention** e **Went touchless**.
* **Diagnose supplier with AI** (diagnosticar o fornecedor com IA): analisa todos os clusters do fornecedor (administradores).

Uma nota curta explica uma página vazia, por exemplo: *5 documents from this supplier are still being processed and have no analysis result yet.* ou *All 40 completed documents from this supplier ran touchless: there is nothing to diagnose.*

### Clusters de problemas

Um **cluster** agrupa os documentos de um fornecedor que pararam pelo **mesmo primeiro motivo**. Em vez de 40 problemas individuais, você vê "3 problemas".

<figure><img src="../../../.gitbook/assets/touchless-issue-cluster-pt.png" alt="Um cartão de cluster de problemas aberto com o primeiro bloqueio, o que alterar e a proposta de alteração"><figcaption><p>Um cartão de cluster aberto: o primeiro bloqueio, <strong>What to change</strong> e uma <strong>Change proposal</strong> com risco, escopo e perguntas em aberto. Aqui o cluster abrange 58 documentos e vale +18,7 pp. Organização de exemplo com dados de demonstração; os nomes dos fornecedores são fictícios.</p></figcaption></figure>

**Exemplo de cluster (ilustrativo).**

* **Headline**: *Required field missing* na etapa *Field Validation*
* **Affected**: 28 documentos. **Recoverable**: 28 documentos. **Expected lift**: +2,8 pp
* **Suspected cause**: o fornecedor imprime o número do PO abaixo da tabela, onde a extração não procura
* **What to check next**: compare o número de encomenda impresso e extraído, depois a configuração de extração antes de propor alterações
* **Owner**: Consultant. **Confidence**: Medium. **Source**: Hypothesis

O que um cartão de cluster mostra:

| Parte | Significado |
| --- | --- |
| **First blocker** e **stage** | O motivo e a etapa do pipeline em que os documentos param. Há mais de 30 motivos, por exemplo *Supplier not identified*, *Purchase order not found*, *Unit price outside PO tolerance*, *Rejected by the ERP*, *E-invoice validation failed* |
| **Affected / Recoverable / Expected lift** | Quantos documentos, quantos podem ser recuperados, quantos pontos percentuais isso renderia |
| **Suspected cause / Confirmed cause** | O que o DocBits acha (ou o que uma pessoa confirmou) ser o motivo |
| **Evidence** e **Missing evidence** | Em que o achado se baseia e o que o DocBits **não** conseguiu estabelecer. Leia **Missing evidence** antes de confiar no resto |
| **What to change** | Passos concretos com links **Open** para as configurações. Uma etiqueta informa o tipo: *Configuration change*, *Master data change*, *Supplier template change*, *Process change*, *Supplier action needed*, *Not fixable* |
| **Owner** | DocBits, Customer, Consultant, Supplier ou Unassigned |
| **Sample documents** | Documentos reais do cluster para você examinar |

**Fixable in DocBits** e **Supplier action only** são exibidos em dois grupos. Em *Supplier action only*, nada no DocBits altera o resultado: o fornecedor precisa corrigir o documento e enviá-lo de novo.

### De onde vem uma recomendação

Toda causa mostra a sua **fonte**, para que você possa distinguir um achado derivado de um palpite:

| Fonte | Significado |
| --- | --- |
| **Deterministic** / **Rule-based** | Uma regra a derivou a partir da evidência registrada do pipeline. Nenhum modelo de linguagem foi usado |
| **Hypothesis** | Um modelo de linguagem a propôs a partir da evidência do cluster. Trate-a como uma pista e verifique antes de agir |
| **Confirmed** | Uma pessoa revisou a evidência e confirmou a causa |

Os textos de IA são escritos no idioma da sua organização. Se um cluster foi analisado em outro idioma, use **Analyse in this language**.

### Quando uma análise está desatualizada

Uma análise de IA descreve os documentos do dia em que foi escrita. Se o cluster mudou desde então, o cartão mostra uma nota, por exemplo _Análise de 3 de dezembro com base em 28 documentos, atualmente 41._ Ao lado, **Reanalisar** escreve uma nova análise a partir dos documentos atuais. Como qualquer análise de IA, está disponível para administradores. Sem a nota, a análise ainda corresponde ao cluster.

## Clusters de PO Matching

Se o primeiro bloqueio de um cluster for um motivo de PO Matching (por exemplo, *PO item mismatch* ou *Purchase order not found*), o cartão do cluster mostra como o DocBits tenta fazer o match da fatura com o pedido de compra. Veja [Diagnóstico de PO Matching](touchless-po-matching-diagnosis.md).

## Quem deve corrigir os dados?

| Prova | Onde agir |
| --- | --- |
| Original e extração diferem | Extração ou configuração do fornecedor |
| Extração correta, erro Infor de preço/quantidade/unidade confirmado | Origem; AP coordena compras ou responsáveis pelos dados |
| Infor correto, cópia antiga/incompleta | Importação ou integração ERP |
| Valores diferentes, acordo desconhecido | Esclarecimento de negócio; causa não confirmada |

A categoria AP do fornecedor é apenas aprovação; a taxa combinada inclui também Pure. Separe resolução imediata da fatura e eliminação duradoura da causa. Um cluster sozinho não prova o conteúdo histórico no Infor. Veja o [exemplo prático do Infor](touchless-po-matching-diagnosis.md#worked-example-correct-extraction-different-infor-data).

Ferramentas e classificação de ações em [Touchless com MCP](touchless-mcp.md).

## Páginas relacionadas

* [Touchless Intelligence](../../touchless-intelligence.md)
* [Diagnóstico de PO Matching](touchless-po-matching-diagnosis.md)
* [Rastreamento do documento](touchless-document-trace.md)
* [Propostas de alteração e relatórios](touchless-change-proposals.md)

<!-- Documentation review 2026-11-04: extraction quality vs process outcomes; KPI and terminal-outcome definitions checked against DocBits_API c51f350c728acb8ac964098d15f7b006bce273f4, module/automation_intelligence/kpi.py and bucket.py. Existing native screenshots retained and checked separately from illustrative examples. -->

<!-- Completion review 2026-11-04: owned synthetic PO examples, MCP schema/read evidence, human-action classification, KPI labels and screenshot proof limits. -->
