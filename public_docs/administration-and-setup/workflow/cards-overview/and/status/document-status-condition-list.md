# Lista de condições de status do documento

<figure><img src="../../../../../.gitbook/assets/workflow_card_condition_doc_status_is_isnot_in_list_v2-pt-pt.png" alt="Lista de condições de status do documento, Versão 2" width="634"><figcaption><p>Versão 2</p></figcaption></figure>

**Propósito**

Este cartão foi concebido para controlar as ações do fluxo de trabalho com base no estado atual de um documento, utilizando lógica condicional para acionar ou restringir determinados processos. Assegura que os documentos só avançam pelos fluxos de trabalho quando cumprem critérios de estado predefinidos.

**Componentes do cartão**

1. **Operador**
   * **Descrição**: Determina como o estado do documento será avaliado face a uma condição especificada.
   * **Opções**:
     * **É**: Aciona as ações associadas se o estado atual do documento corresponder a um dos estados especificados.
     * **Não é**: Aciona as ações se o estado do documento não corresponder a nenhum dos estados especificados.
2. **Status (Lista)**
   * **Descrição**: Lista os estados específicos com os quais o estado atual do documento será comparado.
   * **Status que pode escolher**: Erro, Erro de exportação, Concluído, Rejeitado, Pronto para revisão, Pronto para validação, Aprovação pendente, Pendente segunda aprovação, Exportado e Imposto Vertex rejeitado. Pode selecionar vários.

**Funcionalidade**

* **Identificação do estado**: Identifica automaticamente o estado atual de um documento à medida que ele avança pelo fluxo de trabalho do sistema ERP.
* **Avaliação da condição**: Aplica o operador escolhido (**É** ou **Não é**) ao estado do documento em comparação com os estados listados:
  * Se for **É**, verifica se o estado do documento corresponde a algum estado da lista.
  * Se for **Não é**, verifica se o estado do documento não aparece na lista.
* **Execução da ação**: Consoante o resultado da avaliação da condição:
  * **True**: Executa ações ou fluxos de trabalho predefinidos se a condição for cumprida.
  * **False**: Ignora ou aciona fluxos de trabalho alternativos se a condição não for cumprida.
* **Integração com o fluxo de trabalho**: Integra-se de forma transparente com outros componentes do fluxo de trabalho, assegurando que o tratamento de documentos é coordenado em todo o sistema.

**Interações do utilizador**

* **Configuração**: Os utilizadores configuram o cartão selecionando o operador e especificando os estados relevantes. Esta configuração pode envolver simples menus pendentes ou caixas de verificação para selecionar estados e operadores.
* **Monitorização e gestão**: Os utilizadores podem acompanhar a atividade do cartão através de um painel, que fornece informações sobre as condições de estado monitorizadas e as ações tomadas com base nessas condições.
* **Tratamento de erros e alertas**: Suporta a configuração de alertas para falhas de processo ou divergências nos estados de documento esperados, permitindo respostas rápidas a problemas operacionais.

#### Conclusão

O cartão de fluxo de trabalho "Document Status Condition" é vital para garantir que os documentos são processados corretamente de acordo com o seu estado atual, reforçando o controlo e a eficiência dentro do sistema ERP. Documentar este cartão com clareza no manual do sistema ajudará os utilizadores a implementá-lo e geri-lo eficazmente, aproveitando a sua funcionalidade para manter fluxos de documentos fluidos e conformes. Este cartão é particularmente útil na gestão dos ciclos de vida dos documentos e em assegurar que apenas os documentos que cumprem critérios específicos avançam para as fases subsequentes dos processos de negócio.

<!-- workflow-card-complete-example-20261021 condition_doc_status_is_isnot_in_list -->

### Exemplo de lista de status

**Configuração:** Escolha o operador que requer que o status atual esteja dentro da lista. Selecione **Aprovação pendente** e **Pendente segunda aprovação** na lista de status.

**Resultado esperado e contra-exemplo:** A condição é verdadeira para um documento com qualquer um dos status selecionados. É falso para um documento com o status **Pronto para validação**. Com o operador que exige que o status esteja fora da lista, esses resultados de condição são invertidos. Inspecione a lista real em vez de comparar um valor de texto livre separado por vírgula.

Esta é uma configuração de teste ilustrativa e resultado esperado; não foi executado. Use dados e destinatários configurados na sua organização de teste.
{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/card-doc-status-list/v1/pt.mp4" %}

**Vídeo:** Cartão: Status do documento: um de uma lista · 0:32 · [Legendas (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/card-doc-status-list/v1/pt.vtt)

<details>

<summary>Transcrição</summary>

**Status do documento: um de uma lista** · [0:00](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/card-doc-status-list/v1/pt.mp4#t=0.25)

O cartão Status do documento em uma lista compara o status do documento com vários status de uma vez. Escolha É ou Não é e depois os status. É passa quando o documento tem um deles.

**Exemplo: dois status, um lembrete** · [0:17](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/card-doc-status-list/v1/pt.mp4#t=17.15)

Por exemplo, o lembrete sai enquanto uma fatura está em Pronto para validação ou Aprovação pendente: o cartão Quando para faturas, depois Status do documento nesta lista, depois o lembrete. Em qualquer outro status, o documento não chega ao lembrete.

</details>

**Guias relacionados** · [Alterar o status sem reiniciar o seu Workflow](../../../workflow-learning-path/status-and-reentry.md) · [Quando é executado o meu workflow?](../../../workflow-learning-path/workflow-execution-model.md)
