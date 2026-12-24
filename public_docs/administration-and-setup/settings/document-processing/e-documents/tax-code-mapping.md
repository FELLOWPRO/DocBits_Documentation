# Associar categorias de IVA de faturas eletrónicas a códigos ERP

<figure><img src="../../../../.gitbook/assets/edoc-tax-mapping-page-20261207-pt.png" alt="A página de mapeamento de códigos fiscais com o botão Adicionar mapeamento e uma tabela vazia"><figcaption><p>Mapeamento de códigos fiscais com a tabela vazia. As entradas são acrescentadas com Adicionar mapeamento.</p></figcaption></figure>

Uma fatura eletrónica pode conter uma categoria de IVA como **S** em vez do código fiscal ERP. O mapeamento define a conversão. É independente de corrigir montantes fiscais ou regras de validação.

## Requisitos

Precisa de permissões de administrador; a página não está disponível para os outros utilizadores. As alterações aplicam-se apenas à organização atual. Tenha à mão o país fiscal, a categoria de IVA e a taxa de imposto das faturas em causa, bem como o código fiscal ERP acordado com o administrador do ERP.

## Adicionar um mapeamento

1. Abra **Configurações → Processamento de Documentos → Documentos eletrônicos → Mapeamento do Código Tributário**. A tabela lista as entradas existentes com as colunas **País fiscal**, **Categoria de IVA da fatura eletrônica**, **Taxa de imposto (%)**, **Código tributário ERP**, **Suborganizações** e **Ativo**. Uma tabela vazia mostra apenas a linha de cabeçalho.
2. Escolha **Adicionar mapeamento**. Abre-se a caixa de diálogo **Adicionar mapeamento de código tributário**.

<figure><img src="../../../../.gitbook/assets/edoc-tax-mapping-form-20261207-pt.png" alt="A caixa de diálogo Adicionar mapeamento de código tributário antes de guardar uma entrada"><figcaption><p>O formulário antes de guardar uma entrada.</p></figcaption></figure>
3. Introduza o **País fiscal** com código ISO de duas letras, por exemplo `DE`. O campo é obrigatório.
4. Selecione a **Categoria de IVA da fatura eletrônica** (predefinição **S — Standard rate**). A lista é fixa e contém as dez categorias abaixo. Têm significados diferentes; não as troque para contornar um erro.

<figure><img src="../../../../.gitbook/assets/edoc-tax-mapping-category-20261207-pt.png" alt="A lista das dez categorias de IVA de faturas eletrónicas aberta na caixa de diálogo"><figcaption><p>A lista fixa de categorias de IVA.</p></figcaption></figure>
5. Opcionalmente, introduza a **Taxa de imposto (%)**. Deixe vazio para aceitar qualquer taxa desta categoria.
6. Introduza o **Código tributário ERP**. Deixe vazio para permitir expressamente exportar a categoria original sem conversão; use apenas se o destino aceitar a categoria. Estas entradas aparecem com um distintivo laranja **allowed unmapped**.
7. Opcionalmente, escolha uma suborganização em **Suborganizações** (seleção única). Deixe vazio para aplicar o mapeamento a toda a organização. Para várias suborganizações, crie uma entrada para cada uma.
8. Escolha **Adicionar**. As novas entradas ficam sempre ativas; a coluna **Ativo** é apenas de apresentação (visto verde).
9. Teste uma fatura eletrónica representativa com um destino de exportação controlado e teste também um mapeamento em falta para verificar o caso de erro.

| Código | Significado |
|---|---|
| S | Taxa normal |
| AA | Taxa reduzida |
| Z | Taxa zero |
| E | Isento de imposto |
| AE | Autoliquidação de IVA |
| K | Isento intracomunitário |
| G | Exportação fora da UE |
| O | Fora do âmbito do imposto |
| L | Ilhas Canárias (IGIC) |
| M | Ceuta/Melilla (IPSI) |

As designações das categorias aparecem em inglês em todos os idiomas da interface.

Por exemplo, uma fatura alemã com a categoria `S` e a taxa `19` precisa do código ERP configurado para esse caso. Obtenha o código real na configuração do seu ERP; um código de demonstração não é uma predefinição de produção.

## Regras de introdução

* O país fiscal tem de ter exatamente duas letras.
* O código fiscal ERP pode ter no máximo 50 caracteres e não pode conter um sublinhado (`_`).
* Só pode existir uma entrada ativa para a mesma combinação de país, categoria, taxa e suborganização. Caso contrário, o DocBits rejeita a entrada com "An active mapping with this key already exists".

## Que entrada é usada

Quando várias entradas se adequam a uma linha da fatura, ganha a mais específica: uma entrada da suborganização prevalece sobre uma entrada de toda a organização, e uma entrada com taxa exata prevalece sobre uma entrada apenas da categoria. Se duas entradas forem igualmente específicas, a correspondência é ambígua e a exportação pára com um erro; por isso, evite entradas sobrepostas.

## O que acontece na exportação

Antes de uma exportação, o DocBits substitui as categorias de IVA originais (como `S` ou `Z`) nos campos de código fiscal e nas colunas fiscais das tabelas pelo código fiscal ERP mapeado. Se uma categoria não tiver entrada, a exportação pára com um erro, em vez de enviar um código fiscal inválido para o ERP. Uma entrada com código ERP vazio deixa passar a categoria original. As alterações aplicam-se apenas a exportações posteriores; as exportações anteriores não são alteradas.

## Alterar ou eliminar um mapeamento

As entradas não podem ser editadas. Para alterar uma, elimine-a com o ícone vermelho do caixote do lixo na última coluna (confirme o diálogo) e adicione-a de novo. A eliminação é permanente e afeta apenas exportações futuras.

## Resolver erros

Num erro de mapeamento em falta, compare o país, a categoria, a taxa e a suborganização da fatura com as suas entradas. Verifique a resposta de integração antes de repetir uma exportação de resultado incerto.

Consulte [Validação de faturas eletrónicas](validation-rules/README.md) e [Exportação](../export/README.md).
