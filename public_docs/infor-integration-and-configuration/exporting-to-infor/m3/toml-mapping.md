# Exportar para o M3 com um mapeamento TOML

Um mapeamento TOML indica ao DocBits **que dados da fatura o M3 deve receber e como prepará-los**. Pode associar número da fatura, moeda e linhas de pedido aos campos do M3. O arquivo também pode conter regras para determinadas diferenças entre uma fatura e o respectivo pedido de compra.

O TOML contém instruções; não envia faturas por si só. O DocBits utiliza-o através de uma configuração ativa **Infor IDM + M3 (TOML)** aplicável ao documento.

## O que posso fazer com TOML?

| Objetivo | Configuração | Exemplo |
| --- | --- | --- |
| Enviar dados da fatura | Associar um campo DocBits a um campo de cabeçalho do M3. | Número da fatura em `SINO`. |
| Enviar dados do pedido | Associar valores de cada linha de recebimento preparada. | Número do pedido da linha em `PUNO`. |
| Enviar montantes e linhas adicionais | Mapear linhas de impostos, custos e encargos presentes. | Montante de um custo numa linha do M3. |
| Tratar diferenças em relação ao pedido | Definir critérios e ações para os casos suportados pelo processo. | Determinar o tratamento de um preço fora da tolerância. |
| Tratar notas de débito ou crédito | Configurar mapeamentos separados quando o processo as gera. | Cabeçalho e linhas da nota resultante. |

Os campos obrigatórios dependem da configuração do M3. Acorde regras e consequências contabilísticas com os responsáveis pelo M3 e pelas finanças. Nem todas as faturas geram todos os tipos de linha.

## Acompanhar uma fatura durante a exportação

Imagine uma fatura de teste **INV-1001** com uma linha de pedido:

1. O DocBits lê a fatura e os campos extraídos.
2. Se for correspondida a um pedido, as regras configuradas ajudam a determinar as linhas e os valores preparados.
3. O TOML coloca os valores nos campos do M3: neste exemplo, número da fatura em `SINO` e número do pedido de cada recebimento em `PUNO`.
4. A configuração TOML ativa envia os dados ao destino configurado. Verifique o resultado no DocBits e confirme recebimento e lançamento contabilístico no M3.

Uma pré-visualização ou uma configuração ativa não comprovam, por si sós, recebimento ou lançamento. O exemplo também não significa que todas as exportações criem linhas de pedido ou efetuem lançamentos automáticos.

## Passo 1: Preparar um teste seguro

1. Identifique organização, tipo de documento e eventual suborganização.
2. Obtenha um modelo TOML aprovado e os arquivos corretos de conexão Infor e mapeamento IDM. O arquivo de conexão pode conter credenciais; trate-o de forma segura.
3. Salve uma cópia do mapeamento funcional. Prepare uma fatura representativa e um destino M3 de **teste**, incluindo os casos de pedido e de diferenças pertinentes.

## Passo 2: Escolher os dados para o M3

Abra **Configurações → Processamento de documentos → Consulta de dados mestre → Gestão de regras** e o conjunto aplicável. Duplique primeiro um modelo **Default** só de leitura. O painel do arquivo TOML apresenta o mapeamento; a lista de regras mostra o que pode afetar os dados preparados.

Procure o cabeçalho e as linhas de recebimento. Este fragmento é ilustrativo, **não é um arquivo completo**:

```toml
[export_configuration.header.fields]
SINO = "[invoice_id]"

[export_configuration.receipt_lines.fields]
PUNO = "[[purchase_order]]"
```

Leia `SINO = "[invoice_id]"` assim:

1. `SINO` é o campo de destino no M3.
2. `[invoice_id]` identifica o campo do documento DocBits a ler.
3. Se contiver `INV-1001`, esse é o valor esperado para `SINO`.

`[[purchase_order]]` lê o número do pedido da **linha atual**. Nestes exemplos, parênteses retos simples dentro de aspas indicam um campo do documento; duplos indicam um valor da linha. Texto sem parênteses é um valor fixo. Os parênteses do título de uma secção identificam uma parte do arquivo e têm outra função.

Confirme os identificadores de origem e destino com o responsável pela integração. Mantenha aspas e parênteses ao editar e salve o conjunto de regras. TOML válido pode produzir valores errados se o campo ou tipo de linha estiver incorreto.

