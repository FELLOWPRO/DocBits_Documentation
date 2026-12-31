# Classificação e extração

## Visão geral

**Classificação e extração** controla como o DocBits reconhece que tipo de documento recebeu (classificação) e como lê os valores e as tabelas desse documento (extração). É usada pelos administradores para ajustar a divisão, a extração de tabelas, a comparação de montantes e a atribuição automática do tipo de documento em toda a organização. As alterações afetam os documentos processados a seguir.

Nestas configurações, pode:

* Controlar como os documentos carregados são **divididos** e quantas páginas são processadas
* Configurar a **formatação dos valores** para a comparação de montantes
* Configurar a **extração de tabelas**, incluindo o modelo de IA usado por fornecedor
* Ativar ou desativar o processamento de ficheiros **ZUGFeRD** não suportados
* Definir **regras de classificação** que atribuem automaticamente um tipo de documento
* Consultar os **Modelos de IA** e as suas etiquetas treinadas

A página tem **Em geral** e **Regras de Classificação** e, além disso, **Modelos de IA** quando o módulo de modelos e etiquetas está ativado para a sua organização. Os modelos de classificação personalizados e as etiquetas em **Modelos de IA** são separados do seletor de nível de extração em **Em geral → Extração**.

| Separador | Conteúdo |
|---|---|
| Em geral | Divisão de documentos, Processamento de documentos, Formatação de Quantidade, Extração, Documento Eletrônico |
| Regras de Classificação | Regras regex que classificam documentos pelo nome de origem |
| Modelos de IA | Modelos treinados personalizados com as suas etiquetas, tipos de documento e prioridade |

## Aceder às configurações de classificação e extração

Aceda a **Configurações** → **Processamento de documentos** → **Classificação e extração**.

## Qual configuração atua em cada etapa do processo?

<figure><img src="../../../../.gitbook/assets/process-extraction-pt-20261028.png" alt="Processo do ficheiro aos dados reconhecidos: entrada, tipo de documento, valores extraídos e resultado"><figcaption><p>Classificação e extração em cada etapa do processo. O diagrama é esquemático; as configurações ativas da sua organização determinam o comportamento real.</p></figcaption></figure>

A classificação responde à pergunta **«Que tipo de documento é este?»**. A extração responde **«Que valores contém?»**. As configurações nesta página afetam pontos diferentes do processamento e não devem ser entendidas como um único interruptor de IA.

1. **Preparar os dados de entrada** – Nos PDFs pode usar-se o texto existente ou o OCR; os documentos eletrónicos suportados podem fornecer valores estruturados. Uma divisão ativada pode separar um documento recebido com base nos critérios de código de barras ou QR configurados.
2. **Identificar o tipo de documento** – As regras e os modelos de classificação atribuem documentos a um tipo e, se necessário, a um subtipo. Esta atribuição deve distinguir-se da extração posterior de campos e tabelas.
3. **Extrair valores** – As tabelas podem seguir caminhos diferentes consoante a configuração e as regras guardadas aplicáveis. Os campos de cabeçalho têm os seus próprios indicadores de origem. O modelo de IA selecionado, por si só, não explica portanto cada linha ou valor de campo.
4. **Verificar a origem dos resultados** – No ecrã de validação, verifique que separador de tabela contém as linhas e que indicador de origem tem um campo de cabeçalho. Se faltar uma etapa de processamento, leia os registos do documento antes de alterar configurações.

### Distinguir entre o caminho das regras e o caminho da IA

As regras de tabela guardadas adequadas podem determinar a extração da tabela para o modelo ou fornecedor em causa. Sem regras adequadas, pode usar-se o caminho da IA quando a extração de tabelas por IA está ativada. Colunas individuais podem ter as suas próprias opções de IA. Um campo de cabeçalho preenchido pela IA não significa que a tabela também tenha sido extraída pela IA; os campos de cabeçalho e as tabelas são decididos em separado.

O guia de diagnóstico [Que caminho de extração foi usado?](../../../../overview-and-basics/faq/document-processing/which-extraction-path-was-used.md) explica separadores, identificadores de origem e protocolos. A página [Modelo de IA](ai-model.md) explica o padrão da organização e as substituições associadas ao modelo.

