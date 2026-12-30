---
description: >-
  Transfira tipos de documento, definições de campos e regras de uma organização
  de teste para outra, com comparação, simulação e relatório.
---

# Transferir as definições para outra organização

Configurou e testou tudo numa organização de teste. O Assistente de Configurações leva estas definições num ficheiro, compara-as com a organização de destino e transfere apenas o que selecionar.

## Antes de começar

* É administrador em ambas as organizações.

## O que é transferido

| Transferido | Não transferido |
|---|---|
| Tipos de documento | Credenciais e destinos de exportação |
| Definições de campos e colunas de tabela existentes | Novos campos e novas colunas de tabela |
| Regras, e se as regras estão ativadas ou desativadas | Utilizadores, grupos e início de sessão único |
| | Documentos e modelos de layout |
| | Definições de pesquisa (lookup) e definições para fornecedores específicos |
| | Eliminações: o que falta na origem mantém-se no destino |

## Exemplo: da organização de teste para a organização produtiva

### 1. Descarregar o ficheiro

Na organização de teste, abra o Assistente de Configurações, escreva `/transport` e clique em **Transferir ficheiro**. A primeira linha mostra onde está.

<figure><img src="../../../.gitbook/assets/flow-transport-source-20261224-pt.png" alt="Transporte em Muster GmbH Test com o botão Transferir ficheiro"><figcaption><p>A organização de origem.</p></figcaption></figure>

### 2. Verificar a direção

Mude para a organização de destino, abra a mesma página e clique em **Escolher ficheiro de transporte**. O assistente mostra a origem e o destino. Clique em **Sim, comparar** se a direção estiver correta.

<figure><img src="../../../.gitbook/assets/flow-transport-direction-20261224-pt.png" alt="Pergunta se a direção está correta, de Muster GmbH Test para Muster GmbH Live"><figcaption><p>Nada muda antes de confirmar.</p></figcaption></figure>

### 3. Selecionar as diferenças

A lista mostra apenas o que é diferente. **Novo** ainda não existe no destino, **Alterado** tem outros valores e **Mais recente aqui** foi alterado no destino mais tarde do que na origem. **Mais recente aqui** não está assinalado, para que nada mais recente seja substituído por engano. Abra uma entrada para comparar os valores.

Assinale o que pretende transferir, até 200 entradas de cada vez. Se uma entrada for apenas para testes, escolha **Apenas dados de teste** e será deixada de fora. Uma entrada que não possa ser transferida mostra o motivo, por exemplo que um campo não existe no destino.

<figure><img src="../../../.gitbook/assets/flow-transport-differences-20261224-pt.png" alt="Diferenças entre as duas organizações com o estado de cada definição"><figcaption><p>As diferenças entre as duas organizações.</p></figcaption></figure>

### 4. Iniciar a simulação

Clique em **Iniciar simulação**. O assistente lista o que será criado e alterado. Avisa se algo mais recente for substituído, se começarem a funcionar regras que já existem no destino ou se uma regra transferida não tiver efeito porque as regras estão desativadas aí.

<figure><img src="../../../.gitbook/assets/flow-transport-dry-run-20261224-pt.png" alt="Resultado da simulação com as definições que serão criadas e alteradas"><figcaption><p>A simulação não altera nada.</p></figcaption></figure>

### 5. Transferir

Clique em **Transferir agora**. Em produção, confirma primeiro a organização de destino. O assistente volta a ler cada definição e mostra quantas estão corretas.

<figure><img src="../../../.gitbook/assets/flow-transport-result-20261224-pt.png" alt="Transferência concluída com o número de definições verificadas e os botões Anular transferência e Relatório (PDF)"><figcaption><p>A transferência com o respetivo relatório.</p></figcaption></figure>

**Relatório (PDF)** contém origem, destino, data, decisões e resultados, por exemplo para a sua documentação de alterações.

## Anular uma transferência

Clique em **Anular transferência**. Uma definição que alguém tenha alterado entretanto é mantida, e o assistente indica-a.

## Páginas relacionadas

* [Assistente de Configurações: o que o chat pode fazer](settings-assistant-chat.md)
