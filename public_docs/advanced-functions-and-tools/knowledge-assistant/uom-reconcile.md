# Pedir no chat a explicação de diferenças nas unidades de medida

Se a quantidade, a unidade ou o preço de uma fatura não coincidirem com a encomenda, a receção de mercadorias ou o conhecimento de embarque, o Company Brain pode dizer-lhe **porquê**. Pergunta por uma única fatura. O assistente compara a fatura, a encomenda, a receção de mercadorias e o conhecimento de embarque linha a linha, converte tudo para uma unidade de base e indica o fator de conversão e a sua origem. Sem esta função, teria de verificar dois ou três locais por si.

{% hint style="info" %}
Esta função é opcional e está **desativada por predefinição**. Um administrador ativa-a por organização (consulte [Configurar a reconciliação de unidades de medida](uom-reconcile-setup.md)). Se o assistente não comparar os documentos, pergunte ao seu administrador se **Unit of measure reconcile** está ativado.
{% endhint %}

{% hint style="info" %}
Os exemplos desta página utilizam **documentos de demonstração inventados**. Os valores foram recalculados nos testes automatizados da função. O comportamento da função com os seus documentos e no seu ambiente não é abrangido por esta página.
{% endhint %}

## O que obtém

Para uma fatura, o assistente compara, para cada linha da fatura, a **quantidade, a unidade, o preço por unidade e o total** entre estes documentos:

1. **Fatura**
2. **Encomenda**
3. **Receção de mercadorias**
4. **Conhecimento de embarque**

Converte cada documento para uma **unidade de base** e indica o **fator de conversão** com a sua **fonte**. Indica também a **tolerância** aplicada e os **IDs dos documentos** que utilizou como fontes.

O assistente pode comunicar estes tipos de desvio:

| Desvio | Significado |
| --- | --- |
| Unit | Os documentos usam unidades diferentes, por exemplo caixas em vez de unidades. |
| Pack size | A mesma unidade contém uma quantidade diferente, por exemplo uma caixa de 40 lb na encomenda e uma caixa de 50 lb na entrega. |
| Quantity | A quantidade difere após a conversão, fora da tolerância. |
| Price per unit | O preço por unidade de base difere fora da tolerância. Um preço diferente por caixa com o mesmo preço por unidade de base **não** é um desvio de preço. |
| Amount | O total difere embora a quantidade e o preço por unidade coincidam. |
| Factor conflict | O fator guardado para o artigo contradiz a tabela padrão, por exemplo um galão britânico em vez do galão americano. Nada é comparado com este fator e o assistente di-lo. |

Quando o DocBits os tem, a resposta contém também:

* o **motivo de correspondência** que o DocBits registou para a linha na correspondência com a encomenda, ou «not logged» se não existir,
* o **histórico de entregas** do fornecedor para o artigo, para que uma alteração do tamanho da embalagem fique visível.

## Como perguntar

1. Abra **Company Brain** → **Chat**.
2. Escolha o agente **Smart Reasoning** por baixo do campo de introdução. Consulte [Escolher o agente certo](choose-the-right-agent.md).
3. Pergunte por uma fatura e indique o **número da fatura**, o **nome do ficheiro** ou o **ID do documento**.

Exemplos de perguntas (as faturas de demonstração têm números em inglês):

* «Why do the quantities of invoice FB-INV-1001B not agree?»
* «Why does invoice FB-INV-1002 not match the goods receipt?»
* «Invoice FB-INV-1007B failed. Did the supplier change the carton size compared with earlier deliveries?»
* «Why was the price on invoice FB-INV-1008 flagged?»