<figure><img src="../../../../.gitbook/assets/classify-overview-pt-1231.png" alt="Separador Em geral com as secções Divisão de documentos e Processamento de documentos."><figcaption><p>Defina onde dividir o ficheiro e quantas páginas processar em cada documento.</p></figcaption></figure>

## Em geral <a href="#general" id="general"></a>

{% hint style="warning" %}
As configurações aqui aplicam-se a toda a organização e aos documentos processados a seguir. Reinicie um documento para o extrair novamente com uma configuração alterada.
{% endhint %}

No separador **Em geral**, abra a secção pretendida. Confirme primeiro se selecionou a organização correta. O DocBits guarda a maioria das alterações de imediato. Se alterar o campo **Padrão de código de barras** e este contiver um valor, valide o padrão antes de o guardar. Se mudar a versão da extração de tabelas, o DocBits pede confirmação.

### Divisão de documentos <a href="#document-splitting" id="document-splitting"></a>

**Dividir** determina se um documento carregado é dividido em vários documentos quando aparece um código de barras numa das suas páginas. A lista pendente oferece:

* Por predefinição, o DocBits processa o ficheiro como um único documento.
* **Dividido por código de barras/QR-Code** – o documento é dividido em cada código de barras detetado.

<figure><img src="../../../../.gitbook/assets/classify-split-pt-1231.png" alt="Divisão por código de barras ou código QR com CODE-128 e QR-CODE selecionados."><figcaption><p>Escolha os tipos de código que o DocBits deve reconhecer. Para limitar a divisão a valores específicos, indique um padrão de código de barras. O conteúdo desse campo está oculto na imagem.</p></figcaption></figure>

Quando **Dividido por código de barras/QR-Code** está selecionado, aparecem mais dois campos:

* **Tipo de código de barras** – um ou mais tipos de código de barras a detetar, por exemplo *CODE-128* ou *QR-CODE*.
* **Padrão de código de barras** – uma regex que o valor do código de barras tem de cumprir antes de a divisão ser desencadeada. Deixe-o vazio para dividir em qualquer código de barras dos tipos selecionados. O padrão é validado antes de ser guardado; uma expressão inválida é comunicada imediatamente.

Depois de uma divisão bem-sucedida, o documento principal é eliminado e as páginas continuam como documentos separados que partilham o mesmo lote.

<figure><img src="../../../../.gitbook/assets/anatomy-barcode-split.svg" alt="Ilustração isométrica de oito folhas numa bandeja com um scanner a ler um código de barras na folha 6. Separadores estão à frente das folhas 3 e 6, dividindo as folhas em três documentos, e um elástico envolve toda a bandeja."><figcaption><p>Exemplo com o padrão <code>^INV\d{6}$</code>: os códigos das folhas 3 e 6 correspondem e cada um inicia um novo documento, o código da folha 4 não corresponde e não divide nada, e o elástico representa o lote que os documentos resultantes partilham.</p></figcaption></figure>

### Processamento de documentos <a href="#document-processing" id="document-processing"></a>

**Páginas a processar** limita quantas páginas são sujeitas a OCR, classificadas e extraídas por documento.

<figure><img src="../../../../.gitbook/assets/classify-process-pt-1231.png" alt="Campo Páginas a processar com o valor 10."><figcaption><p>Neste exemplo, o DocBits processa as primeiras dez páginas e guarda o documento completo. Para processar todas as páginas, deixe o campo vazio ou introduza 0.</p></figcaption></figure>

* Vazio ou **0** significa que todas as páginas são processadas.
* Um número *N* limita o OCR, a classificação e a extração às primeiras *N* páginas. O documento completo continua a ser guardado, apresentado e exportado; as páginas além do limite são apresentadas em modo de leitura.

### Formatação de Quantidade <a href="#amount-formatting" id="amount-formatting"></a>

Dois interruptores controlam como os montantes são comparados com os dados mestres e com os pedidos de compra.

<figure><img src="../../../../.gitbook/assets/classify-amount-pt-1231.png" alt="Ambas as opções de comparação de valores estão desativadas."><figcaption><p>Se não ativar o arredondamento nem exigir uma correspondência exata, aplica-se a tolerância predefinida.</p></figcaption></figure>

