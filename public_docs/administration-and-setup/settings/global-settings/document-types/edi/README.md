# Documentos eletrónicos e configuração de EDI

Documentos eletrónicos como XRechnung, ZUGFeRD/Factur-X, CFDI ou FatturaPA chegam como XML ou como PDF híbrido. O DocBits lê o ficheiro, extrai os dados da fatura e gera um PDF legível. As definições de **E-Doc** contêm as regras de cada formato que a sua organização utiliza.

**Quando precisa desta página?** Na maioria dos casos, as regras predefinidas são suficientes e não tem de alterar nada. Abra a administração de E-Doc quando um campo for lido do local errado, quando um tipo de documento como a nota de crédito não for reconhecido ou quando o seu cliente precisar de uma alteração de esquema no PDF legível. Alterar regras é uma tarefa para administradores que conhecem o formato XML em causa. As páginas de E-Doc mostram Novo, Repor tudo para o padrão e Eliminar apenas aos administradores; as restantes ações são visíveis para todos os utilizadores que podem abrir a página, por isso restrinja o acesso à página às pessoas que devem alterar regras.

{% hint style="warning" %}
**Efeito nos documentos em produção:** a versão ativa de uma regra aplica-se a todos os novos documentos eletrónicos desse formato na sua organização. Teste primeiro as alterações num rascunho com um documento de exemplo e só ative o rascunho quando o resultado estiver correto. Os documentos já processados não são alterados pela ativação de uma nova versão.
{% endhint %}

## Abrir a administração de E-Doc

1. Abra **Definições → Processamento de documentos → Tipos de documento**.
2. Selecione o tipo de documento, por exemplo **Fatura**, e abra **E-Doc** no rodapé do respetivo cartão. A ligação só aparece nos tipos de documento que suportam documentos eletrónicos.

Os formatos estão agrupados por país. Cada país mostra a sua bandeira, o seu nome e quantos formatos contém.

<figure><img src="../../../../../.gitbook/assets/edoc-format-list-pt.png" alt="A administração de E-Doc com os formatos agrupados por país, cada país com bandeira, nome e número de formatos"><figcaption><p>Os formatos estão agrupados por país e fechados no início.</p></figcaption></figure>

Selecione um país para abrir os seus formatos. Dentro de um país, a versão mais recente vem primeiro. Formatos combinados como Factur-X / ZUGFeRD ficam sob a Alemanha. O campo de pesquisa procura simultaneamente nomes de formatos e de países; o DocBits memoriza a sua pesquisa por utilizador e tipo de documento.

<figure><img src="../../../../../.gitbook/assets/edoc-country-germany-pt.png" alt="A Alemanha aberta na administração de E-Doc, com os formatos alemães e o seu número de passos"><figcaption><p>Abra um país para ver os seus formatos.</p></figcaption></figure>

## Formatos e os seus passos

Cada formato mostra os seus passos como três cartões ligados por setas, pela ordem em que o DocBits os executa:

| Passo | O que faz |
| --- | --- |
| **Transformação** | Mapeia o XML recebido para o XML do DocBits. |
| **Caminhos de extração** | Define os valores que o DocBits retira do XML transformado. |
| **Pré-visualização** | Define o esquema do PDF legível que o DocBits gera. |

Os outros atributos do formato, por exemplo o descritor de estrutura (Structure Descriptor) dos formatos EDI, estão listados sob os cartões. Cada cartão mostra se o passo é **Predefinido** ou **Personalizado**, o seu tipo (XSLT ou JSON), o número da versão e a data. Um país e um formato mostram um selo **personalizado** com o número de passos personalizados que contêm.

<figure><img src="../../../../../.gitbook/assets/edoc-format-pipeline-pt.png" alt="Um formato expandido na administração de E-Doc com os cartões Transformação, Caminhos de extração e Pré-visualização ligados por setas"><figcaption><p>Os três passos de um formato: Transformação, Caminhos de extração e Pré-visualização.</p></figcaption></figure>

Selecione um cartão para abrir esse passo. O menu de três pontos de um cartão oferece estas ações:

