---
hidden: true
---

# Configurar atributos EDI

Um modelo EDI no DocBits é composto por até quatro arquivos para um formato E-Doc de um tipo de documento. Você gerencia todos eles em **Configurações → Processamento de documentos → Tipos de documentos → E-Doc**: abra o grupo do formato (por exemplo, **EDI**), e cada arquivo é exibido como um cartão com as etiquetas **Default** ou **Custom**, o seu tipo (JSON ou XSLT), a sua versão e a sua data.

<figure><img src="../../../../../../.gitbook/assets/setting-up-edi-templates-list-en-20261010.png" alt="Visualização antiga da página de configurações de E-Doc listando os quatro arquivos de modelo EDI do tipo de documento PURCHASE_ORDER: Structure Descriptor, Transformação, Pré-visualização e Caminhos de extração"><figcaption><p>Os arquivos de modelo EDI de um tipo de documento na página de configurações de E-Doc.</p></figcaption></figure>

Clique em um cartão para abrir o seu editor. A página de detalhes mostra uma lista suspensa **Versão** no cabeçalho (a versão em uso é marcada como **Ativo**), o seletor **Documento de exemplo**, **Executar todas as etapas**, o editor e **Salvar**. Na visualização de código, você pode reindentar o código com **Formatar**. Editar um arquivo padrão (Default) cria primeiro a cópia própria da sua organização como rascunho; ative uma versão na lista suspensa de versões para colocá-la em produção.

| Arquivo | Tipo | Finalidade | Detalhes |
| :--- | :--- | :--- | :--- |
| Structure Descriptor | JSON | Agrupa segmentos EDI repetidos; o DocBits cria então um XML intermediário. | [Guia](edi-structure-descriptor-file-guide/README.md) |
| Transformação | XSLT | Mapeia o XML intermediário para o XML estruturado que o DocBits usa. Não é uma operação direta de JSON para XML. | [Guia](edi-transformation-file-guide.md) |
| Caminhos de extração | JSON | Expressões XPath que mapeiam o XML resultante para campos e colunas de tabela do DocBits. | [Guia](edi-extraction-paths-file-guide.md) |
| Pré-visualização | XSLT | Exibição legível do documento; configurada separadamente. | [Guia](edi-preview-file-guide.md) |

<figure><img src="../../../../../../.gitbook/assets/setting-up-edi-templates-transformation-en-20261010.png" alt="O editor do modelo de Transformação para o formato EDI do tipo de documento PURCHASE_ORDER, mostrando a lista de versões com um selo Ativo, o editor de código XSLT e os botões Formatar e Salvar."><figcaption><p>O editor de Transformação (XSLT) com a lista de versões à esquerda.</p></figcaption></figure>

<figure><img src="../../../../../../.gitbook/assets/setting-up-edi-templates-extraction-paths-en-20261010.png" alt="O editor do modelo de Caminhos de extração para o formato EDI do tipo de documento PURCHASE_ORDER, mostrando o arquivo JSON com os caminhos de extração de campos e tabelas."><figcaption><p>O editor de Caminhos de extração (JSON) com os caminhos de campos e tabelas.</p></figcaption></figure>

## Teste antes de ativar

Abra o modelo que deseja verificar, escolha um **Documento de exemplo** e clique em **Executar todas as etapas**. O resultado mostra a saída da versão selecionada para que você possa verificá-la com uma mensagem representativa. Teste campos, linhas e valores com exemplos reais e valide um rascunho antes da ativação. Consulte a [visão geral das configurações de EDI](README.md) para ver o quadro completo.
