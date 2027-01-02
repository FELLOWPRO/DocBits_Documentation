# Modelos

Um modelo descreve **o que** é verificado: qual página abre, o que é clicado ou preenchido e o que deve estar
visível ou ser verdadeiro no final. Ele não contém dados da sua organização. Os valores que diferem por organização ou por
execução, como o ID de um documento, são declarados como **parâmetros** e preenchidos por uma [entrada](inputs.md).

Abra **Configurações → Testing**, aba **Modelos**.

<figure><img src="../../../../.gitbook/assets/testing-04-templates-list-pt.png" alt="Aba Modelos: grupos, colunas e ações da linha"><figcaption><p>Aba Modelos: grupos, colunas e ações da linha.</p></figcaption></figure>

## Ler a lista

Os modelos são agrupados por categoria (por exemplo **Testes de fumaça**, **Validação**, **Documentos**, **Exportação**).
Selecione o nome de um grupo para recolhê-lo; um selo vermelho no grupo conta os modelos cuja última execução falhou.
**Pesquisar modelos** filtra pelo nome.

| Coluna | Significado |
|---|---|
| **Nome** | O nome do modelo e, abaixo dele, o seu ID. |
| **Executado por** | **Executor**: é executado na aba do seu navegador a partir desta página. **Playwright**: uma verificação executada pela sua automação de testes; ela pode ser documentada aqui, mas não iniciada a partir desta página. |
| **Parâmetros** | Os valores que uma entrada deve fornecer. *nenhum* significa que o modelo é executado como está. |
| **Versão** | As versões salvas nunca mudam. Uma alteração é salva como uma nova versão. |
| **Tipo** | **integrado** (ícone de cadeado): faz parte do conjunto padrão, igual para todas as organizações, somente leitura. **personalizado**: o modelo próprio da sua organização. **grava**: o modelo altera dados (por exemplo, carrega um documento) e precisa de uma confirmação antes de iniciar. |

Ações da linha:

| Ação | O que ela faz |
|---|---|
| Ícone de download (**Exportar como JSON**) | Baixa a definição do modelo como um arquivo JSON, por exemplo para guardá-la ou para importá-la em outra organização. |
| **Editar uma cópia** (integrado) / **Editar** (personalizado) | Abre o editor de modelos com uma cópia que você pode alterar e salvar como seu próprio modelo. |
| **Criar entrada** | Abre a aba [Entradas](inputs.md) com uma nova entrada para este modelo. Os testes são iniciados lá, não aqui. |
| Ícone de lixeira (**Excluir modelo**) | Somente nos seus próprios modelos. Veja *Excluir o seu próprio modelo* abaixo. |

<figure><img src="../../../../.gitbook/assets/testing-05-own-templates-pt.png" alt="Uma linha de modelo padrão e uma linha de modelo próprio com suas ações"><figcaption><p>Uma linha de modelo padrão e uma linha de modelo próprio com suas ações.</p></figcaption></figure>

## Criar o seu próprio modelo

Você precisa do seu próprio modelo quando nenhum modelo padrão verifica o que você precisa, ou quando quer uma cópia alterada de um modelo padrão.

**Começar a partir de um modelo padrão:** selecione **Editar uma cópia** na linha dele. **Começar do zero:** selecione **Novo modelo**.

No editor de modelos:

1. Informe um **Nome do modelo** e, opcionalmente, para que o modelo serve.
2. Selecione **+ Adicionar etapa** e escolha um bloco, por exemplo **Abrir página**, **Clique**, **Preencha**, **Selecione**,
   **Aguarde**, **Verifique o texto**, **Verifique o campo** ou **Verificar status**. Os **Blocos prontos** adicionam uma sequência comum de uma só vez, por exemplo
   **Carregar um documento** ou **Carregar documento e aguardar o processamento**. Veja [Etapas e blocos prontos](steps-and-blocks.md)
   para os grupos de etapas, as configurações **Avançado** e as etapas de limpeza.
3. Para cada valor que difere por organização ou por execução, use o botão de parâmetro ao lado do valor. O valor
   se torna um parâmetro em **Entradas · mudam a cada execução**, com um tipo (**Texto**, **Número**, **Sim/Não**,
   **Arquivo de teste do servidor**), um valor padrão e **Obrigatório** se precisar ser preenchido.
4. Selecione **Salvar**. Para testar o rascunho uma vez sem salvar, selecione **Executar uma vez**.

Para escolher o elemento de uma etapa apontando para ele no aplicativo, use **Escolher no aplicativo**
([Escolher um elemento no aplicativo](pick-in-app.md)).

As etapas que alteram dados (por exemplo, carregar um documento) são marcadas com **grava dados**. Um modelo com essas etapas
pede uma confirmação sempre que é iniciado.

