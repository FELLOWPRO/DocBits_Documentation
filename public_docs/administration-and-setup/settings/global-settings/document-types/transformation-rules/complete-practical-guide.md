# Regras de transformação: exemplos práticos

Esta página complementa [Regras de transformação](README.md). A visão geral explica o que são as regras, como criá-las e quando são executadas. Aqui encontra, passo a passo, o que cada transformação faz a um valor concreto, que contraexemplos testar e onde um resultado pode surpreender. Nove vídeos curtos percorrem os mesmos temas no editor.

**Uma pré-visualização é apenas uma primeira verificação.** Não prova que um documento foi gravado corretamente, que uma ordem de compra foi correspondida nem que um ERP recebeu uma exportação. Teste sempre também o resultado gravado, com um valor correspondente, um valor não correspondente, um valor vazio e um valor já processado.

## Testar uma regra com segurança

1. Defina o resultado de que precisa, o campo de destino e o formato que o seu sistema de destino espera.
2. Construa a regra na pré-visualização em tempo real e verifique cada valor intermédio.
3. Grave a regra, volte a abri-la e verifique origem, destino, condições e passos.
4. Teste numa cópia de um documento ou num tipo de documento que não seja usado em produção. Grave o documento, volte a carregá-lo e compare o valor armazenado com o valor apresentado. Nas tabelas, verifique também o número de linhas e as colunas.
5. Grave novamente. Os valores não devem continuar a mudar e as linhas não devem multiplicar-se.
6. Se o processo depender disso, verifique em separado a correspondência de PO e a receção no ERP. Um registo de transformação não prova nenhuma das duas.

**Run only once per document** conta uma regra como aplicada apenas depois de ela realmente ser executada; uma passagem em que a condição não corresponde não a consome. Teste tanto a origem como a pipeline, porque a execução única não protege contra uma origem errada ou um passo errado.

<figure><img src="../../../../../.gitbook/assets/transformation-document-persisted-pt-20261028.png" alt="Um documento após gravar: o valor original é mantido no campo de origem e o valor transformado INV-4711 é armazenado no campo de saída"><figcaption><p>Após gravar e voltar a carregar, o campo de origem mantém o valor original e o campo de saída contém o valor transformado.</p></figcaption></figure>

## Exemplos e contraexemplos por passo

As entradas e os resultados abaixo foram verificados com o teste do lado do servidor do editor de regras. Esse teste não altera documentos gravados.

### Change case, Trim e Sanitise

| Passo | Entrada | Resultado | Atenção |
| --- | --- | --- | --- |
| Change case: UPPERCASE | `inv-4711` | `INV-4711` | Uma entrada que já está em maiúsculas permanece inalterada. |
| Change case: lowercase | `INFO@BEISPIEL.DE` | `info@beispiel.de` | |
| Change case: Title Case | `acme gmbh` | `Acme Gmbh` | Siglas e nomes próprios mudam mais do que o esperado. |
| Change case: Capitalise first | `aCME GMBH` | `Acme gmbh` | As restantes letras passam a minúsculas. |
| Trim, ambos os lados | `··4711··` | `4711` | Os espaços dentro de um valor permanecem: `47 11` continua `47 11`. |
| Trim, left, caráter `0` | `004711` | `4711` | Os carateres formam um conjunto, não um prefixo: `000` fica vazio. |
| Sanitise: keep letters and digits | `DE 123.456.789` | `DE123456789` | A pontuação pode ter significado; remova-a apenas se o sistema de destino o esperar. |
| Sanitise: keep letters | `DE-123` | `DE` | |
| Sanitise: keep digits | `DE-123` | `123` | |
| Sanitise: keep letters, digits and spaces | `ACME GmbH!` | `ACME GmbH` | |
| Sanitise: strip given characters | `ab-12/3.` | `ab123` | A entrada é uma classe de carateres; ponha o hífen no fim da classe para que permaneça literal, por exemplo `.-`. |

`·` marca um espaço. Introduza espaços reais no DocBits.

Vídeo: Limpar texto

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/transformation-rules-02-text-cleaning-preview-admin/v1/pt.mp4" %}
Case, Trim e Sanitise com exemplos e contraexemplos.
{% endembed %}

### Pad, Truncate, Prefix e Suffix

