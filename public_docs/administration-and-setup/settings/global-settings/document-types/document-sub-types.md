# Subtipos de documentos

Os subtipos de documentos são versões especializadas de um tipo de documento. Sob o tipo de documento principal **Fatura**, por exemplo, pode haver subtipos como *Fatura padrão*, *Fatura pró-forma* e *Fatura de crédito*, cada um com requisitos de dados ou regras de processamento ligeiramente diferentes.

## Por que os subtipos são úteis

* **Requisitos de processamento específicos** — diferentes variações do mesmo tipo de documento muitas vezes precisam de campos, fluxos de aprovação ou regras de validação diferentes.
* **Personalização organizacional** — os subtipos permitem adaptar o processamento de documentos aos seus próprios processos, em vez de depender de uma configuração genérica.
* **Estruturação clara** — os usuários podem alternar entre as variações de um tipo de documento e ver apenas as informações que pertencem àquela em que estão trabalhando.
* **Consistência e precisão** — subtipos padronizados capturam as mesmas informações na mesma estrutura para todos os documentos dessa variação.
* **Processamento eficiente** — modelos e workflows pré-construídos para um subtipo reduzem o esforço manual e os erros.

## Abrir os subtipos de um tipo de documento

1. Acesse **Configurações → Processamento de documentos → Tipos de documentos**.
2. No cartão do tipo de documento, selecione **Subtipos de documentos**.

<figure><img src="../../../../.gitbook/assets/document-types-list-en.png" alt="Página de configurações de Tipos de documentos com o cartão Fatura e sua linha de ações contendo Layouts, Campos, Tabelas, Regras de Validação, Regras de Transformação, Roteiros, Treinamento de modelo, E-Doc, Subtipos de documentos e Registros"><figcaption><em>Imagem · inglês</em> — Subtipos de documentos é uma das ações de cada cartão de tipo de documento.</figcaption></figure>

A página lista os subtipos desse tipo de documento com o seu **Nome** e as **Ações** disponíveis para cada um.

<figure><img src="../../../../.gitbook/assets/subtypes-list-20261207-pt.png" alt="A página Subtipos de documentos do tipo Fatura com o botão Novo e as colunas Nome e Ações; a lista está vazia"><figcaption><p>Os subtipos do tipo de documento selecionado; um tipo de documento sem subtipos mostra uma lista vazia.</p></figcaption></figure>

## Ações em um subtipo

Cada linha oferece as seguintes ações:

* **Campos** — configure quais campos de dados pertencem ao subtipo e como são gerenciados.
* **Construtor de layout** — abra o layout deste subtipo e altere a forma como os campos são organizados.
* **Roteiros** — anexe ou edite os scripts executados quando um documento deste subtipo é processado.
* **Cópia** — duplique o subtipo como ponto de partida para um novo.
* **Editar** — altere o **Título** do subtipo. O **Nome** é exibido, mas não pode ser alterado.
* **Excluir** — remova o subtipo quando ele não for mais necessário.

## Adicionar um subtipo

Crie um subtipo somente quando a variação precisar de campos, layout ou scripts próprios. Se as diferenças forem pequenas, um único tipo de documento é mais simples de manter. Use nomes claros e consistentes para que outros administradores consigam distinguir os subtipos.

1. Selecione **Novo** acima da tabela.
2. Informe um **Nome**. Ele pode conter letras, dígitos, hifens e sublinhados, e o DocBits o armazena em maiúsculas. Ele deve ser único dentro do tipo de documento e não pode ser alterado depois.
3. Informe um **Título** para o subtipo. Os dois campos são obrigatórios.
4. Selecione **Salvar** para criar o subtipo, ou **Cancelar** para sair sem criá-lo.

<figure><img src="../../../../.gitbook/assets/subtypes-create-dialog-20261207-pt.png" alt="A caixa de diálogo Criar novo subtipo de documento com os campos Nome e Título, uma dica sobre os caracteres permitidos e os botões Cancelar e Salvar"><figcaption><p>Um novo subtipo é criado na caixa de diálogo Criar novo subtipo de documento.</p></figcaption></figure>

Depois de salvar, o novo subtipo aparece na lista. Seus campos, layout e scripts não são definidos na caixa de diálogo **Novo**; abra o menu **Ações** da linha e siga [Configurar subtipos](configure-subtypes.md). Para copiar ou excluir um subtipo, consulte [Usando ações](using-actions.md).
