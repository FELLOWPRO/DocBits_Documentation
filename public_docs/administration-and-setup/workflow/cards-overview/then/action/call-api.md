# Chamar API

<figure><img src="../../../../../.gitbook/assets/workflow_card_call_api_v1-pt-pt.png" alt="Chamar API, Versão 1" width="634"><figcaption><p>Versão 1</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/workflow_card_call_api_v2-pt-pt.png" alt="Chamar API, Versão 2" width="634"><figcaption><p>Versão 2</p></figcaption></figure>

<!-- workflow-card-call-api-contract-20261022 -->

## Objetivo

Utilize `call_api` para chamar um endpoint da API DocBits configurada. O caminho relativo é acrescentado ao endereço base. Um URL externo arbitrário não configura uma integração com outra API.

## Configuração

Introduza o caminho, o método HTTP, os parâmetros de consulta e os dados aceites pelo endpoint. O pedido utiliza o contexto do utilizador DocBits atual. Os valores em falta de `org_id` e `triggered_by_docflow` são acrescentados automaticamente. Os objetos de parâmetros e de dados, ou a respetiva representação textual suportada, devem respeitar o formato desta versão. Não existe um mapeamento geral dos campos de uma resposta JSON.

## Resultado e limites

O texto da resposta é convertido num booleano: apenas `true`, `1`, `yes` ou `on` produz verdadeiro; uma resposta não reconhecida, incluindo um objeto JSON arbitrário, produz falso por predefinição. O estado HTTP, por si só, não determina este booleano. Um tempo limite excedido ou um erro do pedido produz falso. O teste do cartão simula a chamada e devolve verdadeiro sem enviar o pedido; não comprova autenticação, acessibilidade nem comportamento do endpoint.

<!-- workflow-card-practical-example-20261021 -->

## Exemplo prático

Utilize este cartão após as condições necessárias quando precisar de um booleano de um endpoint configurado da API DocBits. Num teste isolado, escolha um endpoint existente, documentado e apenas de leitura, com o contrato de resposta booleano pretendido e o método adequado, por exemplo `GET`. Utilize apenas os parâmetros de demonstração suportados.

Resultado esperado e contraexemplo: uma resposta HTTP `200` hipotética cujo texto completo seja `true` produz verdadeiro; `false` produz falso. Um objeto como `{"approved": true}` não é automaticamente convertido em verdadeiro. Verifique separadamente a resposta real e os registos. Exemplo verificado no código de execução; não foi executado qualquer pedido ou fluxo.

**Guias relacionados** · [Compreender e configurar cartões de workflow](../../../workflow-learning-path/card-reference-standard.md) · [Registos do Fluxo de Trabalho](../../../workflow-logs.md)
