# Gravidade das regras

Cada regra de validação tem uma gravidade. Pode alterar a gravidade de cada regra para a sua organização, por exemplo para tolerar um problema menor de formatação de um bom fornecedor. Esta página faz parte de [Validação de faturas eletrónicas](./). Só os administradores da organização podem alterar as gravidades.

<figure><img src="../../../../../.gitbook/assets/einvoice-severity-legend-20261207-pt.png" alt="O cartão O que significam esses níveis de gravidade seguido da tabela de regras com filtros, a ligação de reposição e o menu Gravidade de cada regra"><figcaption><p>A explicação das gravidades e a tabela de regras com um menu Gravidade por regra.</p></figcaption></figure>

## A tabela de regras

A tabela de regras, no fim do separador **Regras e políticas**, lista todas as regras de validação (mais de 1600). Reduza a lista com os filtros:

| Filtro | Utilização |
| --- | --- |
| **Camada** | O grupo de verificações a que uma regra pertence, por exemplo _PDF format L0_. |
| **Perfil** | O perfil de fatura eletrónica a que a regra se aplica. |
| **Versão** | A versão da norma a que a regra se aplica. |
| **Código ou campo de pesquisa** | Encontre uma regra pelo seu código ou pelo campo da fatura que verifica. |

Cada linha mostra **Camada**, **Código**, **Perfil**, **Versão**, **Campo** e a **Gravidade**. Abra a seta **Detalhes** no início da linha para ler o que a regra verifica.

## Alterar uma gravidade

Selecione um novo valor no menu pendente **Gravidade** da regra. As opções são **Erro fatal**, **Erro**, **Aviso** e **Informações**. Por baixo do menu pendente, a tabela mostra a gravidade **Default** da regra, para que veja sempre a que valor regressaria.

* **Finalidade:** adaptar o rigor de regras individuais ao seu processo e aos seus fornecedores.
* **Efeito:** a alteração aplica-se apenas à sua organização e a novas verificações. Por exemplo, baixar uma regra de **Erro** para **Aviso** significa que um resultado desta regra deixa de parar o documento; apenas aparece no relatório de validação. Os relatórios já guardados não são alterados.
* **Nível mínimo:** algumas regras não podem descer abaixo de **Erro fatal** ou **Erro**. A tabela mostra então a indicação "Minimum level Fatal error/Error: a lower level would let an unchecked document count as valid." Estas regras interrompem a própria verificação, pelo que um nível mais baixo deixaria passar um documento que não foi verificado.
* **Predefinição:** as gravidades definidas pelas normas. Cada regra alterada fica registada no [registo de alterações](validation-change-log.md).

## Repor

A ligação vermelha **Redefinir todos os ajustes de regras (n)**, acima da tabela, repõe todas as regras alteradas na sua predefinição. `n` é o número de regras que alterou. Use-a se as definições se tornarem confusas. Os ajustes removidos aparecem no [registo de alterações](validation-change-log.md) com a ação **Substituição removida**.

{% hint style="warning" %}
Baixe a gravidade de uma regra apenas se tiver a certeza de que o resultado é inofensivo para o seu processo. As regras provêm das normas oficiais. Se baixar a gravidade de uma regra, as faturas que infringem a norma são aceites, o que pode ser relevante se a fatura tiver de ser juridicamente válida, por exemplo para efeitos fiscais.
{% endhint %}

## Significado das gravidades

O significado de **Erro fatal**, **Erro**, **Aviso** e **Informações** está explicado em [Configuração da validação e versões aceites](validation-setup.md#gravidades) e no cartão **O que significam esses níveis de gravidade?** da página. Uma gravidade alterada também aparece no [relatório de validação](validation-report.md), na coluna **Your organisation**.

O assistente mantém os níveis de gravidade ajustados manualmente. Antes de guardar, confirme as versões, os perfis, o bloqueio e as notificações. Os relatórios anteriores permanecem inalterados. [Configuração da validação e versões aceites](validation-setup.md)