| Permitir arredondamento | Exigir correspondência exata | Diferença permitida na comparação de montantes |
| --- | --- | --- |
| desligado | desligado | ±0,05 (comportamento predefinido) |
| ligado | desligado | ±0,5 |
| desligado | ligado | nenhuma, os montantes têm de coincidir exatamente |

Apenas um dos dois interruptores pode estar ativo de cada vez; ativar um desativa o outro. Escolha a correspondência exata apenas se os seus dados mestres e as encomendas tiverem os mesmos montantes ao cêntimo.

### Extração de tabelas <a href="#table-extraction" id="table-extraction"></a>

{% hint style="info" %}
**Pré-requisitos para extrair tabelas**

* O tipo de documento tem **colunas de tabela** (Configurações → Processamento de documentos → Tipos de documento → [Colunas de tabela](../../global-settings/document-types/table-columns/README.md)). Sem colunas, não há nada para onde extrair.
* **Extração de tabela** ou **Extração de tabela de IA** está ligado abaixo, para toda a organização.
* O documento tem texto legível: o OCR foi executado ou usa-se E-Text para PDFs nativos digitais ([Configurações de OCR](../ocr-settings.md)).
* O treino e as substituições do modelo de IA aplicam-se **por layout**, não por nome de fornecedor. Uma tabela treinada aplica-se a todos os documentos que o DocBits atribui a esse layout. Normalmente provêm de um só fornecedor, mas também podem provir de outro fornecedor com um layout muito semelhante.
{% endhint %}

Pode extrair tabelas de documentos ativando **Extração de tabela** ou **Extração de tabela de IA**. Uma tabela treinada (com base em IA ou manual) está sempre associada a um layout reconhecido.

<figure><img src="../../../../.gitbook/assets/classify-table-pt-1231.png" alt="As duas opções de extração de tabelas estão ativas."><figcaption><p>A primeira opção aplica as regras guardadas. A segunda permite extrair tabelas com inteligência artificial.</p></figcaption></figure>

**Extração de tabela** – Ativa a extração de tabelas baseada em regras. As tabelas são treinadas por layout no ecrã de validação (vista de extração de tabelas).\
Saiba mais sobre o treino [aqui](../../../setup/document-training/training-line-fields-table-training/defining-tables-and-columns.md).

**Extração de tabela de IA** – Usa IA para extrair tabelas de qualquer fornecedor sem treino. Se os resultados de um layout não forem suficientemente precisos, treine a tabela num documento com esse layout; as regras guardadas passam então a ter precedência sobre a IA para esse layout.

**Utilizar Visão Computacional para Extração de Tabelas (IA)** – Escolha a entrada para a extração de tabelas por IA numa lista pendente com quatro modos. Trata-se de uma seleção de modo, não de um interruptor separado de ligar/desligar. Alterar o modo selecionado guarda a configuração imediatamente:

* **Desativado (somente texto)** – Só é usado o texto do OCR.
* **Somente imagens** – Só é lida a imagem da página.
* **Híbrido (texto e imagens)** – A camada de texto e a imagem da página são combinadas no mesmo pedido.
* **Automático (decidido por documento)** – O DocBits escolhe, por documento, entre entrada só de texto ou híbrida.

<figure><img src="../../../../.gitbook/assets/classify-vision-pt-1231.png" alt="Lista dos quatro modos de análise com Desativado (somente texto) selecionado."><figcaption><p>Pode usar texto, imagens ou ambos. No modo automático, o DocBits escolhe a fonte de dados para cada documento.</p></figcaption></figure>

**Utilizar Extração Estruturada (IA)** – O interruptor define o padrão de saída estruturada da organização. As colunas pedidas dependem da seleção tri-estado Use AI; as substituições de modelo e o treino por fornecedor também contam. Leia o [guia completo de configuração, pré-visualização e exemplo](../../../../end-user-and-partner-section/end-user-section/ai-table/structured-output.md) para a Structured Output para tabelas.

<figure><img src="../../../../.gitbook/assets/structured-output-settings-pt-20261104.png" alt="Controlos de extração atuais. Structured Output está desativado nesta configuração existente, por isso não é apresentada nenhuma pré-visualização do esquema."><figcaption><p>Controlos de extração atuais. Structured Output está desativado nesta configuração existente, por isso não é apresentada nenhuma pré-visualização do esquema.</p></figcaption></figure>

