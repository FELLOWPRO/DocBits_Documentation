# Gestor de Layouts

<figure><img src="../../../../../.gitbook/assets/layout-manager-overview-en.png" alt="Layouts and Selection Rules for the Invoice document type: the Layouts and Selection rules tabs with their counts, the Document Type chip, the Field Validation, Approval, Reject and Review screen tabs, the layout cards with their Custom badge and Edit, Clone and Delete actions, and the New layout button"><figcaption>O Layout Manager do tipo de documento Invoice.</figcaption></figure>

O **Layout Manager** determina o aspeto de um tipo de documento para as pessoas que validam, aprovam, rejeitam e revêem documentos: que campos e grupos aparecem no ecrã, em que ordem e como se comporta cada campo. Cada tipo de documento tem os seus próprios layouts.

A página abre como **Layouts & Selection Rules**: os layouts são disposições de campos reutilizáveis, independentes da origem do documento, e as regras determinam o layout que cada documento recebe.

#### Ecrãs e tipos de layout

Validação, aprovação, rejeição e revisão são ecrãs separados, e cada um deles tem os seus próprios layouts, as suas próprias regras e o seu próprio layout predefinido — uma regra de aprovação nunca altera o ecrã de validação. Mude de ecrã com os separadores **Field Validation**, **Approval**, **Reject** e **Review**.

#### Cartões de layout

No separador **Layouts**, cada layout do ecrã selecionado é um cartão. Um cartão mostra o nome do layout, se pertence à sua organização (**Custom**) ou se é o **System default**, quando foi editado pela última vez e se alguma regra de seleção o tem por destino. **Edit** abre o layout no Layout Builder, **Clone** copia-o com um nome à sua escolha e **Delete** remove-o — o layout predefinido do sistema só pode ser visualizado, não alterado nem eliminado. **New layout** pede um nome e abre o Layout Builder no novo layout vazio. O filtro acima dos cartões alterna entre os layouts **All**, **My layouts** e **System**.

#### O Layout Builder

**Edit** abre o [Layout Builder](navigating-the-layout-manager.md):

* **Structure**, **Fields** e **Elements** à esquerda — o layout em forma de árvore, todos os campos do tipo de documento com um contador dos campos já colocados, e os grupos e elementos de formulário que pode arrastar para a área de edição.
* A **área de edição** ao centro mostra o layout tal como o utilizador o vê. **Main layout** e **Table** alternam entre a página e uma tabela de linhas de item, e **Document** abre o documento de exemplo ao lado.
* O painel **Properties** à direita acompanha o elemento selecionado, com as respetivas definições agrupadas em **Display**, **Behaviour**, **Values & lists** e **Automation**. Os grupos e os separadores horizontais têm também **Borders & spacing**.

**Save** no cabeçalho guarda o layout. Consulte [Guardar e aplicar alterações](save-and-apply-changes.md) para as restantes ações do cabeçalho.

#### Que layout recebe um documento

O separador **Selection rules** de cada ecrã contém as regras que escolhem o layout, e a linha **FALLBACK** é o layout predefinido utilizado quando nenhuma regra corresponde. Consulte [Regras de seleção de layout](layout-selection-rules.md).

#### Páginas relacionadas

* [Objetivo e utilização](purpose-and-use.md)
* [Navegar no Layout Builder](navigating-the-layout-manager.md)
* [Configurar propriedades de campos](configuring-field-properties.md)
* [Utilizar a pré-visualização do modelo](using-the-template-preview.md)
* [Guardar e aplicar alterações](save-and-apply-changes.md)
* [Regras de seleção de layout](layout-selection-rules.md)
* [Boas práticas](best-practices.md)
* [Resolução de problemas](troubleshooting.md)
