# Condição de status de documento único

<figure><img src="../../../../../.gitbook/assets/workflow_card_condition_doc_status_is_isnot_v2-pt-pt.png" alt="Condição de status de documento único, Versão 2" width="634"><figcaption><p>Versão 2</p></figcaption></figure>

**Propósito**

Este cartão de fluxo de trabalho foi adaptado para gerir operações sobre documentos com base num único estado de documento especificado. Ao simplificar a condição a um estado, o cartão foca-se em gatilhos de fluxo de trabalho muito específicos, sendo ideal para atividades de processamento de documentos direcionadas dentro de um sistema ERP.

**Componentes do cartão**

1. **Operador**
   * **Descrição**: Especifica o método para avaliar o estado do documento face à condição selecionada.
   * **Opções**:
     * **É**: Aciona a operação se o estado atual do documento corresponder ao estado selecionado.
     * **Não é**: Aciona a operação se o estado atual do documento não corresponder ao estado selecionado.
2. **Estado**
   * **Descrição**: Permite a seleção de um único estado de documento para definir a condição.
   * **Status que pode escolher**: Erro, Erro de exportação, Concluído, Rejeitado, Pronto para revisão, Pronto para validação, Aprovação pendente, Pendente segunda aprovação, Exportado e Imposto Vertex rejeitado.
   * **Detalhe**: Os utilizadores escolhem um estado a partir de uma lista pendente ou de um conjunto de botões de opção. Esse estado serve então como critério para a operação do cartão.

**Funcionalidade**

* **Identificação do estado do documento**: Identifica o estado atual de um documento à medida que é processado pelo sistema ERP.
* **Avaliação da condição**:
  * Com base no operador selecionado (**É** ou **Não é**), o cartão verifica se o estado atual do documento está alinhado com o critério de estado escolhido.
* **Execução da ação**:
  * **Condição Verdadeira**: Se o estado corresponder (ou não corresponder, consoante o operador), a ação correspondente é iniciada. Pode tratar-se de encaminhamento para processamento adicional, geração de notificações ou outros fluxos de trabalho predefinidos.
  * **Condição Falsa**: Se a condição não for cumprida, não é tomada qualquer ação, ou é acionado um caminho alternativo.
* **Integração com outros fluxos de trabalho**: Apesar de ser concebido para a avaliação de um único estado, este cartão pode ser integrado eficazmente em sequências de fluxo de trabalho mais amplas para assegurar um tratamento preciso dos documentos.

**Interações do utilizador**

* **Configuração**: Os utilizadores configuram o cartão selecionando um operador e escolhendo depois um estado de entre as opções disponíveis. Este processo de seleção é direto e concebido para evitar confusões.
* **Monitorização e relatórios**: Permite a monitorização através de relatórios ou painéis gerados pelo sistema que acompanham o processamento dos documentos com base no seu estado, ajudando a supervisionar a eficácia dos fluxos de trabalho implementados.
* **Tratamento de erros e notificações**: Configurável para alertar os utilizadores sobre quaisquer anomalias de processamento ou para assinalar documentos que não cumprem as condições definidas, assegurando atenção e resolução rápidas.

#### Conclusão

O cartão de fluxo de trabalho "Single Document Status Condition" simplifica a gestão de documentos ao focar-se em condições de estado individuais. Esta especificação é útil em casos em que é necessário um controlo preciso sobre os fluxos de documentos, especialmente em ambientes com critérios de processamento rigorosos. Documentar esta versão do cartão com clareza assegurará que os utilizadores compreendem plenamente a sua aplicação e a conseguem integrar eficazmente nas suas operações diárias, reforçando tanto a conformidade como a eficiência no processamento de documentos.

<!-- workflow-card-complete-example-20261021 condition_doc_status_is_isnot -->

### Exemplo de status único

**Configuração:** Escolha o operador **É** e o status **Aprovação pendente**. Adicione uma ação de revisão a seguir apropriada para esse status.

**Resultado esperado e contra-exemplo:** A condição é verdadeira para um documento atualmente em **Aprovação pendente**; é falso para um documento com o status **Pronto para validação**. Use o status real selecionado em sua versão. A alteração de um status não exporta o documento por si só.

Esta é uma configuração de teste ilustrativa e resultado esperado; não foi executado. Use dados e destinatários configurados na sua organização de teste.
{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/card-doc-status/v1/pt.mp4" %}

**Vídeo:** Cartão: Status do documento é / não é · 0:33 · [Legendas (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/card-doc-status/v1/pt.vtt)

<details>

<summary>Transcrição</summary>

**Status do documento é / não é** · [0:00](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/card-doc-status/v1/pt.mp4#t=0.25)

O cartão Status do documento verifica o status do documento no momento em que o Workflow é executado. Escolha É ou Não é e depois um status, por exemplo Pronto para validação. Não é corresponde a qualquer outro status.

**Exemplo: atribuir só quando pronto para validação** · [0:17](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/card-doc-status/v1/pt.mp4#t=17.083)

Por exemplo, as faturas só são atribuídas enquanto estão prontas para validação: o cartão Quando para faturas, depois Status do documento é Pronto para validação, depois o cartão de atribuição. Em qualquer outro status, o documento não chega à atribuição.

</details>

**Guias relacionados** · [Alterar o status sem reiniciar o seu Workflow](../../../workflow-learning-path/status-and-reentry.md) · [Quando é executado o meu workflow?](../../../workflow-learning-path/workflow-execution-model.md)