O assistente precisa de **uma fatura**. Se várias faturas corresponderem à sua indicação, lista-as e pergunta qual quer dizer. Uma pergunta sobre muitas faturas ao mesmo tempo não é respondida por esta função. Consulte [Limites](#limites).

## Como ler a resposta

Uma resposta tem sempre os mesmos blocos. A formulação varia de caso para caso.

* **Documentos por linha.** Quantidade, unidade, preço por unidade e total de cada documento, com o ID do documento.
* **Unidade de base e fator.** Cada quantidade é mostrada convertida para a unidade de base. O assistente indica o fator e a sua fonte (consulte [De onde vem o fator](#de-onde-vem-o-fator)).
* **Tipo de desvio.** Um ou mais dos tipos da tabela acima, ou nenhum desvio.
* **Tolerância.** O valor, se é uma percentagem ou um valor absoluto, e de onde provém.
* **Veredicto.** Para cada linha: sem desvio, dentro da tolerância (apenas as unidades diferem, ou o resto é arredondamento), desvio, ou não verificável.
* **Fontes.** Os IDs dos documentos que o assistente utilizou.

### De onde vem o fator

| Fonte | Significado |
| --- | --- |
| Item master | A unidade de base e o fator guardados para o artigo na linha da encomenda. |
| Bill of lading | Derivado do conhecimento de embarque, por exemplo a quantidade líquida por unidade. O assistente identifica-o como **derived**. |
| Goods receipt | Derivado da receção de mercadorias. O assistente identifica-o como **derived**. |
| Standard conversion | Uma tabela fixa para peso (lb, kg, oz, g) e volume (gal, l, ml). |

A ordem pela qual o assistente confia nas fontes:

* Para a **linha da encomenda**: item master, depois a tabela padrão, depois a entrega.
* Para a **fatura, a receção de mercadorias e o conhecimento de embarque**: conhecimento de embarque, depois item master, depois a tabela padrão.

Um fator que foi derivado **apenas da receção de mercadorias** não pode confirmar essa mesma receção de mercadorias. O assistente diz então **«not verifiable»** para esta comparação e não a considera correta. Se não for conhecido qualquer fator, vê **«factor not determinable»**. O assistente nunca adivinha um fator.

### Tolerância

O assistente lê as tolerâncias do DocBits, da mesma forma que a correspondência com a encomenda:

* **Quantidade e preço unitário:** a tolerância do artigo, caso contrário a definição do tipo de documento **INVOICE**. A definição do tipo de documento só conta se a tolerância estiver aí ativada.
* **Total:** a tolerância do total do tipo de documento INVOICE, caso contrário as definições de arredondamento da organização.

Se a sua organização não tiver configurado nenhuma destas, o assistente utiliza um **padrão** de 0,1 por cento para a quantidade e o preço unitário e 2,00 para o total, e identifica-o como **«Standard»** na resposta. A resposta indica o valor, a sua unidade e a sua fonte.

## Exemplos

Os valores provêm de documentos de demonstração inventados. Todos os montantes estão em USD.

### Exemplo 1: tamanho da embalagem, caixa de 40 lb em vez de caixa de 50 lb

Fatura FB-INV-1001B: 80 caixas (CS) a 97,50. Encomenda FB-PO-1001B: 100 CS a 78,00. O item master indica 1 CS = 40 lb. O fornecedor expediu caixas de 50 lb.

| Documento | Quantidade | Preço por unidade | Total | Fator | Quantidade de base |
| --- | ---: | ---: | ---: | --- | ---: |
| Fatura FB-INV-1001B | 80 CS | 97,50 | 7 800,00 | 50 lb por CS, conhecimento de embarque (derived) | 4 000 lb |
| Encomenda FB-PO-1001B | 100 CS | 78,00 | 7 800,00 | 40 lb por CS, item master | 4 000 lb |
| Receção de mercadorias FB-GR-1001B | 4 000 lb | | | unidade de base | 4 000 lb |
| Conhecimento de embarque FB-BOL-1001B | 80 caixas, líquido 4 000 lb | | | | 4 000 lb |

* Tipos de desvio: **Unit** e **Pack size** («40 lb no item master, 50 lb segundo o conhecimento de embarque»).
* O preço por lb é 1,95 na fatura e na encomenda. Isto **não é um desvio de preço**.
* O assistente mostra também o que o fator do item master daria: 80 x 40 lb = 3 200 lb.
* Veredicto: **desvio** (tamanho da embalagem).

### Exemplo 2: caixas em vez de unidades, fator apenas da receção de mercadorias

Fatura FB-INV-1002: 50 CS a 42,00, total 2 100,00. A receção de mercadorias FB-GR-1002 regista 300 unidades (EA). O conhecimento de embarque indica 50 caixas. Não há fator guardado no item master.

* O assistente deriva 1 CS = 6 EA da entrega e identifica-o como **derived**: 50 CS = 300 EA, 42,00 por CS = 7,00 por EA.
* Tipo de desvio: **Unit**.
* Como o fator provém apenas da receção de mercadorias, não pode confirmar a receção de mercadorias. O veredicto é **not verifiable**.
* Um administrador pode manter a unidade de base e o fator no item master, para que o fator não tenha de ser derivado da entrega. Consulte [Configurar a reconciliação de unidades de medida](uom-reconcile-setup.md).

### Exemplo 3: quilograma em vez de libra, arredondamento

Fatura FB-INV-1003: 1 200 kg a 5,80, total 6 960,00. Encomenda FB-PO-1003: 2 646 lb a 2,63, total 6 958,98. Receção de mercadorias FB-GR-1003: 2 645 lb.

* Fonte do fator: **standard conversion** (não derivado). 1 200 kg = 2 645,55 lb.
* Preço por lb: 2,63 na fatura (5,80 por kg) e 2,63 na encomenda.
* O total difere em 1,02. Com a tolerância padrão de 2,00, está dentro da tolerância.
* Tipo de desvio: **Unit**. Veredicto: **dentro da tolerância**. As comparações de quantidades estão também todas dentro da tolerância.

### Exemplo 4: o fornecedor alterou o tamanho da embalagem

Fatura FB-INV-1007B: 120 caixotes (CTN) a 60,00. Encomenda: 100 CTN a 72,00, item master 1 CTN = 30 lb. Receção de mercadorias FB-GR-1007B: 3 000 lb. Uma entrega anterior do mesmo fornecedor, FB-GR-1007A, tinha caixotes de 30 lb.

* O preço por lb é 2,40 na fatura e na encomenda.
* Tipos de desvio: **Unit** e **Pack size**.
* A partir do histórico de entregas, o assistente acrescenta: «earlier delivery FB-GR-1007A: 1 CTN = 30 lb, now 25 lb».
* Veredicto: **desvio** (tamanho da embalagem). O peso e o preço por lb são os mesmos; apenas o tamanho do caixote mudou.

## O que significam «not logged» e «not verifiable»

* **not logged:** o DocBits não tem registo do motivo da correspondência com a encomenda para esta linha. O assistente não adivinha um motivo.
* **not verifiable:** não foi possível converter ou comparar um documento, por exemplo porque o fator provém apenas da mesma receção de mercadorias, a moeda difere ou falta um fator. **Não** significa que a linha esteja correta.

## Porque aparece «no invoice found»

Só vê faturas da **sua própria vista**. Se o seu utilizador trabalha numa suborganização, as faturas de outras suborganizações **não são encontradas**. O assistente responde então que não encontrou nenhuma fatura e não diz se a fatura existe noutro local. Se esperava que a fatura existisse, verifique o número da fatura e pergunte ao seu administrador em que organização está a trabalhar.

## Limites

* **Ler, não alterar.** O assistente explica. Não altera fatores de conversão, unidades nem documentos. Uma sugestão de correção não faz parte desta função.
* **Uma fatura por pergunta.** A função funciona para faturas. Para outros tipos de documento, não encontra um ponto de partida.
* **No máximo 50 linhas de fatura e 5 encomendas por pergunta.** Se uma fatura tiver mais, a resposta di-lo («gaps») e compara apenas as primeiras.
* **As entregas parciais, as faturas parciais e as notas de crédito não são avaliadas como desvio.** Uma quantidade inferior à encomenda ou à entrega não é comunicada como desvio. As linhas com quantidade ou montante negativo (nota de crédito, estorno) não são comparadas.
* **Moeda.** A moeda da fatura é comparada com a da encomenda. Se diferir ou for desconhecida, o preço e o total **não são comparáveis**.
* **Sem adivinhar números.** Um número que pode ser lido de duas formas, como «12,500», não é comparado.
* **Os dados têm de existir no DocBits.** A encomenda, a receção de mercadorias e o conhecimento de embarque têm de estar disponíveis no DocBits, por exemplo através da sincronização com o ERP. Se faltar um documento, a resposta mostra-o como uma lacuna.

## Mensagens que pode ver

| Mensagem | O que significa | O que fazer |
| --- | --- | --- |
| no invoice found | Não existe nenhuma fatura com este número, nome de ficheiro ou ID na sua vista, ou pertence a outra suborganização. | Verifique o número ou o ID. Pergunte ao seu administrador em que organização está a trabalhar. |
| several invoices match | Mais do que uma fatura corresponde à sua indicação. | Diga qual quer dizer, por exemplo com o ID do documento. |
| factor not determinable | Não é conhecido nenhum fator de conversão para uma unidade. | Peça ao seu administrador que mantenha a unidade de base e o fator no item master. |
| not verifiable | A comparação não pode ser feita de forma fiável. | Leia o motivo na resposta, por exemplo «factor derived from the same goods receipt». |
| not logged | O DocBits não tem motivo de correspondência registado para esta linha. | Nada a fazer. |
| Standard (tolerância) | Não foi encontrada nenhuma tolerância da sua organização; aplicam-se os valores padrão. | Pergunte ao seu administrador se deve ser configurada uma tolerância. |

Consulte também: [Tarefas e onde encontrá-las](tasks-and-where-to-find-them.md), [Escolher o agente certo](choose-the-right-agent.md), [Pedir no chat a explicação dos tempos de processamento de faturas](invoice-processing-times.md) e [O que pode e não pode fazer](what-it-can-and-cannot-do.md).
