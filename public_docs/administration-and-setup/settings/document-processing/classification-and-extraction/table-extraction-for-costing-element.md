# Extração de elementos de custo das tabelas

Os elementos de custo são encargos ou outros montantes que aparecem como linhas separadas numa tabela de fatura, por exemplo o frete ou uma taxa de embalagem, e que pretende contabilizar de forma diferente dos artigos normais. Se esta funcionalidade estiver ativada e o documento tiver linhas extraídas, o DocBits pode classificar essas linhas de acordo com os elementos de custo configurados para a organização. Um revisor pode corrigir a classificação de uma linha na tabela do documento.

## Ativar a configuração

1. Abra **Settings → Document Processing → Classification and Extraction** (grupo **Document Processing** da barra lateral).
2. Mantenha-se em **General** e expanda **Extraction**.
3. Localize **Table extraction for costing element** abaixo dos campos pedidos para a extração de tabelas. Um administrador pode ativar este interruptor para a organização.

<figure><img src="../../../../.gitbook/assets/costing-table-extraction-setting-en.png" alt="The Extraction section of the Classification and Extraction settings with the switches Table Extraction, AI Table extraction, Use Table Extraction Vision, Use Structured Extraction, Table extraction for costing element, Auto extract tax code, Save extraction rules, Extract hidden fields and the AI model selector"><figcaption><p><em>Imagem · inglês</em> — O interruptor <strong>Table extraction for costing element</strong> situa-se entre <strong>Use Structured Extraction (AI)</strong> e <strong>Auto extract tax code</strong>.</p></figcaption></figure>

{% hint style="info" %}
O interruptor por si só não cria elementos de custo nem linhas de fatura. Configure primeiro os elementos e importe os dados necessários. O [guia de configuração de elementos de custo](../../../../infor-integration-and-configuration/importing-customer-master-data/m3/table-extraction-for-costing-element.md) explica o exemplo M3. Consulte [Classification and Extraction](README.md) para os restantes controlos de extração.
{% endhint %}

## Rever ou corrigir uma linha

Abra um documento cuja tabela da fatura contenha linhas extraídas e observe o ícone de elemento de custo junto da linha relevante. Selecione o ícone para abrir as classificações disponíveis. Escolha o elemento de custo configurado correto ou escolha **Uncategorize** se a linha for um artigo comum. Em seguida, reveja a linha resultante e os totais antes de guardar o documento.

Se faltar o ícone ou uma classificação, confirme primeiro que o documento tem linhas extraídas, que a funcionalidade está ativada e que existe um elemento de custo configurado para a organização.