### Outras partes do arquivo

| Secção | Função |
| --- | --- |
| `metadata` | Descreve arquivo e versão; não ativa a exportação. |
| `export_configuration.header.fields` | Mapeia dados da fatura completa. |
| `export_configuration.receipt_lines.fields` | Mapeia cada linha de recebimento preparada. |
| `tax_lines`, `cost_lines`, `order_header_charges`, `order_line_charges` | Mapeiam impostos, custos e encargos presentes. |
| `debit_note`, `credit_note` | Mapeamentos separados das notas geradas pelo processo. |
| `conflict_resolution.rule` | Regras com indicador ativo, critérios e ações. |
| `enums` | Opções com nome; não as ativa automaticamente como regras. |

A [Gestão de regras](../../../administration-and-setup/settings/document-processing/rule-manager/README.md) explica critérios e ações. Teste um caso que satisfaça a condição e outro que não a satisfaça; o resultado correto depende da regra acordada.

## Passo 3: Atribuir TOML à exportação

<figure><img src="../../../.gitbook/assets/prior-u024-pt.png" alt="Configuração de exportação Infor IDM + M3 com TOML"><figcaption><p>Configuração de exportação Infor IDM + M3 com TOML</p></figcaption></figure>

1. Abra **Configurações → Exportação** na organização pretendida. Crie ou abra uma configuração que tenha autorização para manter.
2. Escolha **Tipo de documento** e eventual **Suborganização**.
3. Selecione **Infor** para a exportação e **Infor IDM + M3 (TOML)** como tipo Infor. Na imagem, a marca Infor aparece incorretamente como **Informações** e o subtipo é **Tipo de informação**.
4. Adicione os arquivos de conexão e mapeamento IDM necessários. No campo de mapeamento TOML, carregue o arquivo aprovado ou escolha o conjunto guardado através da seleção TOML. Na imagem, o botão é **Selecione Toml Sample**; outras versões usam **Select Toml Sample** ou **Select TOML**. O arquivo `.properties` da outra variante M3 é diferente.
5. Reveja tipo, âmbito e arquivos antes de salvar. Abra novamente a configuração para confirmar o TOML atribuído. Siga o processo de aprovação ao ativar ou alterar uma configuração.

## Passo 4: Verificar a exportação TOML ativa

Na lista de exportações, encontre a linha do tipo de documento e da suborganização corretos:

1. A configuração deve estar **ativa**, com indicador verde.
2. O **Método de exportação** deve ser `infor-m3-toml-cloud`. `infor-m3-cloud` corresponde à outra variante de mapeamento M3.
3. Abra a configuração e confirme o arquivo ou conjunto TOML pretendido. O título é livre e não identifica o método por si só.

Isto mostra a configuração atual; não prova que arquivo uma exportação anterior usou nem que o M3 recebeu uma fatura.

## Passo 5: Testar valores e transferência

1. Em um ambiente não produtivo, salve o conjunto e atribua-o à configuração pertinente. Na Gestão de regras, abra **Test Export Json**, informe o ID do documento de teste e escolha **Test**. Usa-se a configuração guardada e atribuída, não alterações não salvas.
2. Compare número da fatura, fornecedor, moeda, datas e total com o documento. Depois verifique todas as linhas de recebimento, impostos, custos e encargos aplicáveis. No exemplo, `SINO` deve conter `INV-1001`.
3. Teste os casos de pedido e diferenças relevantes. Um cabeçalho correto não valida, por si só, linhas ou regras.
4. Execute o teste completo acordado para um destino autorizado. Verifique o DocBits e peça ao responsável pelo M3 que confirme **recebimento e lançamento contabilístico separadamente**. Um pedido aceite não confirma o lançamento.

## Se o resultado não for o esperado

| Observação | Verificar primeiro |
| --- | --- |
| Campo vazio ou incorreto | ID DocBits, parênteses, tipo de linha e TOML guardado da configuração ativa. |
| Linha ausente ou montante diferente | Documento de origem, linhas preparadas e resultado das regras antes de alterar o mapeamento. |
| O M3 rejeita a transferência | Resposta, requisitos dos campos de destino e conexão. Antes de reenviar, verifique se o documento já foi recebido. |

Consulte também a [integração M3](README.md).