| Ação | Quando | O que faz |
| --- | --- | --- |
| **Personalizar** | Passo predefinido | Cria a cópia própria da sua organização (versão 1 do seu passo personalizado) e abre-a. O passo predefinido permanece inalterado. |
| **Editar** | Passo personalizado | Abre o passo. |
| **Repor o padrão** | Passo personalizado | Remove o seu passo personalizado com **todas as suas versões**, para que volte a aplicar-se o passo predefinido. Não pode ser anulado. |
| **Eliminar** | Vista de administrador | Elimina o passo personalizado com todas as suas versões. Um passo predefinido não pode ser eliminado. Não pode ser anulado. |

<figure><img src="../../../../../.gitbook/assets/edoc-card-menu-20261207-pt.png" alt="Menu de três pontos do cartão Transformação do formato EDI com a ação Personalizar"><figcaption><p>O menu de três pontos de um passo predefinido oferece <strong>Personalizar</strong>.</p></figcaption></figure>

Acima dos cartões, **Novo** adiciona um atributo adicional ao formato e **Repor tudo para o padrão** (mostrado apenas quando existem passos personalizados) remove todos os passos personalizados do formato com todas as suas versões. A interface mostra **Novo**, **Repor tudo para o padrão** e **Eliminar** apenas aos administradores.

## Editar um passo

A página de detalhe tem a mesma estrutura para os três passos:

* O cabeçalho mostra o formato e um menu pendente com as suas versões, incluindo o estado de cada uma. A partir do menu pendente pode ativar, editar ou eliminar uma versão.
* **Construtor**, **Código** e **Fluxo** alternam entre o editor visual, a folha de estilos ou o JSON subjacente, e o resultado do pipeline.
* **Documento de exemplo** oferece os documentos mais recentes deste formato; também pode colar um ID ou um URL de documento.
* **Executar todos os passos** executa transformação, extração e pré-visualização para o documento de exemplo de uma só vez. Uma execução está limitada a 5 MB por valor e a 20 execuções por minuto para a sua organização; aguarde um momento se o DocBits indicar demasiados pedidos.
* **Guardar** (ou **Ctrl + S**) guarda um rascunho. Guardar fica desativado enquanto o XML (XSLT) ou o JSON for inválido, para que os erros sejam detetados antes de serem armazenados.
* Se sair de um passo com alterações por guardar, o DocBits pergunta se pretende cancelar, descartar ou guardar essas alterações.

<figure><img src="../../../../../.gitbook/assets/edoc-version-dropdown-20261207-pt.png" alt="Menu pendente de versões da transformação EDI aberto no cabeçalho, com v4 Ativo, v3 Aprovado e v2 Aprovado com as suas datas, marcas de seleção para ativar e lápis para editar"><figcaption><p>O menu pendente de versões mostra cada versão com o seu estado e oferece ativar e editar.</p></figcaption></figure>

Editar uma versão ativa ou já utilizada não a altera: o DocBits cria uma cópia de rascunho e abre essa. Um rascunho não utilizado é editado diretamente. Um passo predefinido nunca é alterado: a primeira edição cria a cópia própria da sua organização. Um passo escrito à mão ainda não é um modelo do construtor: o separador **Construtor** di-lo e oferece **Criar nova versão e converter**, e o separador **Código** mostra a mesma oferta num aviso (**Converter em modelo do construtor**). A conversão cria uma nova versão e o original continua disponível.

<figure><img src="../../../../../.gitbook/assets/edoc-convert-to-builder-20261207-pt.png" alt="Separador Construtor do passo Pré-visualização do formato EDI com a mensagem Este passo ainda não é um modelo do construtor e os botões Mostrar código e Criar nova versão e converter"><figcaption><p>Um passo escrito à mão oferece a conversão para um modelo do construtor.</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/edoc-transformation-detail-pt.png" alt="A página de detalhe de uma transformação com o menu pendente de versões, os separadores Construtor, Código e Fluxo, o seletor de documento de exemplo e a folha de estilos no editor de código"><figcaption><p>A página de detalhe: menu pendente de versões no cabeçalho, separadores Construtor, Código e Fluxo, documento de exemplo e o próprio passo.</p></figcaption></figure>