| Passo | Entrada | Resultado | Atenção |
| --- | --- | --- | --- |
| Pad: length 10, `0`, left | `4711` | `0000004711` | |
| Pad: length 10, `0`, left | `12345678901` | `12345678901` | O preenchimento nunca encurta um valor. |
| Pad: length 6, `_`, right | `ABC` | `ABC___` | |
| Truncate: 10 | `ABCDEFGHIJKL` | `ABCDEFGHIJ` | A parte removida perde-se; referências diferentes podem tornar-se idênticas. |
| Affix: add prefix `INV-` | `4711` | `INV-4711` | |
| Affix: add prefix `INV-` | `INV-4711` | `INV-4711` | Um prefixo exato que já existe não é adicionado duas vezes. |
| Affix: add suffix `-DE` | `4711` | `4711-DE` | |
| Affix: strip prefix `Art.-Nr. ` | `Art.-Nr. 4711` | `4711` | A comparação distingue maiúsculas de minúsculas: `ART.-NR. 4711` permanece inalterado. |
| Affix: strip prefix `Art.-Nr. ` | `Art.-Nr. Art.-Nr. 4711` | `Art.-Nr. 4711` | Uma ocorrência é removida por execução, pelo que gravações repetidas podem continuar a encurtar o valor. Teste uma segunda execução. |
| Affix: strip suffix ` EUR` | `123 EUR` | `123` | Só atua na extremidade correspondente: `123 EUR netto` permanece inalterado. |

Vídeo: Pad, Truncate, Prefix e Suffix

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/transformation-rules-03-numbers-and-affixes-preview-admin/v1/pt.mp4" %}
Pad, Truncate, Prefix e Suffix com exemplos e contraexemplos.
{% endembed %}

### Take a slice, Extract e Find & replace

Estes três passos têm de ler de **outro campo** que não o campo em que escrevem. O editor exige uma origem separada, e **Run only once per document** não levanta esta exigência.

| Passo | Entrada | Resultado | Atenção |
| --- | --- | --- | --- |
| Take a slice: start 0, length 4 | `2026-10-28` | `2026` | A contagem começa em 0; um valor mais curto do que a fatia permanece como está. |
| Take a slice: start 3, end 7 | `DE-4711-X` | `4711` | A posição final é excluída. |
| Take a slice: start -4 | `INV-4711` | `4711` | As posições negativas contam a partir do fim. |
| Extract: pattern `PO[- ]?(\d+)`, group 1 | `Order PO-45001234` | `45001234` | O grupo 0 devolve a correspondência completa. |
| Extract: mesmo padrão | `Invoice 4711` | vazio | Sem correspondência o valor fica vazio; só a primeira correspondência é usada. |
| Find & replace: `\s+` com um espaço | `ACME····GmbH` | `ACME·GmbH` | Sem correspondência a entrada permanece inalterada. |
| Find & replace: `-` com `/`, count 1 | `AB-CD-EF` | `AB/CD-EF` | Count 0 substitui todas as correspondências. |

Vídeo: Subcadeias e padrões

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/transformation-rules-04-substrings-and-patterns-preview-admin/v1/pt.mp4" %}
Cortar, extrair e substituir com exemplos e contraexemplos.
{% endembed %}

### Map values (por linha de tabela)

| Caso | Entrada | Resultado | Atenção |
| --- | --- | --- | --- |
| `STK → PCE`, ignore case | `stk` | `PCE` | |
| `STK → PCE` | `PCE` | `PCE` | Um valor que já está normalizado permanece inalterado. |
| `STK → PCE`, sem valor alternativo | `BOX` | `BOX` | Com o valor de não correspondência em branco, a entrada é mantida. |
| `STK → PCE`, valor alternativo `C62` | `BOX` | `C62` | Um valor alternativo substitui todos os valores sem par. |
| Strip prefix, keep alphanumeric, UPPERCASE | `Art.-Nr. ab-12/3` | `AB123` | Use apenas se as suas ordens de compra usarem exatamente esta forma. |

Os espaços não são removidos automaticamente; adicione primeiro **Trim**, se necessário. Pares como `A → B` e `B → C` podem transformar `A` em `C` ao longo de duas execuções. Teste novamente cada código de saída como entrada.

Vídeo: Mapeamentos de valores

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/transformation-rules-05-value-mapping-preview-admin/v1/pt.mp4" %}
Mapeamentos de valores e regras por linha de tabela.
{% endembed %}

### Reformat date e Format number

| Passo | Entrada | Resultado | Atenção |
| --- | --- | --- | --- |
| Reformat date: `%d.%m.%Y` | `2026-10-28` | `28.10.2026` | A entrada tem de estar na forma armazenada `YYYY-MM-DD`. |
| Reformat date: `%d.%m.%Y` | texto sem data | inalterado | Texto ilegível permanece inalterado. |
| Format number: `de_DE`, 2 decimals | `1234.5` | `1234,50` | Sem separador de milhares; isto é formatação, não conversão. |
| Format number: `en_US`, 2 decimals | `1234.5` | `1234.50` | |

Num campo de data, o valor armazenado pode continuar em ISO enquanto o formato apresentado muda. Verifique em separado o valor armazenado e o apresentado.

Vídeo: Datas e números

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/transformation-rules-06-dates-and-numbers-preview-admin/v1/pt.mp4" %}
Formatar datas e números corretamente.
{% endembed %}

### Copiar de outro campo, Fix value e Clear

