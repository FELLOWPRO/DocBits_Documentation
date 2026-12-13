# Configurações OCR

## Visão geral

O OCR (reconhecimento ótico de caracteres) converte páginas digitalizadas em texto. Estas configurações controlam o rigor com que o DocBits verifica a qualidade da digitalização, se lê o texto já incorporado num PDF, que versão de OCR usa e como os campos de cabeçalho e as tabelas são extraídos. Aplicam-se a toda a organização e são usadas pelos administradores quando os documentos são lidos mal ou quando os resultados da extração mudam após uma atualização do OCR. As alterações afetam os documentos processados depois.

## Que configuração para que problema?

| Problema que vê | Configuração a verificar | O que altera | Risco ou efeito secundário |
| --- | --- | --- | --- |
| Digitalizações fracas são processadas e produzem valores errados | Limite de **Qualidade OCR** e o tratamento de baixa qualidade | Os documentos abaixo do limite são processados na mesma, aguardam a sua confirmação ou param com um erro | Um limite alto com **Apresentar erro** interrompe totalmente os documentos afetados; não são processados mais |
| Digitalizações inclinadas são lidas mal | **Utilizar DESKEW, se disponível** | Endireita as páginas digitalizadas antes de serem lidas | Altera a forma como as digitalizações são lidas, pelo que os resultados de documentos redigitalizados ou reprocessados podem diferir ligeiramente |
| PDFs digitais são lentos ou lidos de forma diferente do esperado | **Utilizar texto eletrónico, se disponível** | As páginas com texto incorporado usam esse texto; as outras páginas são lidas com OCR | Desligá-la envia todas as páginas por OCR, o que é mais lento e pode alterar valores |
| Colunas ou montantes de tabelas estão errados | **Utilizar dados de IA para tabelas, se disponíveis** | As células de tabela dos documentos lidos por OCR são preenchidas com o texto reconhecido pela IA | O conteúdo das tabelas pode mudar nos documentos lidos com OCR; não se aplica a documentos lidos a partir de texto incorporado |
| Campos de cabeçalho em falta ou errados | **Utilizar extração por regras** e **Utilizar extração por IA** | Que métodos encontram os campos de cabeçalho, pela ordem regras primeiro, depois IA | Desligar um método remove-o da extração do cabeçalho |
| As regras de extração existentes deixaram de corresponder após uma atualização do OCR, ou configura uma nova organização | **Versão OCR de IA** (**Nexus** ou **Nexus Classic**) | Como um texto como `D-64372` é dividido em elementos; consulte a explicação em [Configurações gerais de OCR](#configuracoes-gerais-de-ocr) | Mudar de versão pode alterar os valores dos documentos processados depois |

{% embed url="https://youtu.be/5XqEP-5fq6M" %}
OCR e texto eletrónico no DocBits: vista OCR, modo de depuração, qualidade, correção de inclinação e extração de cabeçalho
{% endembed %}

Neste vídeo, aprenderá como o OCR e o texto eletrónico funcionam no DocBits e como os configurar para melhorar a precisão da extração.

O DocBits suporta duas formas de ler texto:
*   **OCR (reconhecimento ótico de caracteres):** lê o texto impresso dos documentos digitalizados e converte-o em dados que pode validar.
*   **Texto eletrónico:** utiliza uma camada de texto interna existente, quando disponível, para extrair os dados diretamente, sem OCR.

**O que irá aprender:**
*   Como abrir a vista OCR no ecrã de validação
*   Como mudar para o modo de depuração para inspecionar os detalhes da extração OCR
*   Como comparar os resultados extraídos com o documento original
*   Como ativar o texto eletrónico para um fornecedor específico (Use E-text if available)
*   Como o DocBits usa primeiro o texto eletrónico e recorre ao OCR quando não existe uma camada de texto
*   As principais configurações OCR: qualidade mínima e comportamento quando a qualidade é demasiado baixa
*   Ativar o texto eletrónico global para todos os fornecedores, quando disponível
*   Ativar o DESKEW para endireitar automaticamente digitalizações inclinadas
*   Escolher a versão OCR mais adequada aos seus documentos
*   Forçar o OCR para extrair tabelas, mesmo quando existe texto eletrónico
*   **Opções de extração de cabeçalho:**
    *   Extração por regras predefinidas
    *   Extração por IA (deteção automática)
    *   Ordem de execução quando ambas estão ativas: regras → IA
    *   Recomendação: manter ambas ativas para obter a melhor precisão

## Como aceder às configurações OCR

Para aceder às configurações OCR:

*   Abra: **Configurações** → **Processamento de documentos** → **Configurações OCR**

<figure><img src="../../../.gitbook/assets/settings-ocr-nav-20261207-pt.png" alt="Barra lateral de Configurações com o grupo Processamento de documentos expandido e as Configurações OCR realçadas"><figcaption><p>Configurações OCR no grupo Processamento de documentos da barra lateral de Configurações.</p></figcaption></figure>

## Qualidade OCR

Nesta secção, pode ajustar o controlo deslizante para definir a qualidade mínima dos documentos para o processamento OCR. Mova-o para a esquerda para reduzir o limite ou para a direita para o aumentar.

Se um documento não atingir a qualidade definida, o DocBits oferece três opções:

* **Executar mesmo assim**\
  O documento é processado independentemente da sua qualidade. As digitalizações fracas podem então produzir valores errados.
* **Executar novamente após confirmação**\
  O **DocBits** faz uma pausa e pede que confirme se pretende continuar o processamento.
* **Apresentar erro**\
  O processamento é interrompido por completo (use com cuidado: os documentos afetados não são processados mais) e é apresentada uma mensagem de erro a indicar que o documento não atingiu a qualidade mínima exigida.

<figure><img src="../../../.gitbook/assets/ocr-quality-20261207-pt.png" alt="Qualidade OCR: limite mínimo de qualidade e opção de processamento quando o documento não atinge esse limite."><figcaption><p>Qualidade OCR: limite mínimo de qualidade e opção de processamento quando o documento não atinge esse limite.</p></figcaption></figure>

## Configurações gerais de OCR

<figure><img src="../../../.gitbook/assets/ocr-general-20261207-pt.png" alt="Configurações gerais de OCR com os interruptores Utilizar texto eletrónico, se disponível e Utilizar DESKEW, se disponível e a lista Versão OCR de IA"><figcaption><p>As configurações gerais de OCR: texto eletrónico, DESKEW e versão OCR de IA.</p></figcaption></figure>

* **Utilizar texto eletrónico, se disponível**\
  O texto eletrónico é o texto já incorporado em PDFs criados digitalmente ("born-digital"). Quando esta opção está ativa, o **DocBits** verifica cada página: as páginas que contêm texto incorporado usam esse texto em vez de OCR, enquanto as páginas digitalizadas ou baseadas em imagem continuam a ser lidas com OCR. Isto costuma ser mais rápido, porque o texto digital não precisa de ser reconhecido. Se o texto incorporado de um PDF for inutilizável (por exemplo, caracteres ilegíveis), o DocBits lê o documento com OCR. Esta configuração está ativa por predefinição. Desligá-la envia todas as páginas por OCR.
* **Utilizar DESKEW, se disponível**\
  Esta opção corrige automaticamente a orientação dos documentos digitalizados. Endireitar imagens inclinadas pode melhorar a precisão do OCR. Diz respeito apenas a páginas digitalizadas e pode alterar ligeiramente a forma como são lidas.
*   **Versão OCR de IA**\
    Define qual a versão do reconhecimento de texto com IA do DocBits que lê os seus documentos. Além das versões numeradas (**1\_2**, **2\_0**, **2\_1**), pode escolher **Nexus** ou **Nexus Classic**.

    * **Nexus** é a nova versão de OCR. Lê o texto tal como está impresso. Um número de documento como `D-64372` é reconhecido como um único elemento.
    * **Nexus Classic** lê os mesmos documentos, mas trata a pontuação, como os hífenes, como elementos separados, pelo que `D-64372` passa a `D - 64372`.

    **Qual devo escolher?** Utilize **Nexus** em novas configurações. Se já tem regras de extração criadas com uma versão de OCR anterior, selecione **Nexus Classic**. As suas regras existentes continuam a funcionar exatamente como antes e não precisa de as recriar.

    Também pode mudar de versão se não obtiver os resultados esperados ou enquanto analisa a qualidade do OCR. Passe o cursor sobre o ícone de ajuda junto a **Versão OCR de IA** para ver uma breve explicação na aplicação. A mudança de versão aplica-se aos documentos processados depois e pode alterar os valores que as regras de extração encontram.

<figure><img src="../../../.gitbook/assets/ocr-version-nexus-pt.png" alt="Configurações gerais de OCR com a lista da versão OCR de IA aberta: 1_2, 2_0, 2_1, Nexus e Nexus Classic"><figcaption><p>Configurações gerais de OCR com a lista da versão OCR de IA aberta: 1_2, 2_0, 2_1, Nexus e Nexus Classic</p></figcaption></figure>

## Configurações OCR para tabelas

* **Utilizar dados de IA para tabelas, se disponíveis**\
  Quando esta opção está ativa, o conteúdo das células das tabelas (colunas e montantes) é obtido do reconhecimento de texto por IA do documento, em vez do texto encontrado pela deteção de tabelas. Aplica-se aos documentos que o DocBits leu com OCR, como as digitalizações. Nos documentos cujo texto foi lido a partir de texto eletrónico incorporado, o DocBits continua a usar o texto incorporado nas tabelas. A configuração está ativa por predefinição. Se os valores das tabelas parecerem errados em digitalizações, compare o resultado com a configuração ligada e desligada em alguns documentos típicos.

<figure><img src="../../../.gitbook/assets/ocr-tables-20261207-pt.png" alt="Configurações de OCR para tabelas: opção de utilização de dados de IA quando disponíveis."><figcaption><p>Configurações de OCR para tabelas: opção de utilização de dados de IA quando disponíveis.</p></figcaption></figure>

## Configurações OCR para campos de cabeçalho

* **Utilizar extração por regras**\
  O DocBits aplica as regras de extração predefinidas para identificar os campos de cabeçalho. Desligue-a apenas se não quiser que regras treinadas decidam os valores.
* **Utilizar extração por IA**\
  O DocBits utiliza IA para detetar e extrair automaticamente os campos de cabeçalho. Desligue-a apenas se os valores de IA não devam ser usados nos campos de cabeçalho.

Se ambas as opções estiverem ativas, o DocBits executa a extração nesta ordem: **Extração por regras → Extração por IA**.

{% hint style="info" %}
Para obter os melhores resultados e um comportamento consistente, ative ambas as opções. O DocBits combina então métodos baseados em regras e em IA na extração do cabeçalho.
{% endhint %}

<figure><img src="../../../.gitbook/assets/ocr-header-20261207-pt.png" alt="Configurações de OCR para campos de cabeçalho: extração por regras e por IA, com a ordem de execução indicada."><figcaption><p>Configurações de OCR para campos de cabeçalho: extração por regras e por IA, com a ordem de execução indicada.</p></figcaption></figure>

**Guias relacionados** · [Processamento de Documentos](README.md)
