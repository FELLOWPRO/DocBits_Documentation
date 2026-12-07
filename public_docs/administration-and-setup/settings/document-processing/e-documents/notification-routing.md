# Encaminhamento de notificações

<figure><img src="../../../../.gitbook/assets/einvoice-notification-routing-pt.png" alt="Rotas de notificação"><figcaption><p>Associação dos resultados de validação a agentes</p></figcaption></figure>

Quando uma fatura eletrónica recebida falha na validação, o DocBits pode notificar o fornecedor sobre o problema. O **Encaminhamento de notificações** permite-lhe decidir que agente de notificação (um agente do AI Workforce que prepara a mensagem) trata cada tipo de resultado, para que, por exemplo, os problemas de dados bancários e os problemas de NIF/IVA recebam cada um uma mensagem adequada.

Abra-o em **Settings** → **Document Processing** → **E-Documents** → **Notification Routing**. Só tem efeito quando **Validate incoming e-invoices** está ativado nas [definições de Documentos eletrónicos](README.md).

Cada resultado bloqueante aciona exatamente um agente: aquele cujo prefixo do código de resultado corresponde de forma mais específica (o prefixo correspondente mais longo). Por exemplo, um código de resultado que começa por um prefixo de regra de negócio alemã é tratado pela rota das **regras de negócio alemãs**. Um resultado que não corresponde a nenhuma rota vai para o agente de notificação ao fornecedor predefinido.

## Rotas de notificação

Escolha quem trata cada tipo de problema de fatura. Tudo o que não estiver listado vai para o agente predefinido:

| Rota | Resultados que abrange |
|------|------------------------|
| **Regras de negócio colombianas** | Resultados de regras de negócio específicas da Colômbia. |
| **Regras de negócio alemãs** | Resultados de regras de negócio específicas da Alemanha. |
| **Verificações de IBAN / conta bancária** | Resultados sobre dados de pagamento (dígito de controlo do IBAN, comprimento, país). |
| **Verificações de NIF/IVA** | Resultados sobre o formato do NIF/IVA. |
| **Tudo o resto** | O recurso predefinido para tudo o que não corresponde acima. |

Para cada rota, escolha o agente responsável no menu pendente. **Avançado (regras de código personalizadas)** permite encaminhar por um código de resultado exato quando precisa de um controlo mais fino do que as rotas acima.

{% hint style="warning" %}
Verifique a atribuição antes de a alterar: se uma rota apontar para o agente errado, os fornecedores recebem uma mensagem que não se adequa ao problema.
{% endhint %}

## Agentes disponíveis

<figure><img src="../../../../.gitbook/assets/einvoice-notification-agents-pt.png" alt="Registo de agentes disponíveis"><figcaption><p>Registo só de leitura dos agentes do AI Workforce</p></figcaption></figure>

A secção **Agentes disponíveis** é um registo só de leitura dos agentes do AI Workforce fornecidos com a sua implementação, por exemplo:

| Agente | Finalidade |
|--------|------------|
| **Notificação ao fornecedor predefinida** | E-mail genérico de notificação ao fornecedor; o agente abrangente quando nenhum agente mais específico corresponde. |
| **Banking Bot** | Modelo especializado para resultados de dados de pagamento (correções de IBAN/BIC). |
| **Tax Bot** | Notificação ao fornecedor específica para NIF/IVA. |
| **Compliance Bot** | Agente de notificação para resultados relacionados com conformidade. |

Cada agente mostra também os prefixos de código de resultado que trata por predefinição.