**Extração de tabela para elemento de custeio** – Quando ativada, o DocBits pode extrair elementos de custo das tabelas ao nível da linha e classificá-los em conformidade.\
Explicação detalhada disponível [aqui](table-extraction-for-costing-element.md).

**Extração automática do código tributário** – Quando ativada, o sistema preenche automaticamente o campo **Código tributário** no ecrã de validação, desde que esteja configurado um campo de código de imposto.\
Mais informações sobre esta configuração [aqui](auto-extract-tax-code.md).

**Guardar regras de extração (apenas administradores)** – Só os administradores podem clicar em *Guardar regras* no treino de tabelas. Ative-a quando os utilizadores continuam a guardar regras que quebram a extração de um fornecedor.

**Extrair campos ocultos** – Os campos marcados como ocultos nas configurações de campos também são extraídos. Use-a quando um valor é necessário para uma regra ou uma exportação mas não deve aparecer no ecrã de validação.

**Modelo de IA** – Define o modelo da organização para a extração de campos e tabelas. O menu oferece Full, Fast, Nexus, Nexus Flash, Auto e Auto Nexus. Verifique a disponibilidade, a qualidade, o tempo de execução e o custo com documentos representativos. Um nível não é sempre o mais preciso ou o mais rápido para todos os documentos. As substituições de modelo podem substituir a configuração da organização. A tabela abaixo do seletor mostra:

* Que **fornecedores** usam que modelo de IA
* Se usam extração estruturada (IA) e E-Text
* Opções para eliminar uma entrada e repor assim o fornecedor no valor predefinido

Esta configuração é explicada em detalhe [aqui](ai-model.md).

#### Porque é que a tabela parece diferente de fornecedor para fornecedor?

O processamento da tabela depende das regras guardadas e das configurações no contexto do fornecedor ou do modelo em causa:

* **Regras guardadas** (treino de tabelas): posição da tabela e mapeamento das suas colunas no layout desse fornecedor.
* **Etiquetas de tabelas de IA e regras de formatação**: indicações que o utilizador guardou para a tabela de IA desse layout.
* **Modelo de IA específico do modelo de extração** – A seleção feita no ecrã de validação é guardada por organização e modelo de extração atual. Não altera automaticamente todos os modelos do mesmo fornecedor. Sem uma substituição, usa-se a configuração aplicável da organização.

Assim, o fornecedor A com regras guardadas mostra uma tabela determinística no separador *Extracted table* do ecrã de validação, enquanto o fornecedor B sem regras recebe a *AI Extracted table*. Para que o fornecedor B se comporte como o A, treine a tabela de B uma vez. Para repor um fornecedor, elimine as suas regras no ecrã de validação ou reponha os seus dados de treino na tabela do Modelo de IA. Isto pressupõe que o DocBits atribui A e B a layouts diferentes: se ambos partilharem um layout, partilham também as regras guardadas, e eliminá-las afeta os dois.

<a id="preference-keys"></a>

#### Chaves de preferência

Cada interruptor desta secção é guardado como uma preferência da organização. Use a chave quando definir o valor através da API (`/preferences/set_preference`), de um script ou do DocBits MCP (`get_preference` / `set_preference`).

