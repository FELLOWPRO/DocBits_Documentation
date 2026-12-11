# Configurar a reconciliação de unidades de medida

Com **Unit of measure reconcile**, o Company Brain pode explicar, para uma única fatura, por que motivo a quantidade, a unidade ou o preço não coincidem com a encomenda, a receção de mercadorias ou o conhecimento de embarque. Compara os quatro documentos linha a linha, converte-os para uma unidade de base e indica o fator de conversão com a sua fonte. Esta página destina-se a **administradores**. Os seus utilizadores encontram os exemplos de perguntas em [Pedir no chat a explicação de diferenças nas unidades de medida](uom-reconcile.md).

A função é um interruptor **por organização** e está **desativada por predefinição**. Apenas lê; não altera documentos, unidades nem fatores.

{% hint style="info" %}
O comportamento da função com os seus documentos e no seu ambiente não é abrangido por esta página. Os exemplos na página de utilizador são documentos de demonstração inventados, cujos valores foram recalculados nos testes automatizados da função.
{% endhint %}

## Ativar

1. Abra **Company Brain** → **Settings** e escolha o separador **Organisation**. Apenas os administradores veem este separador.
2. Desloque-se até **Functions**.
3. Ative **Unit of measure reconcile**.

A definição aplica-se a toda a organização. Na interface em alemão, o interruptor chama-se **Mengeneinheiten-Abgleich**.

## Pré-requisitos

O assistente só pode comparar o que existe no DocBits.

* **Fatura.** A fatura está no DocBits com a respetiva tabela de linhas extraída (número do artigo, quantidade, unidade, preço unitário, montante líquido).
* **Encomenda.** A encomenda está disponível no DocBits, por exemplo através da sincronização com o ERP ou de uma importação. A fatura tem de indicar o número da encomenda, ou a fatura do ERP tem de o conter.
* **Receção de mercadorias e conhecimento de embarque.** As receções de mercadorias e os dados do conhecimento de embarque estão disponíveis no DocBits, por exemplo através da sincronização com o ERP ou de uma importação. Sem receção de mercadorias, o assistente mostra uma lacuna e trabalha com a unidade de base do item master, se existir.
* **Item master com unidade de base e fator.** A linha da encomenda contém a unidade de base e o fator de conversão do artigo. Esta é a fonte de um fator em que mais se confia. Sem ela, o assistente deriva um fator da entrega ou utiliza a tabela padrão para peso e volume.
* **Tolerâncias no tipo de documento INVOICE.** Se pretender tolerâncias próprias para a quantidade e o preço unitário, configure-as nas definições de correspondência com a encomenda (PO match) do tipo de documento **INVOICE** e ative aí a tolerância. Sem uma tolerância configurada, aplica-se o padrão.

## O que verificar antes e depois de ativar

1. **Qualidade dos dados mestres.** Um fator em falta leva a **«factor not determinable»** e um fator derivado apenas da receção de mercadorias leva a **«not verifiable»**. Verifique a unidade de base e o fator dos artigos sobre os quais os seus utilizadores perguntam. Um fator que contradiz a tabela padrão (por exemplo 1 gal = 4,54609 l) é comunicado como **factor conflict** e nada é comparado com ele.
2. **Tolerâncias.** Verifique que tolerâncias se aplicam na sua organização. O assistente lê-as como a correspondência com a encomenda: tolerância do artigo, depois a definição do tipo de documento INVOICE (apenas se a tolerância estiver aí ativada) e, para o total, a tolerância do total do tipo de documento ou as definições de arredondamento. Se nenhuma delas estiver configurada, aplica-se o **padrão** de 0,1 por cento para a quantidade e o preço unitário e 2,00 para o total. A resposta identifica-o como **«Standard»**.
3. **Testar com uma fatura conhecida.** Pergunte no **Chat** com o agente **Smart Reasoning** por uma fatura cuja encomenda, receção de mercadorias e conhecimento de embarque conheça. Compare a quantidade, a unidade, o fator e a sua fonte com os documentos no DocBits.
4. **Testar uma fatura correspondente.** Uma fatura sem diferenças não deve mostrar desvio.
5. **Testar como utilizador de outra suborganização.** A fatura não deve ser encontrada.

## Quem vê que faturas

A função segue a **vista de suborganização do utilizador que pergunta**. As faturas de outras suborganizações não são encontradas: o assistente responde que não encontrou nenhuma fatura e não dá qualquer indicação sobre se a fatura existe. As encomendas, as receções de mercadorias e os conhecimentos de embarque são lidos dentro da organização e da suborganização da fatura. Um utilizador que comunica «no invoice found» para uma fatura que existe está, por isso, muitas vezes a trabalhar numa suborganização diferente.

## Proteção de dados

* O assistente trabalha com os dados da **sua organização** e apenas para as faturas que o utilizador que pergunta pode ver.
* A função **apenas lê**. Não escreve nada no DocBits nem no seu ERP.
* O texto dos documentos é reduzido a **códigos**, por exemplo números de artigo, unidades e números de documento. O texto livre, como descrições, notas e nomes, não é transmitido.
* A resposta indica IDs de documentos como fontes. Quem vê a resposta vê estes IDs.

## Limites desta fase

* **Uma fatura por pergunta.** Não existe uma avaliação sobre muitas faturas.
* **Apenas faturas.** Para outros tipos de documento, por exemplo guias de remessa, a função não encontra um ponto de partida.
* **No máximo 50 linhas de fatura e 5 encomendas por pergunta.** A resposta mostra o que ficou de fora («gaps»).
* **As entregas parciais, as faturas parciais e as notas de crédito** não são avaliadas como desvio. As linhas com quantidade ou montante negativo não são comparadas.
* **Moeda.** Se a moeda da fatura diferir da da encomenda ou for desconhecida, o preço e o total não são comparáveis.
* **Os números ambíguos**, como «12,500», não são adivinhados nem comparados.
* **Sem manutenção de fatores.** A função não altera fatores, unidades nem tolerâncias. As sugestões de correção não fazem parte desta função.
* **O motivo de correspondência** provém do registo da correspondência com a encomenda. Se o DocBits não registou nada para uma linha, a resposta indica «not logged».

Consulte também: [Pedir no chat a explicação de diferenças nas unidades de medida](uom-reconcile.md), [Tarefas e onde encontrá-las](tasks-and-where-to-find-them.md) e [O que pode e não pode fazer](what-it-can-and-cannot-do.md).