<figure><img src="../../../../.gitbook/assets/testing-07-composer-pt.png" alt="Editor de modelos com duas etapas e um parâmetro"><figcaption><p>Editor de modelos com duas etapas e um parâmetro.</p></figcaption></figure>

Se alguém salvou a mesma versão deste modelo nesse meio tempo (por exemplo, em outra aba), o DocBits mantém o seu
rascunho e oferece **Salvar como a próxima versão disponível** ou **Recarregue a versão mais recente**.

## Criar um teste de regressão de extração

Depois de uma atualização, o DocBits ainda identifica os mesmos números de fatura e valores? Com um teste de regressão, você compara os dados extraídos com os valores esperados. Na aba **Modelos**, clique em **Nova regressão de extração**, ao lado de **Novo modelo**.

<figure><img src="../../../../.gitbook/assets/testing-regression-entry-0102-pt.png" alt="Botões Importar JSON, Novo modelo e Nova regressão de extração na aba Modelos" width="584"><figcaption><p>Clique em Nova regressão de extração à direita de Novo modelo.</p></figcaption></figure>

{% hint style="warning" %}
Execute o teste em um ambiente ou em uma organização de teste. A cada execução, o DocBits envia os arquivos como novos documentos. Isso inicia a extração, as regras de validação e os fluxos de trabalho. Dependendo da configuração, o sistema também pode exportar dados e enviar notificações. O teste pode consumir parte da sua cota.
{% endhint %}

<figure><img src="../../../../.gitbook/assets/testing-regression-wizard-0102-pt.png" alt="Assistente de regressão de extração com a etapa Arquivos e campos e o aviso sobre o ambiente de teste"><figcaption><p>Comece pelos arquivos de teste e pelos campos que você quer comparar.</p></figcaption></figure>

1. **Arquivos e campos**. Selecione até 50 arquivos de teste da sua organização. Para adicionar outros, clique em **Enviar arquivos de teste**. Escolha o tipo de documento e até 20 campos por modelo. Você também pode inserir o nome técnico do campo.
2. **Valores esperados**. Cada linha corresponde a um arquivo e cada coluna a um campo. Insira os valores como faria na validação ou copie os dados de um documento já validado da sua organização. Se deixar uma célula vazia, o DocBits verificará apenas se o campo contém um valor. Quando não há ambiguidade, o DocBits reconhece números e datas em formatos diferentes. Por exemplo, 1.234,50 equivale a 1234.50 e 31.01.2026 equivale a 2026-01-31.
3. **Nome e salvamento**. Dê um nome ao modelo e salve-o. Se houver arquivos ou campos demais, o assistente dividirá o teste em vários modelos numerados e salvará todos de uma vez.

Execute o modelo salvo como de costume. Após o processamento, o DocBits verifica todos os campos selecionados, mesmo que encontre uma divergência. Em seguida, exclui os documentos de teste sem divergências. Você pode abrir os demais pela tabela de divergências. Consulte os resultados em [Registros e histórico](logs.md).

## Importar um modelo a partir de JSON

1. Selecione **Importar JSON**.
2. Selecione **Carregar arquivo JSON** ou cole a definição em **Cole a definição do teste (JSON)**.
3. Selecione **Validar**. O DocBits verifica a definição no navegador e no servidor e lista os problemas encontrados.
4. Selecione **Salvar como modelo** para adicioná-lo aos seus modelos, ou **Executar uma vez** para testá-lo sem salvar.

<figure><img src="../../../../.gitbook/assets/testing-06-import-dialog-pt.png" alt="Caixa de diálogo Importar um teste com uma definição validada"><figcaption><p>Caixa de diálogo Importar um teste com uma definição validada.</p></figcaption></figure>

O formato é descrito em [Para desenvolvedores](for-developers.md).

## Excluir o seu próprio modelo

1. Na linha do seu próprio modelo, selecione o ícone de lixeira (**Excluir modelo**).
2. Leia a confirmação **Excluir modelo?** e selecione **Excluir**.

O modelo e **todas as suas versões** são removidos. As entradas salvas e os registros anteriores permanecem, de modo que o histórico continue legível.
As entradas que apontavam para o modelo continuam na lista; edite-as ou exclua-as. Mais tarde, você pode salvar novamente um modelo com o mesmo
ID. Os modelos integrados e padrão não podem ser excluídos.

<figure><img src="../../../../.gitbook/assets/testing-08-delete-dialog-pt.png" alt="Confirmação de Excluir modelo"><figcaption><p>Confirmação de Excluir modelo.</p></figcaption></figure>

**Que modelo uso no teste?** · [Execução de testes](../../../../practice/50-cases.md#set-8)
