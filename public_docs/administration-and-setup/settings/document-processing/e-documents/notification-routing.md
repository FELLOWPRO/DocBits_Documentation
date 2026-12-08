# Encaminhamento de notificações

<figure><img src="../../../../.gitbook/assets/einvoice-notification-routing-pt.png" alt="Rotas de notificação"><figcaption><p>Associação dos resultados de validação a agentes</p></figcaption></figure>

Quando uma fatura eletrónica recebida falha na validação, o DocBits pode notificar o fornecedor sobre o problema. O **Encaminhamento de notificações** permite-lhe decidir que agente de notificação (um agente do AI Workforce que prepara a mensagem) trata cada tipo de resultado, para que, por exemplo, os problemas de dados bancários e os problemas de NIF/IVA recebam cada um uma mensagem adequada.

Abra-o em **Settings** → **Document Processing** → **E-Documents** → **Actions** (o título da página é **Notification Routing**). Só tem efeito quando **Validate incoming e-invoices** e **Notify supplier on rejection** estão ativados nas [definições de Documentos eletrónicos](README.md).

Cada resultado bloqueante (gravidade erro ou fatal) aciona exatamente um agente: aquele cujo prefixo do código de resultado corresponde de forma mais específica (o prefixo correspondente mais longo). Por exemplo, um resultado com o código `BR-DE-15` é tratado pela rota das **regras de negócio alemãs** (prefixo `BR-DE-`). Um resultado que não corresponde a nenhuma rota vai para o agente de notificação ao fornecedor predefinido, pelo que as organizações que não configuram nada mantêm o e-mail padrão ao fornecedor.

## Rotas de notificação

Escolha quem trata cada tipo de problema de fatura. Tudo o que não estiver listado vai para o agente predefinido:

| Rota | Prefixo de código | Resultados que abrange |
|------|-------------------|------------------------|
| **Regras de negócio colombianas** | `BR-CO-` | Resultados de regras de negócio com o prefixo `BR-CO-`. |
| **Regras de negócio alemãs** | `BR-DE-` | Resultados de regras de negócio alemãs do XRechnung. |
| **Verificações de IBAN / conta bancária** | `VAL-IBAN-` | Resultados sobre dados de pagamento (dígito de controlo do IBAN, comprimento, país). |
| **Verificações de NIF/IVA** | `VAL-VAT-` | Resultados sobre o formato do NIF/IVA. |
| **Tudo o resto** | `*` | O recurso predefinido para tudo o que não corresponde acima. |

Para cada rota, escolha o agente responsável no menu pendente.

* **Finalidade:** o menu pendente decide que mensagem o fornecedor recebe para esse tipo de problema.
* **Quando alterar:** quando uma família de resultados precisa de uma mensagem mais específica do que a genérica, por exemplo um pedido de uma conta bancária corrigida para os resultados de IBAN.
* **Guardar:** uma alteração é guardada de imediato quando seleciona um agente, e aparece uma mensagem de confirmação. Não existe um botão Guardar separado.
* **Predefinição:** todas as rotas usam a notificação ao fornecedor predefinida. Escolher **Standard (default agent)** remove a rota, pelo que os resultados passam para o agente predefinido.
* **Risco:** se uma rota apontar para o agente errado, os fornecedores recebem uma mensagem que não se adequa ao problema.

## Avançado (regras de código personalizadas)

A secção **Avançado (regras de código personalizadas)** está recolhida por predefinição. Use-a quando as rotas acima forem demasiado genéricas, por exemplo para enviar uma única regra para um agente específico.

1. Expanda **Avançado (regras de código personalizadas)**.
2. Clique em **Add custom route**.
3. Em **What does this route apply to?**, escolha uma família de regras ou uma única regra. Só se precisar de um prefixo de código que não esteja na lista, ative **Enter custom prefix (expert)** e escreva o prefixo.
4. Escolha o **Agent**.
5. Mantenha **Active** ativado para que a rota tenha efeito. Desative-o para manter a rota sem a usar.
6. Clique em **Save**.

Uma rota personalizada aplica-se a todos os resultados cujo código começa pelo valor escolhido. Quando várias rotas correspondem, ganha o prefixo mais longo, pelo que uma rota de uma única regra prevalece sobre uma rota de família. Um `*` final é ignorado e o prefixo `*` isolado corresponde a todos os resultados. Sem rotas personalizadas, a secção mostra "No custom routes.". As rotas personalizadas podem voltar a ser eliminadas a partir da lista.

{% hint style="warning" %}
Verifique a atribuição antes de a alterar: se uma rota apontar para o agente errado, os fornecedores recebem uma mensagem que não se adequa ao problema.
{% endhint %}

## Agentes disponíveis

<figure><img src="../../../../.gitbook/assets/einvoice-notification-agents-pt.png" alt="Registo de agentes disponíveis"><figcaption><p>Registo só de leitura dos agentes do AI Workforce</p></figcaption></figure>

A secção **Agentes disponíveis** é um registo só de leitura dos agentes do AI Workforce fornecidos com a sua implementação. Cada cartão mostra a descrição do agente, o nome técnico da tarefa e os prefixos de código de resultado que o agente trata por predefinição:

| Agente | Finalidade | Prefixos predefinidos |
|--------|------------|-----------------------|
| **Notificação ao fornecedor predefinida** | E-mail genérico de notificação ao fornecedor com o código da regra, o nome do campo e uma breve justificação; o agente abrangente. | `*` |
| **Banking Bot - IBAN/BIC corrections** | Modelo para resultados de dados de pagamento; pede ao fornecedor uma conta bancária corrigida antes de a fatura poder ser paga. | `VAL-IBAN-` |
| **Tax Bot - VAT/tax-ID corrections** | Explica o formato do NIF/IVA específico do país e pede ao fornecedor uma correção. | `VAL-VAT-` |
| **Compliance Bot - KoSIT / B2G** | E-mail centrado na conformidade para rejeições do KoSIT XRechnung e do esquema Schematron da EN 16931; faz referência à regra específica. | `BR-DE-`, `BR-CO-` |
