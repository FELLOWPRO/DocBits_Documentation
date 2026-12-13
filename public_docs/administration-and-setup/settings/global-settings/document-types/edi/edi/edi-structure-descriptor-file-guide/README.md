# Guia do arquivo Structure Descriptor de EDI

## 1. Visão geral

O **Structure Descriptor File** é um arquivo **JSON** que define como segmentos EDI repetidos (por exemplo, `N1`–`N4`) são agrupados em uma saída estruturada. Ele é a primeira etapa do processamento de EDI:

* **Interpretação precisa** de segmentos relacionados como unidades únicas.
* **Saída consistente** para a [Transformation](../edi-transformation-file-guide.md) e os sistemas downstream.

_Para um exemplo completo com os detalhes dos segmentos, consulte_ [_Structure Descriptor Example_](edi-structure-descriptor.md)_._

## 2. Acesso e edição básica

#### **Acessando o arquivo**

1. Acesse **Configurações → Processamento de documentos → Tipos de documentos** e abra **E-Doc** para o tipo de documento que você deseja configurar (por exemplo, _Pedido de compra_). Normalmente, os administradores mantêm esses arquivos.

    <figure><img src="../../../../../../../.gitbook/assets/dbdc-139-edi-sd-list-en.png" alt="Visualização antiga da página E-Doc com o formato EDI expandido e a linha JSON STRUCTURE DESCRIPTOR listada acima de TRANSFORMATION, PREVIEW e EXTRACTION PATHS"><figcaption><em>Imagem · inglês</em> — Abra o E-Doc do seu tipo de documento; o formato EDI lista seus arquivos de configuração.</figcaption></figure>

2. Expanda o formato **EDI**. Suas etapas são exibidas como cartões de pipeline, e o Structure Descriptor é listado com os outros atributos do formato.
3. Selecione o **Structure Descriptor** (tipo JSON) para abri-lo.

#### **Gerenciamento de rascunhos**

A lista suspensa **Versão** no cabeçalho mostra as versões do arquivo. A versão marcada como **Ativo** é a que o DocBits utiliza.

* **Criar um rascunho**: clique em **Editar** (ou no lápis ✏️ da lista suspensa) para começar a editar. O arquivo ativo não pode ser editado diretamente.
* **Excluir rascunhos**: use o ícone de lixeira 🗑️ para remover os rascunhos inativos que não estão em uso.
* **Ativar alterações**: clique no ícone de confirmação ✅ em um rascunho para aprovar e publicar suas alterações.
  * <mark style="color:red;">**Nota**</mark>: ao ativar uma nova versão, a anterior é **desativada automaticamente**.
* **Salvar** fica desativado enquanto o JSON for inválido.

<figure><img src="../../../../../../../.gitbook/assets/dbdc-139-edi-sd-detail-en.png" alt="Visualização antiga do editor JSON do Structure Descriptor, com a lista de versões à esquerda mostrando a versão 1 marcada como Ativo e um ícone de lápis para criar um rascunho"><figcaption><em>Imagem · inglês</em> — O arquivo Structure Descriptor com sua lista de versões; o ícone de lápis cria um rascunho que você pode editar.</figcaption></figure>

## 3. Testar com um documento de exemplo (saída interpretada)

O seletor **Documento de exemplo** e **Executar todas as etapas** permitem testar como um arquivo EDI enviado é interpretado com o Structure Descriptor exibido no momento, antes de ativar qualquer alteração.

#### Uso

* Envie um arquivo EDI pelo fluxo de upload padrão.
* Abra o arquivo **Structure Descriptor** conforme descrito acima.
* Em **Documento de exemplo**, escolha o arquivo enviado na lista dos documentos mais recentes ou cole o ID ou a URL dele.

    <div align="left"><figure><img src="../../../../../../../.gitbook/assets/dbdc-139-edi-sd-preview-en.png" alt="Visualização antiga da página do Structure Descriptor com o painel de teste aberto, mostrando o campo de entrada Document Id e o botão Test" width="560"><figcaption><em>Imagem · inglês</em> — O painel de teste na visualização antiga; hoje você escolhe um Documento de exemplo e clica em Executar todas as etapas.</figcaption></figure></div>

* Clique em **Executar todas as etapas**.
* A **saída estruturada** resultante é exibida ao lado do editor.

Isso é especialmente útil para depurar mapeamentos e validar agrupamentos estruturais em tempo real. É necessário um documento EDI representativo do seu próprio formato; o resultado exibido depende do arquivo enviado.

## 4. Passo a passo em vídeo

Um guia em vídeo para este tipo de arquivo está disponível na [página de vídeos.](../edi-videos.md)\
Use-o para acompanhar a configuração, a edição e a visualização.

**Risco:** ativar um rascunho substitui imediatamente a versão ativa para novos documentos EDI. Valide as alterações em um rascunho com **Executar todas as etapas** antes de ativar.
