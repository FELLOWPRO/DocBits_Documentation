# Configurar as propriedades dos campos

Abra **Configurações → Processamento de documentos → Tipos de documentos** e selecione **Campos** no cartão do tipo de documento. As imagens mostram campos da Fatura; identificadores técnicos como `invoice_id` permanecem inalterados. Uma alteração vale apenas para este tipo de documento.

<figure><img src="../../../../../.gitbook/assets/fields-page-20261207-pt.png" alt="Configurações de campo do tipo de documento Fatura com as colunas Obrigatório, Somente leitura, Escondido, Forçar validação, Conta como correção, Usar IA, OCR e Pontuação"><figcaption><p>As configurações de campo: Obrigatório, Somente leitura, Escondido, Forçar validação e os demais controles são colunas da linha do campo.</p></figcaption></figure>

## Encontrar um campo e alterar as suas propriedades

1. Em **Pesquisar por nome**, digite o nome ou o rótulo do campo. Isso filtra a lista; não altera o campo.
2. Localize a linha do campo. Por exemplo, **Número da fatura** tem o nome técnico `invoice_id`.
3. Ajuste os controles dessa linha e selecione **Salvar configurações**. O mesmo botão de salvar está disponível acima e abaixo da tabela.

<figure><img src="../../../../../.gitbook/assets/fields-search-filtered-20261207-pt.png" alt="Configurações de campo filtradas por invoice_id: resta somente a linha Número da fatura, com Usar IA, OCR e Pontuação visíveis"><figcaption><p>Configurações de campo filtradas por invoice_id, com OCR e pontuação de correspondência visíveis.</p></figcaption></figure>

| Controle | Para que serve |
| --- | --- |
| **Obrigatório** | Marque as informações que devem estar presentes para a validação. Verifique o resultado da validação do documento depois de alterar esta configuração. |
| **Somente leitura** | Mostra um campo sem permitir que os usuários editem o seu valor. Não bloqueia as outras caixas de seleção da linha. |
| **Escondido** | Mantém o campo fora da visualização normal do documento. Ativá-lo também desativa **Obrigatório** e **Forçar validação** e bloqueia ambas as caixas de seleção. |
| **Forçar validação** | Exige uma verificação explícita do campo. Não cria uma regra de comparação nem uma expressão regular; configure as regras de validação personalizadas separadamente. |
| **Counts as correction** | Quando desativado, uma alteração do valor deste campo não é contada como correção manual na taxa de processamento sem toque (touchless). |
| **Usar IA** | **Padrão** mantém o comportamento integrado do campo, **Sim** solicita a extração por IA para este campo e **Não** a desativa, de modo que o campo não é preenchido pela IA. A linha mostra se a extração é solicitada. |
| **OCR** | Informe o limite de confiança de OCR do campo. É um número, não um interruptor de ativar/desativar nem uma configuração de idioma. Uma nova linha começa em 50. |
| **Pontuação de correspondência** | Informe o limite de correspondência do campo. É um número, não um interruptor de ativar/desativar. Uma nova linha começa em 50. |

Os controles deslizantes **OCR** e **PONTUAÇÃO DE CORRESPONDÊNCIA** em **Configurações de reconhecimento** gravam o seu valor em todas as linhas da lista de campos, substituindo qualquer valor por campo. As caixas de seleção logo abaixo dos títulos das colunas aplicam **Obrigatório**, **Somente leitura**, **Escondido** ou **Forçar validação** a toda a lista. Revise as linhas afetadas antes de selecionar **Salvar configurações**.

{% hint style="warning" %}
**Restaurar padrões** redefine todas as configurações de campos do tipo de documento (Obrigatório, Somente leitura, Escondido, Forçar validação, limites, nomes de exibição, Usar IA e Counts as correction) imediatamente, sem confirmação e sem **Salvar configurações**. Os campos e grupos que você criou são mantidos. Use-o somente quando pretender substituir todas as suas alterações.
{% endhint %}

## Combinar propriedades

**Escondido** e **Obrigatório** se excluem: ativar **Escondido** desativa **Obrigatório** e **Forçar validação** na linha. **Somente leitura** pode ser combinado com **Obrigatório**; certifique-se de que esse campo seja preenchido pela extração ou por um script; caso contrário, os usuários não conseguem concluir o documento.

## Outros controles nesta visualização

- **Criar novo grupo** e **Criar campo** adicionam um grupo ou um campo. Veja [Adicionar e editar campos](adding-and-editing-fields.md).
- **Configurações de dados mestre** abre a [configuração de dados mestre](master-data-settings.md).
- As caixas de seleção mais à esquerda selecionam campos. O menu adjacente oferece **Reatribuir Grupo de Campo** para os campos selecionados.
- O ícone de **informação** mostra informações do campo. O ícone de lixeira exclui um campo criado por você após uma confirmação e é bloqueado para os campos padrão. O ícone de tradução abre **Atualizar chave de tradução** para o rótulo do campo.
- Para um subtipo, a página tem uma segunda aba com o nome do tipo de documento pai e terminada em **Fields (ReadOnly)**, que mostra os campos do tipo de documento pai.

Para saber mais sobre validação e correspondência, veja [Definir validação e pontuação de correspondência](setting-validation-and-match-score.md).
