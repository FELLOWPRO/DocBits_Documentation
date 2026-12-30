# Tela de Correspondência de Ordem de Compra

[Verificar uma fatura em 5 minutos](../../../practice/invoice-check.md) · [Diagnóstico por sintoma](../../../practice/diagnosis.md) · [Estado dos documentos](../dashboard/document-status.md)

**Divergência na encomenda** · Verifique número, fornecedor e unidade. Se associar 50 EUR de 118 EUR, ficam por associar 68 EUR. [Consultoria sênior · divergência em um pedido](../../../practice/50-cases.md#chat-4)

Utilize **PO Matching** para comparar as linhas da ordem de compra carregadas para um documento com as linhas da fatura extraídas desse documento. Os dados da ordem de compra podem vir de uma integração com o ERP ou de outra importação configurada. O ecrã mostra o documento ao lado das duas tabelas, para que possa verificar números, quantidades, preços e diferenças antes de guardar ou exportar.

## Corresponder linhas da fatura a uma ordem de compra

O exemplo começa com um número de ordem de compra reconhecido e três linhas da fatura correspondidas. Mostra depois a pesquisa manual como exceção, uma ligação incorreta intencional, uma correspondência parcial, a correspondência automática e a gravação. Verifique o resultado depois de recarregar; guardar uma correspondência não aprova nem exporta a fatura por si só.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/po-matching-customer/v4/pt.mp4" %}

[Ver o vídeo com legendas](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/po-matching-customer/v4/pt.html)

{% hint style="info" %}
A gravação utiliza dados de teste sintéticos com três linhas de fatura extraídas e a respetiva ordem de compra. Papel, caixas de arquivo e entrega totalizam 118 EUR líquidos. A correspondência completa mostra 118 EUR correspondidos e nada em aberto.
{% endhint %}

<figure><img src="../../../.gitbook/assets/po-practice-v4-full-pt.png" alt="Correspondência completa: as três linhas da fatura estão ligadas, com 118 EUR correspondidos e 0 EUR em aberto."><figcaption><p>Correspondência completa: as três linhas da fatura estão ligadas, com 118 EUR correspondidos e 0 EUR em aberto.</p></figcaption></figure>

## Encontrar e inspecionar uma ordem de compra

1. Abra a fatura em **PO Matching**. Quando o número da ordem de compra é reconhecido, o DocBits carrega a ordem correspondente. Utilize a pesquisa manual quando o número está em falta ou quando precisa de inspecionar outra ordem.
2. Selecione o ícone de filtro junto da caixa de pesquisa para **Keyword**, **Supplier**, **Status**, **Order Status**, datas, intervalo de montantes, ordenação e o número de registos apresentados. Selecione **More** para critérios adicionais. Selecione **Apply** para pesquisar ou **Clear** para reiniciar os filtros.
3. Selecione um número de ordem de compra acima da tabela para inspecionar as respetivas linhas. O ícone de atualização junto do número recarrega os dados dessa ordem. Uma recarga pode depender da integração configurada.
4. Compare cada linha da ordem de compra com a fatura e a tabela extraída. O **+** abre os detalhes de correspondência existentes; não liga, por si só, a linha à fatura.

<figure><img src="../../../.gitbook/assets/po-practice-v4-search-pt.png" alt="A pesquisa manual mostra as três linhas da ordem de compra de teste. Utilize os filtros quando for necessário; um número de ordem reconhecido não exige uma segunda pesquisa."><figcaption><p>A pesquisa manual mostra as três linhas da ordem de compra de teste. Utilize os filtros quando for necessário; um número de ordem reconhecido não exige uma segunda pesquisa.</p></figcaption></figure>

<figure><img src="../../../.gitbook/assets/po-practice-v4-partial-pt.png" alt="Correspondência parcial: o papel representa EUR 50 correspondidos; EUR 68 permanecem em aberto. Uma correspondência parcial não significa um limite fixo de cinquenta por cento."><figcaption><p>Correspondência parcial: o papel representa EUR 50 correspondidos; EUR 68 permanecem em aberto. Uma correspondência parcial não significa um limite fixo de cinquenta por cento.</p></figcaption></figure>

## Corresponder linhas e rever o resultado

Quando ambas as tabelas contêm linhas, ligue uma linha da fatura à linha correspondente da ordem de compra arrastando-a, ou utilize as ações de correspondência do menu de contexto da linha. **Auto Match** tenta ligar as linhas elegíveis através das regras da sua organização. Verifique o resultado antes de guardar: um número de artigo coincidente, por si só, não prova que a quantidade, o preço ou as condições de entrega estão de acordo. Consulte [Ferramentas de Correspondência de Ordem de Compra](purchase-order-matching-tools.md) para a barra de ferramentas, os controlos das colunas e as ações manuais, e [Atalhos de teclado](keyboard-shortcuts.md) para as ações de teclado.

Se um documento não for correspondido, leia o motivo apresentado acima da área da ordem de compra. Pode indicar que o número de PO está em falta, que a ordem não foi encontrada, que as respetivas linhas não estão disponíveis ou que a fatura não tem linhas extraídas. Corrija o documento ou a configuração indicada por esse motivo. Um administrador pode inspecionar as [regras de correspondência](../../../administration-and-setup/settings/global-settings/document-types/more-settings/purchase-order/purchase-order-matching-rules.md) e a [extração de tabelas](../../../administration-and-setup/settings/document-processing/classification-and-extraction/README.md) quando não aparece nenhuma linha da fatura.

Mensagens comuns e passos seguintes:

| O que vê | O que verificar |
| --- | --- |
| Sem número de ordem de compra | Introduza ou corrija o número de PO no documento e guarde. |
| Não foi encontrada nenhuma ordem de compra | Verifique o número e se a ordem foi importada para esta organização. |
| A ordem foi encontrada, mas não está ligada | Experimente **Auto Match** ou ligue as linhas manualmente depois de verificar ambas as tabelas. |
| Nenhuma linha da ordem corresponde | Compare os valores da fatura com os da ordem e verifique o histórico de correspondência. |
| Sem linhas de item na fatura | Verifique a [extração de tabelas](../../../administration-and-setup/settings/document-processing/classification-and-extraction/README.md) antes de tentar corresponder. |
| Sem linhas de ordem em aberto | Verifique os [estados de linha consumida](../../../administration-and-setup/settings/global-settings/document-types/more-settings/purchase-order/consumed-po-line-status.md) e os estados excluídos. |

{% hint style="warning" %}
Guardar pode voltar a acionar a correspondência depois de um número de PO alterado ou recentemente detetado. Verifique o resultado apresentado depois de guardar. Se não for possível guardar uma correspondência, leia o erro apresentado no ecrã e peça a um administrador para verificar as [regras de transformação](../../../administration-and-setup/settings/global-settings/document-types/transformation-rules/README.md) e as [regras de correspondência](../../../administration-and-setup/settings/global-settings/document-types/more-settings/purchase-order/purchase-order-matching-rules.md).
{% endhint %}

Utilize **Matching history** (ícone de relógio, onde as suas permissões o permitirem) para inspecionar como foi decidida uma correspondência anterior. É uma vista só de leitura. Pode rever que regras foram executadas e porque é que um candidato não correspondeu; abrir o histórico não exporta o documento.

### Mais de uma linha por correspondência

Uma única linha da fatura pode corresponder a várias linhas da ordem, ou o contrário, quando as suas regras de correspondência o permitirem. Abra os detalhes do **+** numa linha para inspecionar qualquer correspondência múltipla existente. Verifique a quantidade e o preço combinados, não apenas uma linha. Um painel de detalhes vazio significa que não há nenhuma correspondência múltipla para inspecionar. Consulte [Ferramentas de Correspondência de Ordem de Compra](purchase-order-matching-tools.md) para alterar ligações.

### Quantidades, diferenças e descontos

Consoante a configuração, a correspondência pode comparar a quantidade de entrega encomendada, recebida ou restante, bem como o preço unitário, o número de artigo e outros campos mapeados. Uma diferença pode ser aceite se o tipo de documento tiver uma tolerância configurada. Verifique a divergência apresentada antes de a aceitar. As [configurações de tolerância](../../../administration-and-setup/settings/global-settings/document-types/more-settings/purchase-order/purchase-order-tolerance-settings-additional-purchase-order-tolerance.md) e as [orientações sobre descontos](../review-quote-details/discounts.md) explicam estes casos.

A área de totais, quando disponível, ajuda a reconciliar o valor líquido da fatura com as linhas correspondidas e os encargos. Se permanecer um **Unsettled amount**, inspecione os valores individuais das linhas e qualquer [elemento de custo](../../../administration-and-setup/settings/document-processing/classification-and-extraction/table-extraction-for-costing-element.md) antes da exportação.

## Verificar os totais e guardar

Reveja a pré-visualização da fatura à direita e compare os totais das linhas e quaisquer encargos. Para uma explicação completa das ações da barra de ferramentas superior, consulte [Ferramentas de Correspondência de Ordem de Compra](purchase-order-matching-tools.md). Selecione **Save** depois de alterar correspondências. Selecione **Export** apenas depois de ter verificado o documento e o resultado da correspondência; a seta junto a Export mostra opções de exportação adicionais configuradas. A sua organização pode ter ações de exportação diferentes.

A barra de ferramentas da pré-visualização permite-lhe navegar entre as páginas do documento, ampliar, transferir o original e abrir uma vista ampliada. Utilize-a para verificar se o número da ordem de compra e os valores das linhas aparecem realmente na fatura. Se sair com alterações de correspondência não guardadas, estas podem perder-se.

As comparações disponíveis e os valores de tolerância dependem das definições do seu tipo de documento. Leia [Regras de Correspondência de PO](../../../administration-and-setup/settings/global-settings/document-types/more-settings/purchase-order/purchase-order-matching-rules.md), [Configurações de Tolerância](../../../administration-and-setup/settings/global-settings/document-types/more-settings/purchase-order/purchase-order-tolerance-settings-additional-purchase-order-tolerance.md), [Estados Desativados](../../../administration-and-setup/settings/global-settings/document-types/more-settings/purchase-order/purchase-order-disable-statuses.md) e [Estado da Linha de PO Consumida](../../../administration-and-setup/settings/global-settings/document-types/more-settings/purchase-order/consumed-po-line-status.md) para as definições de administrador. Para linhas de muitos para um, consulte [Descontos](../review-quote-details/discounts.md) e as [Ferramentas de Correspondência](purchase-order-matching-tools.md).
