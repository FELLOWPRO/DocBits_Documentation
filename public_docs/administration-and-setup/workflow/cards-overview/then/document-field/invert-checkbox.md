# Caixa de seleção Inverter

<figure><img src="../../../../../.gitbook/assets/workflow_card_action_invert_boolean_field_v2-pt-pt.png" alt="Caixa de seleção Inverter, Versão 2" width="634"><figcaption><p>Versão 2</p></figcaption></figure>

## **Propósito:**

Este cartão de fluxo de trabalho foi concebido para inverter o estado atual de um campo de caixa de verificação. Se a caixa de verificação estiver assinalada (true), passará a não assinalada (false), e vice-versa. A inversão ocorre com base nas condições definidas nas secções **"Quando"** e **"E seções."** Este cartão ajuda a automatizar fluxos de trabalho em que uma condição exige alternar uma caixa de verificação com base em critérios específicos.

## **Componentes do cartão:**

1. **Nome do campo**
   * **Descrição**: Especifica o campo de caixa de verificação a inverter.
   * **Detalhe**: O campo de caixa de verificação selecionado terá o seu estado alternado de true para false ou de false para true com base no seu estado atual.

## **Funcionalidade:**

* **Avaliação da condição**: O sistema avalia as condições definidas nas secções **"Quando"** e **"E Seções"**:
  * Se **ambas as condições forem verdadeiras**, a ação da **"Então Seção"** será executada, o que neste caso significa que o campo de caixa de verificação será alternado.
  * Se **alguma das condições for falsa**, o cartão não será executado e não será feita qualquer alteração ao campo de caixa de verificação.
* **Execução da ação**: Se as condições nas secções **"Quando"** e **"E Seções"** forem avaliadas como verdadeiras, o estado do campo de caixa de verificação será invertido:
  * Se a caixa de verificação estiver assinalada (true), passará a não assinalada (false).
  * Se a caixa de verificação estiver não assinalada (false), passará a assinalada (true).

## **Configuração:**

Para configurar este cartão, os utilizadores precisam de:

1. **Selecionar o campo de caixa de verificação** (Field Name) que será invertido. Os campos de caixa de verificação disponíveis no documento são listados para seleção.
2. O campo de caixa de verificação só será invertido se as condições nas secções **"Quando"** e **"E Seções"** forem verdadeiras.

## **Conclusão:**

O cartão de fluxo de trabalho **"Invert checkbox \[Field Name]"** oferece uma ferramenta de automação simples mas poderosa para alternar valores de caixas de verificação com base em condições específicas. Ao reduzir a necessidade de ajustes manuais das caixas de verificação, este cartão aumenta a eficiência no processamento de documentos e assegura consistência ao longo dos fluxos de trabalho.

<!-- workflow-card-practical-example-20261021 -->

## Exemplo prático

**Quando usar:** Alterna um valor booleano quando essa for a operação comercial pretendida.

**Configuração:** Selecione a caixa de seleção `demo_flag` com valor inicial `false`.

**Resultado esperado e contra-exemplo:** Uma execução torna `true`; uma segunda execução torna `false` novamente. Use a caixa de seleção Definir quando as novas tentativas sempre devem deixar o mesmo valor.

Esta é uma configuração ilustrativa e resultado esperado. Utilize campos, usuários e grupos configurados em sua organização de teste; não é uma afirmação de que este exemplo foi executado.

**Guias relacionados** · [Escolher Field is, Docfield is ou Compare two Fields](../../../workflow-learning-path/field-conditions.md) · [Compreender e configurar cartões de workflow](../../../workflow-learning-path/card-reference-standard.md)