### Transformação

O **Construtor** mostra o XML de origem à esquerda, o mapeamento ao centro e o XML resultante à direita. Selecione um elemento na árvore de origem e arraste-o para um campo, ou adicione um valor de texto fixo.

Um campo pode ser construído a partir de várias partes, e cada parte pode ter uma condição: **existe**, **falta**, **igual a**, **diferente de** ou uma expressão XPath livre, combinadas com **todos** ou **qualquer**. Os três painéis podem ser redimensionados, e a área de resultado tem uma lista **Campos** e a vista **XML**.

<figure><img src="../../../../../.gitbook/assets/edoc-transformation-builder-20261207-pt.png" alt="Separador Construtor da transformação EDI com a árvore do XML de origem à esquerda, o mapeamento com condições ao centro e o resultado com as vistas Campos e XML à direita; ainda sem documento de exemplo"><figcaption><p>O construtor da transformação: XML de origem, mapeamento com condições e resultado.</p></figcaption></figure>

### Caminhos de extração

O construtor de caminhos de extração mostra o XML do DocBits à esquerda, os campos ao centro e o caminho que cada campo utiliza à direita. Selecione um campo e defina o seu caminho; as entradas existentes, incluindo entradas planas antigas, continuam a funcionar.

<figure><img src="../../../../../.gitbook/assets/edoc-extraction-paths-builder-pt.png" alt="O construtor de caminhos de extração com a árvore XML do DocBits à esquerda, a lista de campos ao centro e o XPath de cada campo à direita"><figcaption><p>O construtor de caminhos de extração: XML do DocBits, campos e os seus caminhos.</p></figcaption></figure>

### Pré-visualização

O construtor de pré-visualização organiza o PDF com blocos de arrastar e largar e mostra o resultado ao lado. Tamanho da página, margens, tamanho da letra, cores e espaçamento dos blocos são definidos para todo o documento e aplicam-se a cada bloco.

### Fluxo

O **Fluxo** mostra todo o pipeline para o documento de exemplo escolhido: o que a transformação produziu, os valores que os caminhos de extração encontraram e como a pré-visualização os apresenta. Use-o para verificar uma alteração de ponta a ponta sem sair da página.

<figure><img src="../../../../../.gitbook/assets/edoc-flow-tab-20261207-pt.png" alt="Separador Fluxo da transformação EDI com o pipeline XML de origem, Transformação, XML do DocBits, Caminhos de extração com Campos e tabelas, e Pré-visualização com Documento de pré-visualização; a área de detalhes pede primeiro um documento de exemplo"><figcaption><p>O separador Fluxo mostra todo o pipeline. Escolha um documento de exemplo para ver os dados em cada etapa.</p></figcaption></figure>

## Regras efetivas e ativação

A sua organização pode ter uma versão própria de uma regra, que passa a ter precedência sobre a regra predefinida desse formato. Uma versão nova ou alterada é um **rascunho** até a ativar no menu pendente de versões do cabeçalho; só a versão ativa é executada. Para voltar a uma versão personalizada anterior, ative-a novamente. Para voltar à regra padrão, utilize **Repor o padrão**, que também remove as suas versões personalizadas.

Se uma nota de crédito eletrónica aparecer como Fatura, siga o [guia de resolução de problemas de classificação](credit-note-recognized-as-invoice.md). Abrange a origem predefinida ou específica da organização, os códigos de tipo, os caminhos de extração e a ativação segura.

## Guias por país

Para cada país, os guias por país indicam as designações exatas dos formatos, a sintaxe XML, as versões e os componentes de regras disponíveis: [Formatos, versões e guias por país para eDocs](supported-electronic-documents/README.md). Os ficheiros de exemplo e as capturas de ecrã de exportação encontram-se em [Exemplos de e-faturas](e-invoice-examples/README.md).

## Páginas relacionadas

* [Definições de EDI](edi/README.md)
* [Guia do ficheiro de transformação EDI](edi/edi-transformation-file-guide.md)
* [Documentos eletrónicos suportados](supported-electronic-documents/README.md)

As capturas de ecrã desta página mostram a interface em português.
