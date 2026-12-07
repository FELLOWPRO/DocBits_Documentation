# Gravidade das regras

> Nesta versão, alguns textos da interface podem ainda estar em inglês ou ter traduções incorretas. A documentação explica o significado; as capturas mostram a interface sem alterações.

Cada regra de validação tem uma gravidade. Pode alterar a gravidade de cada regra para a sua organização. Esta página faz parte de [Validação de faturas eletrónicas](./). Só os administradores da organização podem alterar as gravidades.

<figure><img src="../../../../../.gitbook/assets/einvoice-rule-table-pt.png" alt="Tabela de regras com os rótulos reais da interface. Nesta versão, alguns textos da interface podem ainda estar em inglês ou ter traduções incorretas. A documentação explica o significado; as capturas mostram a interface sem alterações."><figcaption><p>Tabela de regras com os rótulos reais da interface. Nesta versão, alguns textos da interface podem ainda estar em inglês ou ter traduções incorretas. A documentação explica o significado; as capturas mostram a interface sem alterações.</p></figcaption></figure>

A tabela de regras lista todas as regras de validação. Filtre por **Layer** (o grupo de verificação a que uma regra pertence), **Profile** (o perfil de fatura eletrónica) ou **Version**, ou pesquise por código ou campo. Para cada regra pode substituir a **Severity** no menu pendente para a ajustar à política da sua organização. Por exemplo, baixar uma regra de `ERROR` para `WARNING` significa que um resultado desta regra deixa de parar o documento; apenas aparece no relatório de validação.

O significado de **FATAL**, **ERROR**, **WARNING** e **INFO** está explicado em [Configuração da validação e versões aceites](validation-setup.md#gravidades). Uma gravidade alterada também aparece no [relatório de validação](validation-report.md), na coluna **Your organisation**.

{% hint style="warning" %}
Baixe a gravidade de uma regra apenas se tiver a certeza de que o resultado é inofensivo para o seu processo. As regras provêm das normas oficiais. Se baixar a gravidade de uma regra, as faturas que infringem a norma são aceites, o que pode ser relevante se a fatura tiver de ser juridicamente válida, por exemplo para efeitos fiscais.
{% endhint %}

As gravidades definidas pelas normas são as predefinições. As substituições que definir aplicam-se apenas à sua organização, e cada alteração fica registada no [registo de alterações](validation-change-log.md).
