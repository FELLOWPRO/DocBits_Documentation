# Encaminhamento de notificações

<figure><img src="../../../../.gitbook/assets/edoc-notification-routing-20261207-pt.png" alt="Página de encaminhamento de notificações com as cinco rotas, a secção Avançado recolhida e os cartões dos agentes disponíveis"><figcaption><p>Encaminhamento de notificações: as rotas, a secção Avançado e os agentes disponíveis.</p></figcaption></figure>

Quando uma fatura eletrónica recebida falha na validação, o DocBits pode notificar o fornecedor sobre o problema. O **Encaminhamento de notificações** permite-lhe decidir que agente de notificação (um agente do AI Workforce que prepara a mensagem) trata cada tipo de resultado, para que, por exemplo, os problemas de dados bancários e os problemas de NIF/IVA recebam cada um uma mensagem adequada.

Abra-o em **Configurações** → **Processamento de Documentos** → **Documentos eletrônicos** → **Ações** (o título da página é **Agentes de notificação da força de trabalho com IA**). Só tem efeito quando **Validate incoming e-invoices** e **Notify supplier on rejection** estão ativados nas [definições de Documentos eletrónicos](README.md).

O DocBits escolhe o prefixo mais longo que corresponde ao código. Por exemplo, `BR-DE-15` tem prioridade sobre `BR-DE-`. Sem correspondência, intervém o agente predefinido. Três erros de IBAN atribuídos ao mesmo agente geram uma só tarefa por validação. Um erro de IVA atribuído a outro agente gera uma tarefa separada.

A rejeição ativa o bloqueio. Se prosseguir, o relatório mantém os erros. O modo de registo apenas converte erros em avisos, exceto quando a verificação teve de parar. Nesse modo não há bloqueio nem notificação ao fornecedor.

A rejeição manual guarda o motivo sem enviar uma mensagem. Antes de contactar o fornecedor, verifique se a validação automática já gerou uma notificação. [Próximo passo e rejeitar um documento](validation-rules/validation-next-step-and-reject.md)

## Rotas de notificação

Escolha quem trata cada tipo de problema de fatura. Tudo o que não estiver listado vai para o agente predefinido:

| Rota | Prefixo de código | Resultados que abrange |
|------|-------------------|------------------------|
| **Regras de negócio EN 16931** | `BR-CO-` | Identificação do vendedor ([BR-CO-26](https://docs.peppol.eu/poacc/billing/3.0/rules/ubl-tc434/BR-CO-26/)) |
| **regras comerciais alemãs** | `BR-DE-` | Resultados de regras de negócio alemãs do XRechnung. |
| **Verificações de IBAN / conta bancária** | `VAL-IBAN-` | Resultados sobre dados de pagamento (dígito de controlo do IBAN, comprimento, país). |
| **IVA** | `VAL-VAT-` | Inclui também as restrições à categoria de IVA. |
| **Todo o resto** | `*` | O recurso predefinido para tudo o que não corresponde acima. |

Para cada rota, escolha o agente responsável no menu pendente.

* **Finalidade:** o menu pendente decide que mensagem o fornecedor recebe para esse tipo de problema.
* **Quando alterar:** quando uma família de resultados precisa de uma mensagem mais específica do que a genérica, por exemplo um pedido de uma conta bancária corrigida para os resultados de IBAN.
* **Guardar:** uma alteração é guardada de imediato quando seleciona um agente, e aparece uma mensagem de confirmação. Não existe um botão Guardar separado.
* **Predefinição:** todas as rotas usam a notificação ao fornecedor predefinida. Escolher **Padrão (agente padrão)** remove a rota, pelo que os resultados passam para o agente predefinido.
* **Risco:** se uma rota apontar para o agente errado, os fornecedores recebem uma mensagem que não se adequa ao problema.

## Avançado (regras de código personalizadas)

A secção **Avançado (regras de código personalizadas)** está recolhida por predefinição. Use-a quando as rotas acima forem demasiado genéricas, por exemplo para enviar uma única regra para um agente específico.

1. Expanda **Avançado (regras de código personalizadas)**.
2. Clique em **Adicionar rota personalizada**.
3. Em **A quais descobertas se aplica?**, escolha uma família de regras ou uma única regra. Só se precisar de um prefixo de código que não esteja na lista, ative **Insira um prefixo personalizado (nível avançado)** e escreva o prefixo.
4. Escolha o **Agente**.
5. Mantenha **Habilitado** ativado para que a rota tenha efeito. Desative-o para manter a rota sem a usar.
6. Clique em **Salvar**.

<figure><img src="../../../../.gitbook/assets/edoc-notification-add-route-20261207-pt.png" alt="A caixa de diálogo Adicionar rota com A quais descobertas se aplica, o interruptor do prefixo personalizado, Agente e Habilitado"><figcaption><p>A caixa de diálogo Adicionar rota, aberta a partir de Avançado (regras de código personalizadas).</p></figcaption></figure>

Uma rota personalizada aplica-se a todos os resultados cujo código começa pelo valor escolhido. Quando várias rotas correspondem, ganha o prefixo mais longo, pelo que uma rota de uma única regra prevalece sobre uma rota de família. Um `*` final é ignorado e o prefixo `*` isolado corresponde a todos os resultados. Sem rotas personalizadas, a secção mostra "No custom routes.". As rotas personalizadas podem voltar a ser eliminadas a partir da lista.

{% hint style="warning" %}
Verifique a atribuição antes de a alterar: se uma rota apontar para o agente errado, os fornecedores recebem uma mensagem que não se adequa ao problema.
{% endhint %}

## Agentes disponíveis

<figure><img src="../../../../.gitbook/assets/einvoice-notification-agents-pt.png" alt="Registo de agentes disponíveis"><figcaption><p>Registo só de leitura dos agentes do AI Workforce</p></figcaption></figure>

A secção **Agentes disponíveis** é um registo só de leitura dos agentes do AI Workforce fornecidos com a sua implementação. Cada cartão mostra a descrição do agente, o nome técnico da tarefa e os prefixos de código de resultado que o agente trata por predefinição:

| Agente | Finalidade | Prefixos predefinidos |
|--------|------------|-----------------------|
| **notificação padrão do fornecedor** | E-mail genérico de notificação ao fornecedor com o código da regra, o nome do campo e uma breve justificação; o agente abrangente. | `*` |
| **Bot bancário — Correções de IBAN/BIC** | Modelo para resultados de dados de pagamento; pede ao fornecedor uma conta bancária corrigida antes de a fatura poder ser paga. | `VAL-IBAN-` |
| **Bot de Impostos — Correções de IVA/número de identificação fiscal** | Explica o formato do NIF/IVA específico do país e pede ao fornecedor uma correção. | `VAL-VAT-` |
| **Bot de Conformidade — KoSIT / B2G** | E-mail centrado na conformidade para rejeições do KoSIT XRechnung e do esquema Schematron da EN 16931; faz referência à regra específica. | `BR-DE-`, `BR-CO-` |
