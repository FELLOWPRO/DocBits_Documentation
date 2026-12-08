# Gravidade das regras

Cada regra de validação tem uma gravidade. Pode alterar a gravidade de cada regra para a sua organização, por exemplo para tolerar um problema menor de formatação de um bom fornecedor. Esta página faz parte de [Validação de faturas eletrónicas](./). Só os administradores da organização podem alterar as gravidades.

<figure><img src="../../../../../.gitbook/assets/einvoice-rule-table-pt.png" alt="A tabela completa de regras com a definição de gravidade por regra"><figcaption><p>A tabela completa de regras com a definição de gravidade por regra</p></figcaption></figure>

## A tabela de regras

A tabela de regras, no fim do separador **Regras e políticas**, lista todas as regras de validação (mais de 1600). Reduza a lista com os filtros:

| Filtro | Utilização |
| --- | --- |
| **Check level** | O grupo de verificações a que uma regra pertence, por exemplo _PDF format L0_. |
| **Profile** | O perfil de fatura eletrónica a que a regra se aplica. |
| **Version** | A versão da norma a que a regra se aplica. |
| **Search code or field** | Encontre uma regra pelo seu código ou pelo campo da fatura que verifica. |

Cada linha mostra **Check Level**, **Code**, **Profile**, **Version**, **Field** e a **Severity**. Abra a seta **Details** no início da linha para ler o que a regra verifica.

## Alterar uma gravidade

Selecione um novo valor no menu pendente **Severity** da regra. As opções são **Fatal error**, **Error**, **Warning** e **Information**. Por baixo do menu pendente, a tabela mostra a gravidade **Default** da regra, para que veja sempre a que valor regressaria.

* **Finalidade:** adaptar o rigor de regras individuais ao seu processo e aos seus fornecedores.
* **Efeito:** a alteração aplica-se apenas à sua organização e a novas verificações. Por exemplo, baixar uma regra de **Error** para **Warning** significa que um resultado desta regra deixa de parar o documento; apenas aparece no relatório de validação. Os relatórios já guardados não são alterados.
* **Nível mínimo:** algumas regras não podem descer abaixo de **Fatal error** ou **Error**. A tabela mostra então a indicação "Minimum level Fatal error/Error: a lower level would let an unchecked document count as valid." Estas regras interrompem a própria verificação, pelo que um nível mais baixo deixaria passar um documento que não foi verificado.
* **Predefinição:** as gravidades definidas pelas normas. Cada regra alterada fica registada no [registo de alterações](validation-change-log.md).

## Repor

A ligação vermelha **Reset all rule adjustments (n)**, acima da tabela, repõe todas as regras alteradas na sua predefinição. `n` é o número de regras que alterou. Use-a se as definições se tornarem confusas. Os ajustes removidos aparecem no [registo de alterações](validation-change-log.md) com a ação **Override removed**.

{% hint style="warning" %}
Baixe a gravidade de uma regra apenas se tiver a certeza de que o resultado é inofensivo para o seu processo. As regras provêm das normas oficiais. Se baixar a gravidade de uma regra, as faturas que infringem a norma são aceites, o que pode ser relevante se a fatura tiver de ser juridicamente válida, por exemplo para efeitos fiscais.
{% endhint %}

## Significado das gravidades

O significado de **Fatal error**, **Error**, **Warning** e **Information** está explicado em [Configuração da validação e versões aceites](validation-setup.md#gravidades) e no cartão **What do these severities mean?** da página. Uma gravidade alterada também aparece no [relatório de validação](validation-report.md), na coluna **Your organisation**.

Nota: voltar a executar o assistente de configuração [substitui todas as alterações manuais de gravidade](validation-setup.md#configuracao-da-validacao).
