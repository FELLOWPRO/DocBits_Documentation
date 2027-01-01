# Extração de elementos de custo das tabelas

Os elementos de custo são encargos ou outros montantes que aparecem como linhas separadas numa tabela de fatura, por exemplo o frete ou uma taxa de embalagem, e que pretende contabilizar de forma diferente dos artigos normais. Se esta funcionalidade estiver ativada e o documento tiver linhas extraídas, o DocBits pode classificar essas linhas de acordo com os elementos de custo configurados para a organização. Um revisor pode corrigir a classificação de uma linha na tabela do documento.

## Ativar a configuração

1. Como administrador, abra **Classificação E Extração** nas configurações. Se essa opção não aparecer no menu, abra `/settings/classify-extract` no seu ambiente DocBits.
2. Na aba **Em geral**, expanda **Extração**.
3. Abaixo dos campos solicitados, ative **Extração de tabela para elemento de custeio**.

<figure><img src="../../../../.gitbook/assets/doc-type-charge-0101-pt.png" alt="Opção “Extração de tabela para elemento de custeio” acima de “Extração automática do código tributário”" width="800"><figcaption><p>A primeira opção ativa o reconhecimento dos elementos de custo. No exemplo, ela está desativada.</p></figcaption></figure>

{% hint style="info" %}
O interruptor por si só não cria elementos de custo nem linhas de fatura. Configure primeiro os elementos e importe os dados necessários. O [guia de configuração de elementos de custo](../../../../infor-integration-and-configuration/importing-customer-master-data/m3/table-extraction-for-costing-element.md) explica o exemplo M3. Consulte [Classificação E Extração](README.md) para os restantes controlos de extração.
{% endhint %}

## Rever ou corrigir uma linha

Abra um documento cuja tabela da fatura contenha linhas extraídas e observe o ícone de elemento de custo junto da linha relevante. Selecione o ícone para abrir as classificações disponíveis. Escolha o elemento de custo configurado correto ou escolha **Uncategorize** se a linha for um artigo comum. Em seguida, reveja a linha resultante e os totais antes de guardar o documento.

Se faltar o ícone ou uma classificação, confirme primeiro que o documento tem linhas extraídas, que a funcionalidade está ativada e que existe um elemento de custo configurado para a organização.
