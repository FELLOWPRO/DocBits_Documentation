# Importar elementos de custo do M3 para a extração de tabelas

Se o DocBits indicar **“Costing elements are not properly configured”** ao abrir um documento, peça a um administrador que verifique os dados de elementos de custo importados e a definição de extração de tabelas. Este guia mostra onde preparar os dados e onde verificá-los no DocBits.

## 1. Preparar a exportação do M3

1. No seu ambiente M3, abra **PPS280** e selecione as linhas de elementos de custo de que a sua organização necessita. Os menus e as linhas disponíveis dependem do seu tenant M3 e das suas permissões.
2. Se o seu ecrã M3 oferecer **Tools → Export to Excel**, exporte as linhas selecionadas ou todas as linhas necessárias. Verifique o âmbito antes de exportar: a caixa de diálogo histórica apresentada abaixo tem um número máximo de linhas.
3. Guarde a exportação original. Trabalhe numa cópia para poder verificar cada coluna mapeada em relação à sua origem no M3.

<figure><img src="../../../.gitbook/assets/image (431).png" alt="Exemplo histórico do M3 PPS280 com o menu Tools aberto para uma exportação para Excel"><figcaption><p>Exemplo histórico do M3: localize a ação de exportação no seu próprio tenant.</p></figcaption></figure>

<figure><img src="../../../.gitbook/assets/image (432).png" alt="Caixa de diálogo histórica do M3 Export to Excel com linhas selecionadas, todas as linhas e opções de formato de dados"><figcaption><p>Exemplo histórico do M3: escolha deliberadamente as linhas e o formato.</p></figcaption></figure>

## 2. Preparar um CSV para o DocBits

Mapeie a exportação para estes nomes de coluna antes de a guardar como CSV. Confirme com o administrador do M3 o significado de cada coluna de origem; as posições das letras numa exportação para Excel não são uma interface estável.

| Coluna do DocBits | Valor a verificar na exportação do M3 |
| --- | --- |
| `costing_element` | Código do elemento de custo |
| `description` | Nome legível do elemento |
| `charge_operator` | Operador do encargo |
| `charge_type` | Tipo de encargo |
| `distribution_method` | Método de distribuição |
| `distribution_type` | Tipo de distribuição |
| `charge_sequence_number` | Número de sequência, se fornecido pela sua configuração |

Remova do CSV copiado as colunas que não sejam relevantes. Reveja algumas linhas, incluindo caracteres especiais e valores vazios, antes de importar. A captura de ecrã abaixo é um **exemplo antigo de folha de cálculo do M3**, não um modelo de importação do DocBits.

<figure><img src="../../../.gitbook/assets/image (106).png" alt="Folha de cálculo histórica do M3 com códigos de elementos de custo, nomes e colunas de origem adicionais antes do mapeamento"><figcaption><p>Utilize a folha de cálculo apenas para identificar os dados de origem; mapeie as colunas pelo seu significado.</p></figcaption></figure>

## 3. Importar no DocBits

1. Abra **Settings → Document Processing → Lookup Master Data**.
2. Em **Imported**, selecione o botão **plus**. Abre-se **Upload CSV**.
3. Introduza `costing_element` em **Data Type** e selecione o seu CSV em **File**.
4. Defina **Delimiter** para o separador utilizado pelo seu ficheiro. A caixa de diálogo atual pode mostrar inicialmente `;`; não assuma que o ficheiro utiliza vírgula.
5. Reveja **On Conflict**, **Replace All** e **Auto Generate Id** com o seu administrador antes de carregar. Estas opções podem alterar dados importados já existentes. **Cancel** fecha a caixa de diálogo sem importar; **Upload** inicia a importação depois de o CSV e as opções terem sido verificados.
6. Após a importação, abra a nova entrada em **Imported** e confirme que os códigos e as descrições esperados dos elementos de custo estão visíveis.

<figure><img src="../../../.gitbook/assets/dbdc160-lookup-master-data-en.png" alt="Ecrã atual do DocBits Lookup Master Data (em inglês) com o grupo Imported e o respetivo botão plus"><figcaption><p><em>Imagem · inglês</em> — O botão plus junto a Imported abre a caixa de diálogo de carregamento de CSV.</p></figcaption></figure>

<figure><img src="../../../.gitbook/assets/dbdc160-upload-csv-en.png" alt="Caixa de diálogo atual Upload CSV (em inglês) com Data Type, File, Delimiter, On Conflict, Replace All e Auto Generate Id"><figcaption><p><em>Imagem · inglês</em> — Faça corresponder o delimitador ao seu ficheiro e reveja as opções de substituição antes de carregar.</p></figcaption></figure>

## 4. Verificar a definição de extração

Abra **Settings → Document Processing → Classification and Extraction → Extraction** e localize **Table extraction for costing element**. Verifique se a definição está configurada para o tipo de documento que está a testar. Em seguida, volte a abrir um documento adequado e confirme que o erro de configuração original desapareceu. Se persistir, indique ao seu administrador o tipo de documento, o código do elemento de custo e o texto exato do erro.

<figure><img src="../../../.gitbook/assets/table-extraction-costing-element-20261207.png" alt="Ecrã atual do DocBits Classification and Extraction, secção Extraction, com a definição Table extraction for costing element"><figcaption><p>A definição encontra-se na secção Extraction de Classification and Extraction.</p></figcaption></figure>

As capturas de ecrã do Sandbox das caixas de diálogo Lookup Master Data e Upload CSV mostram os controlos atuais na organização sintética **DocBits Documentation Test A**. Durante a preparação deste guia não foi carregada nenhuma exportação do M3 nem nenhum CSV, pelo que o resultado da importação tem de ser verificado no seu próprio ambiente.

**Guias relacionados** · [M3](README.md) · [Mapeamentos de campos](../field-mappings.md)