| Passo | Entrada | Resultado | Atenção |
| --- | --- | --- | --- |
| Read from another field, Trim, UPPERCASE | `··po-4711··` | `PO-4711` | A origem permanece inalterada: é uma cópia com processamento, não uma movimentação. |
| Fix value `EUR` | `USD` | `EUR` | Substitui o valor existente e não é uma conversão de moeda. Restrinja-o com uma condição. |
| Fix value `EUR` | vazio | `EUR` | |
| Clear | `Altwert` | vazio | Esvazia o valor; o campo e o documento permanecem. |

Para preencher apenas destinos vazios, adicione a condição **target is empty** e use **Fix value**. No menu de passos do editor não existe um passo "default" separado.

Vídeo: Copiar campos, valores fixos, Clear (em inglês)

[▶ Português](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/transformation-rules-07-field-copy-and-defaults-preview-admin/v1/pt.mp4) · [Legendas (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/transformation-rules-07-field-copy-and-defaults-preview-admin/v1/pt.vtt)

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/transformation-rules-07-field-copy-and-defaults-preview-admin/v2/en.mp4" %}
Transportar campos, valores fixos, Clear e valores por omissão.
{% endembed %}

### Reconstruir linhas de tabela

**Clear all rows** elimina as linhas da tabela selecionada; **Add a row** adiciona uma linha antes da primeira ou depois da última linha, usando um valor fixo ou um campo de cabeçalho para cada coluna. Isto não é uma soma automática das linhas existentes.

* A ordem é importante. **Clear all rows** e depois **Add a row** produz a nova linha. A ordem inversa remove a linha que acabou de ser adicionada.
* Sem um **Clear all rows** anterior, cada gravação acrescenta mais uma linha.
* Reconstruir linhas pode alterar as identidades das linhas e remover uma atribuição de ordem de compra existente. Para uma fatura que é deliberadamente correspondida pelo total, precisa também de uma [regra de PO matching](../more-settings/purchase-order/purchase-order-matching-rules.md) adequada.
* Uma regra de coluna é executada depois das regras de tabela, pelo que também limpa as linhas recém-adicionadas.
* Verifique novamente o número de linhas, os valores das colunas e o estado da correspondência após uma segunda gravação.

Vídeo: Reconstruir linhas de tabela

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/transformation-rules-08-table-rows-preview-admin/v1/pt.mp4" %}
Reconstruir linhas de tabela com Clear all rows e Add a row.
{% endembed %}

### Routing, ordem, dados mestre e repetições

**Routing** escreve a sub-organização do documento, como seleção fixa ou mapeada a partir de um valor de origem. Não concede permissões de utilizador nem toma decisões de aprovação. Use apenas sub-organizações existentes e teste o caso oposto.

Os âmbitos são executados pela ordem: campo de cabeçalho, routing, linhas de tabela, coluna de tabela. Um valor de cabeçalho já limpo pode, por isso, ser lido por uma regra de routing. **Also run after master data lookup** acrescenta uma passagem antes do PO matching para que uma regra possa usar valores preenchidos a partir dos dados mestre; não move para aí as restantes passagens. Em conjunto com **Run only once per document**, a regra aguarda por essa passagem durante a primeira extração. Verifique no registo de execução a condição, o resultado e a fase, e volte a carregar o documento para confirmar o efeito armazenado.

<figure><img src="../../../../../.gitbook/assets/transformation-routing-phases-pt-20261028.png" alt="As opções Run only once per document e Also run after master data lookup no editor de regras de transformação"><figcaption><p>As opções de execução única e da passagem adicional após o lookup de dados mestre (pré-visualização não gravada).</p></figcaption></figure>

Vídeo: Routing e execução

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/transformation-rules-09-routing-and-execution-preview-admin/v1/pt.mp4" %}
Routing, ordem, dados mestre e repetições.
{% endembed %}

### Fundamentos e âmbitos

Vídeo: Fundamentos, âmbitos e testes seguros (em inglês)

[▶ Português](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/transformation-rules-01-foundations-preview-admin/v1/pt.mp4) · [Legendas (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/transformation-rules-01-foundations-preview-admin/v1/pt.vtt)

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/transformation-rules-01-foundations-preview-admin/v2/en.mp4" %}
Escolher um âmbito, configurar origem e destino e verificar o resultado.
{% endembed %}

## Limites

As regras de transformação não executam o OCR novamente, não convertem unidades nem moedas matematicamente, não agregam linhas de tabela arbitrárias e não concluem uma contabilização ERP. O routing está limitado à sub-organização. Uma pré-visualização, um valor gravado, uma correspondência de PO e uma receção no ERP são verificações separadas.

## Documento de formação

{% file src="../../../../../.gitbook/assets/transformation-training-invoice-pt-20261028.pdf" %}
Transferir fatura de formação
{% endfile %}

A fatura fictícia contém duas linhas, diferentes representações da unidade e uma referência de ordem de compra em texto livre. Use-a para experimentar os exemplos acima.
