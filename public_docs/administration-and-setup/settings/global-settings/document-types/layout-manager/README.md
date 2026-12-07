# Gestor de Layouts

<figure><img src="../../../../../.gitbook/assets/layout-manager-overview-en.png" alt="Layouts and Selection Rules do tipo de documento Invoice: os separadores Layouts e Selection rules, o chip Document Type, os separadores de ecrã Field Validation, Approval, Reject e Review, os cartões de layout com o selo Custom e as ações Edit, Clone e Delete, e o botão New layout"><figcaption>O Layout Manager do tipo de documento Invoice (captura de ecrã com a interface em inglês).</figcaption></figure>

O **Layout Manager** determina o aspeto de um tipo de documento para as pessoas que validam, aprovam, rejeitam e revêem documentos: que campos e grupos aparecem no ecrã, em que ordem e como se comporta cada campo. Cada tipo de documento tem os seus próprios layouts.

O link **Layouts** no cartão do tipo de documento abre sempre esta página, **Layouts & Selection Rules**. Os layouts são disposições de campos reutilizáveis, independentes da origem do documento, e as [regras de seleção](layout-selection-rules.md) determinam o layout que cada documento recebe. Se **Manage Layouts** estiver desligado para o tipo de documento, a página gere apenas os layouts, que abrem no construtor baseado na origem descrito em [Origin Layouts](../../../../setup/document-types/origin-layouts.md).

#### Ecrãs e tipos de layout

Validação, aprovação, rejeição e revisão são ecrãs separados, e cada um deles tem os seus próprios layouts, as suas próprias regras e o seu próprio layout predefinido — uma regra de aprovação nunca altera o ecrã de validação. Mude de ecrã com os separadores **Field Validation**, **Approval**, **Reject** e **Review**.

#### Cartões de layout

No separador **Layouts**, cada layout do ecrã selecionado é um cartão. Um cartão mostra o nome do layout, se pertence à sua organização (**Custom**) ou se é o **System default**, quando foi editado pela última vez e se alguma regra de seleção o tem por destino (**Not targeted by rules** ou **Target of n rules**). **Edit** abre o layout no Layout Builder. **Clone** copia-o com um nome à sua escolha; o nome sugerido é o nome do layout seguido de **(Clone)**, e um nome já existente recebe um número, por exemplo **(2)**. **Delete** remove um layout personalizado depois de confirmar; um layout para o qual uma regra de seleção ainda aponta não pode ser eliminado enquanto não alterar ou remover a regra. O layout predefinido do sistema só pode ser visualizado (**View** em vez de **Edit**) e clonado, não alterado nem eliminado. **New layout** pede um nome e abre o Layout Builder no novo layout vazio. Quando só é possível um layout por tipo (o construtor baseado na origem), o DocBits abre o layout existente e informa-o disso em vez de criar um segundo. O filtro acima dos cartões alterna entre os layouts **All**, **My layouts** e **System**.

#### O Layout Builder

**Edit** abre o [Layout Builder](navigating-the-layout-manager.md):

* **Structure**, **Fields** e **Elements** à esquerda — o layout em forma de árvore, todos os campos do tipo de documento com um contador dos campos já colocados, e os grupos e elementos de formulário que pode arrastar para a área de edição.
* A **área de edição** ao centro mostra o layout tal como o utilizador o vê. **Main layout** e **Table** alternam entre a página e uma tabela de linhas de item, e **Document** abre o documento de exemplo ao lado.
* O painel **Properties** à direita acompanha o elemento selecionado, com as respectivas definições agrupadas em **Display**, **Behaviour**, **Values & lists** e **Automation**. Os grupos e os separadores horizontais têm também **Borders & spacing**, e os elementos de tabela têm uma secção **Table**.

**Save** no cabeçalho guarda o layout; antes disso, o DocBits verifica se o layout tem problemas, como um nome em falta, um campo usado duas vezes ou um grupo vazio. Consulte [Guardar e aplicar alterações](save-and-apply-changes.md) para a verificação, anular e repetir, os botões JSON e as definições do layout.

#### Que layout recebe um documento

O separador **Selection rules** de cada ecrã contém as regras que escolhem o layout, e a linha **FALLBACK** é o layout predefinido utilizado quando nenhuma regra corresponde. As regras são verificadas sempre que um documento é aberto, pelo que uma alteração guardada num layout também se aplica a documentos processados anteriormente. Consulte [Regras de seleção de layout](layout-selection-rules.md).

#### Boas práticas

* Agrupe os campos relacionados e coloque no topo de cada grupo os campos de que as pessoas precisam primeiro.
* Clone o layout padrão e ajuste a cópia em vez de começar do zero, para que todos os layouts mantenham a mesma estrutura de base. O layout predefinido do sistema só pode ser visualizado.
* As definições de obrigatório, validação e OCR pertencem ao campo, não ao layout; um layout apenas decide o que é apresentado e onde.
* Após uma alteração, abra um documento real do tipo e verifique o resultado. Os layouts dos ecrãs de validação, aprovação, rejeição e revisão são separados.

#### Páginas relacionadas

* [Navegar no Layout Builder](navigating-the-layout-manager.md)
* [Configurar propriedades de campos](configuring-field-properties.md)
* [Utilizar a pré-visualização do modelo](using-the-template-preview.md)
* [Guardar e aplicar alterações](save-and-apply-changes.md)
* [Regras de seleção de layout](layout-selection-rules.md)
* [Resolução de problemas](troubleshooting.md)