| Configuração (etiqueta na interface) | Chave de preferência | Valores | Predefinição | Âmbito |
|---|---|---|---|---|
| Dividir | `SPLIT_DOCUMENT_ON_BARCODE` | `true` / `false` | `false` | Organização |
| Tipo de código de barras | `SPLIT_DOCUMENT_BARCODE_TYPE` | lista de nomes de tipos de código de barras | vazio | Organização |
| Padrão de código de barras | `SPLIT_DOCUMENT_BARCODE_PATTERN` | cadeia regex | vazio | Organização |
| Páginas a processar | `RESTRICT_TO_PAGES` | número; vazio ou `0` = todas as páginas | `150` (ver notas) | Organização |
| Permitir arredondamento durante comparação de valores | `AMOUNTS_ROUNDING` | `true` / `false` | `false` | Organização |
| Exigir correspondência exata para comparação de valores | `AMOUNTS_NO_ROUNDING` | `true` / `false` | `false` | Organização |
| Extração de tabela | `TABLE_EXTRACTION_SETTING` | `true` / `false` | `false` | Organização |
| Extração de tabela de IA | `USE_AI_TABLE_EXTRACTION` | `true` / `false` | `false` | Organização |
| Utilizar Visão Computacional para Extração de Tabelas (IA) | `TABLE_EXTRACTION_VISION_MODE` | `off`, `vision`, `hybrid`, `auto`; quando não definida, a preferência antiga determina o modo | vazio, equivale a `off` (ver notas) | Organização |
| Visão computacional para tabelas (interruptor antigo) | `TABLE_EXTRACTION_USE_VISION` | `true` / `false`; significa, na prática, `vision` | `false` | Organização |
| Utilizar Extração Estruturada (IA) | `USE_STRUCTURED_EXTRACTION` | `true` / `false` | predefinição do ambiente (ver notas) | Organização; substituível por layout |
| Extração de tabela para elemento de custeio | `CHARGES_TABLE_EXTRACTION` | `true` / `false` | `false` | Organização |
| Extração automática do código tributário | `AUTO_EXTRACT_TAX_CODE` | `true` / `false` | `false` | Organização |
| Guardar regras de extração (apenas administradores) | `ONLY_ADMIN_CAN_SAVE_RULES` | `true` / `false` | `false` | Organização |
| Extrair campos ocultos | `EXTRACT_HIDDEN_FIELDS` | `true` / `false` | `true` | Organização |
| Modelo de IA | `AI_MODEL` | nome do nível: Full, Fast, Nexus, Nexus Flash, Auto, Auto Nexus (definido através do seletor Modelo de IA; os valores técnicos guardados são geridos pelo DocBits) | predefinição do ambiente (ver notas) | Organização; substituível por layout |
| Versão da extração de tabelas (confirmação) | `TBL_EXT_VERSION` | cadeia de versão | – | Organização |
| Configurações de OCR → Utilizar os dados de IA para tabelas, se disponíveis | `USE_AI_DATA_FOR_TABLE` | `true` / `false` | `true` | Organização |
| Configurações de OCR → Utilizar texto eletrónico, se disponível | `USE_ETEXT_IF_AVAILABLE` | `true` / `false` | `true` | Organização; substituível por layout |

Notas:

* As preferências booleanas são guardadas como as cadeias `true` / `false`. Uma chave não definida usa o valor predefinido dessa configuração; a interface mostra **Extrair campos ocultos** como ligada quando não está definida. Não assuma que toda a chave ausente significa false. Na maioria destas chaves, o DocBits converte `1` ou `0` em `true` / `false`. Não o faz com todas: `USE_STRUCTURED_EXTRACTION`, `EXTRACT_HIDDEN_FIELDS` e `CHARGES_TABLE_EXTRACTION`, por exemplo, são guardadas exatamente como são enviadas. Envie sempre `true` ou `false`.
* `RESTRICT_TO_PAGES`: enquanto a sua organização não tiver guardado um valor próprio, aplica-se a predefinição de `150` páginas. Um valor vazio guardado ou `0` significa todas as páginas.
* `AI_MODEL` e `USE_STRUCTURED_EXTRACTION` não têm uma predefinição fixa: enquanto a sua organização não tiver guardado um valor próprio, aplica-se a predefinição do seu ambiente DocBits. A página de definições mostra o valor em vigor. Num layout novo sem regras de tabela guardadas, o DocBits pode ativar automaticamente a extração estruturada e guardar essa definição para o layout, consulte [Structured Output para tabelas](../../../../end-user-and-partner-section/end-user-section/ai-table/structured-output.md).
* Um `TABLE_EXTRACTION_VISION_MODE` não definido é resolvido a partir do interruptor antigo `TABLE_EXTRACTION_USE_VISION`: `true` resolve para `vision`, qualquer outro valor para `off`.
* Alterar uma chave produz efeito nos documentos processados posteriormente. Reinicie um documento para o extrair novamente com a nova configuração.
* `AI_MODEL`, `USE_STRUCTURED_EXTRACTION` e `USE_ETEXT_IF_AVAILABLE` podem ser substituídas para um único layout: um administrador abre um documento com esse layout no ecrã de validação e altera a definição em **Mais opções**. A substituição passa então a ter precedência sobre a preferência da organização e o documento é reiniciado. Consulte [Modelo de IA específico do fornecedor](../../../../end-user-and-partner-section/end-user-section/validation-screen/supplier-specific-ai-model-for-field-and-table-extraction.md) e [Structured Output para tabelas](../../../../end-user-and-partner-section/end-user-section/ai-table/structured-output.md).
* Através do [DocBits MCP](../../../../advanced-functions-and-tools/docbits-mcp/README.md), `get_preference` lê uma chave e `set_preference` escreve-a. Para escrever são necessários direitos de administrador da organização.

