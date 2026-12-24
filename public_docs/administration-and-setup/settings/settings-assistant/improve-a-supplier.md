---
description: >-
  Encontre o fornecedor cujos documentos são corrigidos com mais frequência e
  transforme uma correção repetida numa regra testada.
---

# Melhorar um fornecedor

Se o mesmo campo é corrigido repetidamente no mesmo fornecedor, uma regra pode fazê-lo. O Assistente de Configurações encontra estas correções, sugere uma regra e testa-a em documentos anteriores antes de a ativar.

## Antes de começar

* É administrador da sua organização.
* Há pelo menos 10 documentos concluídos do fornecedor nos últimos 60 dias, e pelo menos 5 deles foram corrigidos.

## Abrir a otimização de fornecedores

Abra o Assistente de Configurações e escreva `/suppliers`, ou pergunte, por exemplo, "Que fornecedor causa mais correções?" e clique em **Encontrar o fornecedor com mais correções**.

## Exemplo: falta sempre a condição de pagamento

### 1. Escolher o fornecedor

A lista mostra os fornecedores com mais correções dos últimos 60 dias. No exemplo, as 12 correções pertencem a _Musterlieferant GmbH_. Clique em **Mostrar causas**.

<figure><img src="../../../.gitbook/assets/flow-supplier-list-20261224-pt.png" alt="Correções por fornecedor com Musterlieferant GmbH, 12 correções em 12 documentos"><figcaption><p>O fornecedor com mais correções está em cima.</p></figcaption></figure>

### 2. Ler a regra sugerida

O assistente mostra os campos corrigidos com mais frequência. Aqui, alguém introduziu _30 days net_ como **Payment Terms** em cada fatura. As correções seguem um padrão fixo, por isso o assistente sugere uma regra. Aplica-se apenas a este fornecedor.

<figure><img src="../../../.gitbook/assets/flow-supplier-rule-20261224-pt.png" alt="Regra sugerida: definir Payment Terms como 30 days net, apenas para este fornecedor, com o teste em documentos anteriores"><figcaption><p>A regra sugerida e o respetivo teste.</p></figcaption></figure>

Se não houver um padrão fixo, o assistente indica-o e não sugere nada.

### 3. Verificar o teste

O assistente aplica a regra a documentos anteriores sem os alterar e conta quantos ficariam melhor, sem alteração ou pior.

**Pior** significa que a regra substituiria um valor correto. Veja cada um destes documentos e assinale **Vi este documento**. Só então pode ativar a regra.

### 4. Ativar a regra

Clique em **Criar regra e ativá-la**. Se as regras estavam desativadas para este tipo de documento, também são ativadas. O assistente indica que outras regras começam a funcionar por esse motivo.

<figure><img src="../../../.gitbook/assets/flow-supplier-active-20261224-pt.png" alt="Regras criadas aqui, com a nova regra e o botão Anular"><figcaption><p>A regra está ativa.</p></figcaption></figure>

Em **Regras criadas aqui** vê mais tarde quantas vezes o campo foi corrigido antes e desde então. Para isso são necessários pelo menos 10 documentos concluídos após o início.

## Retirar a regra

Clique em **Anular** junto à regra. A regra é desativada. Os documentos já processados ficam como estão.

## Se não houver sugestão

| Mensagem | O que significa |
|---|---|
| Documentos concluídos: … | Uma regra precisa de pelo menos 10 documentos concluídos do fornecedor. Os documentos concluídos há pouco tempo são contados um pouco mais tarde. |
| O DocBits não lê este fornecedor de forma fiável | Uma regra não poderia ser limitada a este fornecedor. Verifique primeiro o número e o nome do fornecedor. |
| As correções não seguem um padrão fixo | Mesmo assim, pode criar uma regra com **Abrir regras**. |

## Páginas relacionadas

* [Assistente de Configurações: o que o chat pode fazer](settings-assistant-chat.md)
