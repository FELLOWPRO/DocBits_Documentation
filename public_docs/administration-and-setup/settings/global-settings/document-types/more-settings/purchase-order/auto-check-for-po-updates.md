# Verificação automática de atualizações de PO

As ordens de compra mudam no seu ERP depois de o DocBits as ter carregado: são adicionadas linhas, quantidades ou preços são ajustados, ou outras faturas consomem parte da ordem. A opção **Verificação automática de atualizações de PO** garante que quem faz a correspondência de uma fatura trabalha com os dados atuais da ordem de compra e não com uma cópia desatualizada.

## Onde encontrar

**Configurações → Processamento de documentos → Tipos de documentos**, selecione o ícone de engrenagem (**Mais configurações**) no cartão do tipo de documento, abra a secção **Ordem de compra** e ative **Verificação automática de atualizações de PO**.

<div align="center" data-full-width="false"><figure><img src="../../../../../../.gitbook/assets/image (411).png" alt="Interruptor Verificação automática de atualizações de PO ativado, com uma seta a apontar para ele"><figcaption><p>O interruptor <strong>Verificação automática de atualizações de PO</strong> na secção Ordem de compra.</p></figcaption></figure></div>

## O que acontece quando está ativada

Sempre que um utilizador abre o ecrã **Correspondência de Pedido de Compra** de um documento, o DocBits compara os dados da ordem de compra guardados no documento com os dados atuais da ordem de compra. Uma ordem de compra conta como **atualizada** quando:

* o número de linhas é diferente, ou
* uma linha foi alterada desde que foi carregada, ou o seu preço unitário calculado é diferente.

A quantidade consumida das linhas (quanto de cada linha já está correspondido por outros documentos) é atualizada em silêncio e não conta como atualização.

Para uma ordem de compra atualizada, aparece um **ícone de informação** junto ao ícone de atualizar, ao lado do número da ordem de compra. O ícone indica ao utilizador que a ordem de compra deve ser atualizada antes de serem tomadas decisões.

<div align="left"><figure><img src="../../../../../../.gitbook/assets/image (414).png" alt="Número da ordem de compra com uma seta a apontar para o ícone de informação junto ao ícone de atualizar"><figcaption><p>O ícone de informação junto ao ícone de atualizar assinala uma ordem de compra atualizada.</p></figcaption></figure></div>

Para carregar os dados atuais, clique no **ícone de atualizar** junto ao número da ordem de compra.

<div align="left"><figure><img src="../../../../../../.gitbook/assets/image (415).png" alt="Número da ordem de compra com uma seta a apontar para o ícone de atualizar"><figcaption><p>Clique no ícone de atualizar para carregar os dados atuais da ordem de compra.</p></figcaption></figure></div>

## Atualizar automaticamente

Quando **Verificação automática de atualizações de PO** está ativada, aparece por baixo dela um segundo interruptor, **Atualização automática dos dados de PO**. Com **Atualização automática dos dados de PO** ativada, o DocBits atualiza por si só as ordens de compra atualizadas e executa de novo a correspondência automática de ordens de compra, de modo que os utilizadores não precisam de clicar no ícone de atualizar. Enquanto uma ordem de compra aguarda atualização, a exportação automática do documento fica retida.

## Quando utilizar

* Ative-a se as ordens de compra do seu ERP mudam com frequência entre a receção da fatura e a correspondência.
* Deixe-a desativada se as ordens de compra são estáveis. A verificação acrescenta uma consulta dos dados atuais da ordem de compra sempre que o ecrã de correspondência é aberto.

{% hint style="warning" %}
Uma atualização substitui os dados da ordem de compra no documento pelos dados atuais do ERP. Verifique o resultado da correspondência depois de uma atualização, especialmente quando **Atualização automática dos dados de PO** está ativada.
{% endhint %}

**Guias relacionados** · [Regras de Correspondência de Pedido de Compra](purchase-order-matching-rules.md) · [Definir a referência de tolerâncias e comparação PO](../../../../../workflow/workflow-learning-path/tolerances-and-po.md)
