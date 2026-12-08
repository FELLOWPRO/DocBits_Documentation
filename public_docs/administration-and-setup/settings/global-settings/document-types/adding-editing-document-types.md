# Adicionar e editar tipos de documentos

Administradores podem criar um tipo de documento personalizado ou alterar as configurações de um existente. Abra **Configurações → Processamento de documentos → Tipos de documentos** (grupo **Processamento de documentos** na barra lateral). A página separa os **Tipos de documento padrão** integrados dos **Tipos de documentos personalizados**.

<figure><img src="../../../../.gitbook/assets/document-types-overview-20261104-pt.png" alt="A página Tipos de documento: a secção Tipos de documento padrão com o cartão Fatura, que mostra os interruptores Ativar e Extraction, a engrenagem Mais Configurações e as ligações Layouts, Campos, Tabelas, Regras de Validação, Regras de Transformação, Roteiros, Treinamento de modelo, E-Doc, Subtipos de documentos e Registros; os outros cartões mostram menos ligações."><figcaption><p>Abra no cartão de um tipo de documento a configuração que pretende alterar. O cartão Fatura oferece mais ligações porque tem as regras de validação e de transformação ativas.</p></figcaption></figure>

## Criar um tipo de documento personalizado

1. Role até **Tipos de documentos personalizados** e selecione **+ Novo**. Os tipos padrão fornecidos pelo DocBits não podem ser excluídos; crie um tipo personalizado para uma nova categoria.
2. Em **Criar**, insira um **Nome** claro. Selecione **Tabela disponível** se este tipo de documento precisar de tabelas de itens de linha. Escolha **Auto** para treinamento de modelo com documentos de exemplo ou **Expressão regular** para reconhecimento baseado em padrões. A **Descrição** e a escolha entre **Auto** e **Expressão regular** apenas orientam as etapas do assistente; a descrição não é armazenada com o tipo de documento.
3. Selecione **Próximo** para criar o tipo de documento e continuar a configuração. **O Próximo salva o novo tipo neste momento**; não é apenas uma pré-visualização. Evite inserir um nome de teste em uma organização de produção.
4. Para **Auto**, carregue pelo menos **10 documentos de exemplo** antes de continuar. Para **Expressão regular**, crie pelo menos **dois padrões**. Esses requisitos vêm do fluxo de criação atual. Consulte [Treinamento de modelo](model-training/README.md) para obter detalhes do treinamento.
5. Em **Campos e grupos**, crie os grupos necessários (aba **Grupos**) e pelo menos um campo (aba **Campos**). Se **Tabela disponível** foi selecionada, continue para a etapa de tabelas (abas **Tabelas** e **Colunas**) e configure a tabela. Selecione **Terminar** quando a configuração necessária estiver concluída.
6. Ative **Ativar** no cartão do novo tipo. **Um novo tipo de documento fica inativo por padrão**; ele não processa nenhum documento até que você o ative. Se você sair do assistente antes de **Terminar**, o tipo já salvo permanece na lista em um estado incompleto e inativo.

### Regras de nomenclatura

* O nome é obrigatório e pode conter letras, dígitos, espaços, hifens e sublinhados.
* O DocBits converte os espaços em sublinhados e o nome em maiúsculas; o **Título** permanece como você o digitou.
* O nome deve ser único e não pode coincidir com um tipo de documento padrão (por exemplo, Confirmação de pedido) nem com um dos seus próprios tipos.
* O nome não pode ser alterado depois da criação. Para usar outro nome, crie um novo tipo.

<figure><img src="../../../../.gitbook/assets/dbdc180-custom-new-pt.png" alt="Seção Tipos de documentos personalizados com o botão Novo"><figcaption><p>O botão Novo inicia o assistente de tipo de documento personalizado.</p></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/doctypes-create-wizard-20261207-pt.png" alt="A página Criar novo tipo de documento com as etapas Criar, Carregar e Campos e grupos, os campos Nome e Descrição, a caixa Tabela disponível, os botões Auto e Expressão regular e Próximo"><figcaption><p>A primeira etapa do assistente. Escolha Auto ou Expressão regular e selecione Próximo, o que salva o novo tipo.</p></figcaption></figure>

## Editar um tipo de documento existente

Encontre o cartão do tipo em **Tipos de documento padrão** ou **Tipos de documentos personalizados**. Os controles de cada cartão têm funções diferentes:

| Controle | O que faz |
| --- | --- |
| **Ativar** | Ativa ou desativa o processamento deste tipo de documento. Verifique o estado atual antes de alterá-lo. |
| **Extração** | Alterna entre os modos de extração **Flex** e **Fix**; não ativa nem desativa o tipo de documento. Passe o cursor sobre a chave para ver o modo atual. Pode ser alterada apenas para tipos de documentos personalizados; para os tipos padrão, o DocBits rejeita a alteração com uma mensagem de erro. |
| **Configurações** (engrenagem) | Abre **Mais Configurações** para esse tipo de documento. |
| **Layouts** | Abre o layout de validação. Consulte [Navegando no Construtor de Layout](layout-manager/navigating-the-layout-manager.md). |
| **Campos** | Abre a configuração de campos. Consulte [Adicionando e Editando Campos](fields/adding-and-editing-fields.md). |
| **Tabelas** | Abre as colunas de tabela deste tipo de documento. |
| **Regras de Validação** | Abre as [regras de validação personalizadas](custom-validation-rules.md) deste tipo de documento. Exibido quando o gerenciador de regras está disponível. |
| **Regras de Transformação** | Abre as [regras de transformação](transformation-rules/) deste tipo de documento. Exibido quando o gerenciador de regras está disponível. |
| **Roteiros** | Abre os scripts de processamento quando esse recurso está disponível. |
| **Treinamento de modelo** | Abre os dados de treinamento e as opções do modelo. |
| **E-Doc** | Abre as configurações de documentos eletrônicos quando disponíveis. Consulte [e-docs](edi/README.md). |
| **Subtipos de documentos** | Abre as configurações de subtipos; consulte [Tipos de Documentos Secundários](document-sub-types.md). |
| **Registros** | Abre os [Registros de execução de regras](rule-execution-logs.md) deste tipo de documento, uma linha por regra avaliada. Exibido quando Gerenciar Layouts, Regras de Validação Personalizadas ou Regras de Transformação está ativado. |

**Layouts**, **Campos**, **Tabelas**, **Treinamento de modelo** e **Subtipos de documentos** são sempre exibidos; os demais links dependem dos recursos habilitados da organização. Abra a seção relevante, faça a alteração desejada nela e verifique um documento de exemplo na visualização de validação antes de usar o tipo atualizado no processamento normal.

## Excluir um tipo de documento personalizado

Os tipos personalizados mostram um ícone de lixeira no cartão; os tipos padrão não. Depois que você confirma **Tem certeza?** com **Excluir**, o tipo é removido junto com seus grupos de campos, campos, regras de validação de campos, tabelas e colunas de tabela. Os documentos existentes não são alterados e não há como desfazer na interface. Consulte [Tipos de documentos](README.md#excluir-um-tipo-de-documento-personalizado).