### Documento Eletrônico <a href="#electronic-document" id="electronic-document"></a>

**Processo não suportado ZUGFeRD PDF** – Se estiver ativado, as versões **ZUGFeRD** não suportadas são processadas como PDFs padrão e o XML incorporado é ignorado.

A lista de versões **ZUGFeRD** suportadas encontra-se [aqui](../../global-settings/document-types/edi/zugferd/README.md).

<figure><img src="../../../../.gitbook/assets/classify-edoc-pt-1231.png" alt="Opção de processamento de ficheiros PDF de versões não suportadas do ZUGFeRD ativada."><figcaption><p>Se a versão do ZUGFeRD não for suportada, o DocBits processa o PDF e ignora o XML incorporado.</p></figcaption></figure>

## Regras de Classificação <a href="#classification-rules" id="classification-rules"></a>

O separador **Regras de Classificação** lista as regras que atribuem automaticamente um tipo de documento durante o processamento. Cada regra compara um **padrão de expressão regular** com o nome de origem do documento e, em caso de correspondência, define o tipo de documento e, opcionalmente, um subtipo de documento.

Mude para o separador clicando em **Regras de Classificação** no topo da página.

<figure><img src="../../../../.gitbook/assets/classify-rules-pt-1231.png" alt="Campo Pesquisar por coluna, botão Adicionar e cabeçalhos da tabela de regras."><figcaption><p>Procure uma regra existente ou selecione Adicionar para criar uma regra.</p></figcaption></figure>

A tabela tem uma linha por regra, com estas colunas:

* **Tipo** – onde o padrão é aplicado. Existem dois tipos: **Código de barras** e **E-Mail**.
* **Padrão** – a regex guardada para a regra.
* **Tipo de documento** – o tipo de documento atribuído quando o padrão corresponde.
* **Tipo de subdocumento** – o subtipo de documento atribuído quando o padrão corresponde.
* **Suborganização** – a suborganização à qual a regra está limitada. Vazio significa que a regra se aplica a todas as suborganizações.
* **Ações** – o menu da linha com *Editar* e *Eliminar*.

O campo de pesquisa acima da tabela filtra todas as colunas, incluindo as etiquetas apresentadas nas colunas de lista pendente.

### Adicionar uma nova regra de classificação

1.  Clique em **Adicionar** acima da tabela.

    <figure><img src="../../../../.gitbook/assets/classify-rule-pt-1231.png" alt="Janela Configurar regra de classificação com o campo Padrão e a opção Mostrar ajuda."><figcaption><p>O campo Tipo indica o nome de origem a comparar com o padrão. O campo Tipo de documento define a categoria a atribuir quando existe uma correspondência.</p></figcaption></figure>
2. Preencha os campos:
   * **Padrão** (obrigatório) – a regex que a regra procura.
   * **Tipo** (obrigatório) – **Código de barras** ou **E-Mail**. Isto decide contra que nome de origem o padrão é comparado.
   * **Suborganização** *(opcional)* – limita a regra a uma suborganização.
   * **Tipo de documento** – o tipo de documento atribuído quando o padrão corresponde.
   * **Tipo de subdocumento** *(opcional)* – um tipo mais específico; a lista depende do tipo de documento selecionado. Alterar o tipo de documento limpa o subtipo de documento.
3.  Clique em **Salvar**.

A caixa de diálogo valida o padrão antes de guardar. Um padrão já usado por outra regra é rejeitado com um aviso de padrão duplicado; um padrão vazio é rejeitado com a mensagem de campo obrigatório.

#### Ajuda do padrão

O interruptor **Mostrar ajuda** abaixo do campo de padrão abre uma referência em linha com os formatos de nome de origem contra os quais o padrão é comparado:

* **O365** – `E-mail compartilhado + Pasta › E-mail compartilhado › Pasta › E-mail › ID`
* **Gmail** – `E-mail + Pasta › Pasta › E-mail › ID`

