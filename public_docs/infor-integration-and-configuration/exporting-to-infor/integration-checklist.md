# Lista de verificação das integrações LN e CSD

Use-a com os guias [LN](ln/README.md) e [CSD](csd/README.md) para acordar o mapeamento e verificar o resultado ERP.

## Registar o âmbito

Documente ambiente, organização/suborganização, empresa de destino, interface, versões dos mapeamentos e responsáveis. Use `<DOCBITS_ORG_ID>`, `<TARGET_COMPANY>`, `<SUPPLIER_ID>`, `<INVOICE_NUMBER>` e `<CORRELATION_ID>` nos exemplos partilhados. São marcadores, não um payload importável. Guarde dados reais e credenciais em registos protegidos, sem os copiar para documentação geral.

## Rever o mapeamento

| Área | Verificação |
| --- | --- |
| Fornecedor e empresa | Identificador existente e mesma entidade em ambos os sistemas; empresas financeira/logística LN corretas. |
| Encaminhamento | Organização/suborganização e exportação corretas. Se houver grupos de vendors CSD, acordar a correspondência e o tratamento de valores sem associação. |
| Identidade e datas | Número, tipo, duplicados e notas de crédito acordados. Comparar origem, data interpretada e formato de saída; `03/04` é ambíguo sem convenção. |
| Valores | Moeda, líquido, impostos, total, arredondamento e câmbio quando necessário. |
| Impostos | Código, país, base e valor nos cabeçalhos/linhas realmente enviados, não apenas visíveis no DocBits. |
| Pedidos e custos | Referências completas de pedido, linha e recebimento, com sufixos acordados. Para custos: contas, dimensões e processo sem pedido. |
| IDM e resultado | Documento, metadados e ligação corretos; registo/estado ERP que comprova a aceitação e correlação das respostas. |

## Testes de aceitação

Teste fora de produção: fatura com pedido válido; sem pedido se necessária; várias linhas fiscais se aplicável; fornecedor inválido; rejeição no destino; repetição corrigida sem duplicados; documento IDM se incluído. Verifique os registos ERP e guarde os resultados.

Criar e alterar fornecedores no portal exige testes separados de criação, alteração, duplicados e rejeição. A aceitação de faturas não verifica essa função.

## Diagnóstico e rastreabilidade

Verifique ambiente, endpoint, credenciais e permissões. Se faltar um imposto, siga payload e transformações até à validação ERP. Para datas, compare origem, interpretação e exportação. Para pedidos, confira referências e importação; para custos, o processo sem pedido [CSD](csd/README.md#faturas-sem-pedido).

Siga a mesma fatura pelo DocBits, ION e IDM quando usados, até ao registo ERP ou rejeição. Anote data/hora com fuso, versão do mapeamento, correlação e estado de cada sistema. HTTP correto do ION ou um documento IDM não comprova aceitação ERP. Procure um registo existente antes de repetir e confirme o retorno configurado, sem presumir callback automático.

**Que ligação falta?** · [Infor e exportação](../../practice/50-cases.md#set-7)
