---
description: >-
  Veja por que motivo os documentos não foram exportados, resolva a causa uma só
  vez e envie-os novamente sem enviar nenhum duas vezes.
---

# Recuperar exportações falhadas

Quando um destino de exportação muda ou não está disponível, muitos documentos falham pelo mesmo motivo. O Assistente de Configurações agrupa-os por causa, para que a resolva uma só vez. Depois envia um documento como teste e só então os restantes.

## Antes de começar

* É administrador da sua organização.
* Pode procurar documentos no seu ERP. Em algumas causas, só o ERP sabe se um documento chegou.

## Abrir a recuperação de exportações

Abra o Assistente de Configurações e escreva `/export`, ou pergunte, por exemplo, "Por que falharam as minhas exportações esta noite?" e clique em **Recuperar exportações falhadas** por baixo da resposta.

## Exemplo: o endereço do destino está errado

Numa empresa de demonstração, 12 faturas não foram exportadas para o destino _ERP invoices_.

### 1. Ver as causas

O assistente mostra as exportações falhadas do período **Desde ontem à noite**. Pode mudar para as últimas 24 horas ou os últimos 7 dias. No exemplo, as 12 faturas têm uma única causa: **O destino não foi encontrado**. Por baixo aparece a mensagem do destino.

<figure><img src="../../../.gitbook/assets/flow-rescue-causes-20261224-pt.png" alt="Recuperação de exportações com 12 documentos não exportados e uma causa: O destino não foi encontrado"><figcaption><p>Doze documentos, uma causa.</p></figcaption></figure>

### 2. Resolver a causa

Clique em **Ver esta causa**. O assistente indica o que deve verificar. Aqui é o endereço do destino: clique em **Abrir as definições de exportação**, corrija o endereço e guarde.

<figure><img src="../../../.gitbook/assets/flow-rescue-cause-20261224-pt.png" alt="Detalhes da causa com o conselho de verificar o endereço, o botão Abrir as definições de exportação e a lista de documentos"><figcaption><p>O conselho depende da causa.</p></figcaption></figure>

### 3. Enviar um documento como teste

Clique em **Preparar a lista** e depois em **Enviar um documento como teste**. Os outros documentos aguardam. Se o documento de teste falhar, nada mais foi enviado.

<figure><img src="../../../.gitbook/assets/flow-rescue-test-20261224-pt.png" alt="Lista depois do teste: há documentos enviados e os outros aguardam"><figcaption><p>O teste foi enviado, os outros documentos aguardam.</p></figcaption></figure>

### 4. Enviar os restantes

Clique em **Enviar os … restantes**. Vê o resultado de cada documento e pode fazer uma pausa a qualquer momento. Após três falhas seguidas, o assistente para automaticamente. Quando todos os documentos tiverem sido enviados, lê **Concluído. Já não há nada em espera.**

## Por que alguns documentos têm de ser procurados no ERP

Se o destino recusou claramente um documento, nada chegou e o documento pode ser enviado novamente. Em todos os outros casos, uma parte ou todo o documento pode já estar no ERP. Um novo envio poderia lançá-lo duas vezes.

O assistente retém estes documentos. Procure cada um no ERP e assinale **… não está no ERP** apenas se faltar mesmo.

{% hint style="warning" %}
Nunca assinale um documento que não tenha procurado. O DocBits sabe o que enviou, mas não o que o ERP lançou.
{% endhint %}

## As causas

| Causa | O que fazer |
|---|---|
| **O destino rejeitou os dados** | Leia a mensagem e corrija o mapeamento ou o campo no documento. |
| **Falha no início de sessão no destino** | Renove as credenciais nas definições de exportação. |
| **O destino não foi encontrado** | Verifique o endereço ou a pasta nas definições de exportação. |
| **O documento pode já estar no ERP** | Procure-o no ERP. Se lá estiver, não o envie novamente. |
| **O destino não respondeu** | O documento pode ter chegado. Veja primeiro no ERP. |
| **O ERP comunicou um erro** | Uma parte pode ter sido lançada. Veja primeiro no ERP. |

## Bom saber

* Uma lista contém até 200 documentos. Depois, carregue novamente as causas para os restantes.
* Uma lista preparada é válida durante duas horas.
* Um documento entretanto exportado ou alterado é ignorado.

## Páginas relacionadas

* [Assistente de Configurações: o que o chat pode fazer](settings-assistant-chat.md)
* [Go-live passo a passo](go-live-step-by-step.md)