<figure><img src="../../../../.gitbook/assets/classify-help-pt-1231.png" alt="Ordem dos campos para O365 e Gmail e exemplos de expressões regulares."><figcaption><p>Verifique a ordem dos campos do seu serviço de correio. No nome de origem, os dois pontos separam os campos.</p></figcaption></figure>

Exemplos apresentados no painel:

* `.*@acme\.de.*` – qualquer origem dessa caixa de correio
* `^ap@acme\.de:.*` – uma caixa de correio específica, qualquer pasta

Dica: ancore com `^` / `$` para correspondências exatas, escape pontos como `\.` e use `:` como separador de campos. O primeiro conjunto de campos presente no nome de origem vence.

Se usar o tipo **E-Mail**, o padrão é comparado com os nomes da caixa de correio e da pasta do correio importado, não com o conteúdo do documento.

### Editar uma regra de classificação

1.  Clique nos três pontos na coluna **Ações** da regra que pretende alterar.
2.  Selecione **Editar**. A caixa de diálogo abre com os valores atuais da regra.
3. Faça as suas alterações ao padrão, tipo, suborganização, tipo de documento ou subtipo de documento.
4.  Clique em **Salvar**.

Aplica-se a mesma validação da adição de uma regra: o padrão não pode estar vazio nem duplicar o padrão de outra regra.

### Eliminar uma regra de classificação

1. Clique nos três pontos na coluna **Ações**.
2. Selecione **Eliminar**.

A regra é removida da lista imediatamente. Eliminar uma regra não altera documentos que já foram classificados com ela.

## Modelos de IA <a href="#ai-models" id="ai-models"></a>

O separador **Modelos de IA** mostra os modelos treinados personalizados disponíveis para a classificação de documentos e as respetivas etiquetas. Só aparece quando o módulo de modelos e etiquetas está ativado para a sua organização.

<figure><img src="../../../../.gitbook/assets/classify-models-pt-1231.png" alt="O separador Modelos de IA apresenta a mensagem «Nenhum registro encontrado!»."><figcaption><p>A lista fica vazia se a organização ainda não tiver modelos personalizados de classificação.</p></figcaption></figure>

Se não existir nenhum modelo personalizado para a organização, o separador mostra *Nenhum registro encontrado!*.

### Modelos

Cada modelo é uma entrada expansível com:

* O **nome do modelo** e um indicador **Predefinido** no modelo que é usado quando nada mais se aplica.
* O número de **etiquetas** treinadas para esse modelo.
* Por modelo, uma vez expandido: **Tipo**, **Apenas a primeira página** e **Versão**.

Abaixo dessa informação, são listadas as etiquetas do modelo.

### Etiquetas

As etiquetas são o que o modelo aprende. Cada etiqueta mapeia um padrão que o modelo reconhece para um tipo de documento.

* **Nome** – o nome da etiqueta.
* **Modelo seguinte** – um modelo que continua o processamento da saída desta etiqueta.
* **Tipo de documento** – o tipo de documento atribuído pela etiqueta.
* **Tipo de subdocumento** – um tipo mais específico para a etiqueta.
* **Prioridade** – a ordem em que as etiquetas são avaliadas; primeiro os números mais baixos.

O campo de pesquisa acima da tabela de etiquetas filtra as etiquetas do modelo selecionado.

### Editar uma etiqueta

Clique no ícone de caneta numa linha de etiqueta para abrir a caixa de diálogo de edição. Esta oferece **Modelo seguinte** e **Tipo de documento**; defina um deles, pois a caixa de diálogo exige um modelo seguinte ou um tipo de documento. Clique em **Salvar** para aplicar a alteração.

## Páginas relacionadas

* [AI Table](../../../../end-user-and-partner-section/end-user-section/ai-table/README.md)
* [Structured Output para tabelas](../../../../end-user-and-partner-section/end-user-section/ai-table/structured-output.md)
* [Modelo de IA](ai-model.md) – os seis níveis de extração e como um fornecedor obtém o seu próprio modelo
* [Extração automática do código tributário](auto-extract-tax-code.md)
* [Extração de tabela para elemento de custeio](table-extraction-for-costing-element.md)
* [Configurações de OCR](../ocr-settings.md)