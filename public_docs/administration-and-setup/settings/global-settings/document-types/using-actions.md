# Usando ações

O menu **Ações** de um subtipo também oferece **Cópia** e **Excluir**. Abra-o em **Configurações → Processamento de documentos → Tipos de documentos → Subtipos de documentos**, na linha do subtipo. As restantes entradas (**Campos**, **Construtor de layout**, **Roteiros**) estão descritas em [Configurar subtipos](configure-subtypes.md).

## Copiar um subtipo

Use **Cópia** quando um novo subtipo deve partir de um existente, por exemplo uma segunda variante de fornecedor com pequenas diferenças.

1. Na linha do subtipo, abra **Ações** e selecione **Cópia**.
2. Na caixa de diálogo **Clonar subtipo de documento**, mantenha o nome sugerido (termina em `_copy`) ou introduza um mais claro.
3. Selecione **Salvar** para criar a cópia, ou **Cancelar** para sair sem a criar.

A cópia começa com os campos, as definições de campo e os layouts do original. Os scripts **não** são copiados; associe-os de novo à cópia em **Roteiros**. O título da cópia é inicialmente igual ao seu nome, por isso altere-o em **Editar** se quiser um nome de apresentação diferente. As alterações à cópia não alteram o original.

## Excluir um subtipo

1. Na linha do subtipo, abra **Ações** e selecione **Excluir**.
2. Confirme a mensagem **Are you sure?** com **Excluir**.

{% hint style="warning" %}
Excluir remove apenas o próprio subtipo; o tipo de documento principal e os seus documentos não são eliminados. Exclua um subtipo apenas quando já não for necessário e verifique antes se ainda existem documentos ou fornecedores que o utilizem. Não existe anular na interface; se quiser apenas experimentar, use **Cópia** e trabalhe na cópia.
{% endhint %}
