# Configuração da validação e versões aceites

Esta página explica o assistente de configuração, as versões XRechnung aceites e os perfis aceites da página [Validação de faturas eletrónicas](./). Só os administradores da organização podem alterar estas definições.

## Configuração da validação

<figure><img src="../../../../../.gitbook/assets/einvoice-setup-versions-pt-20261104.png" alt="Versões XRechnung aceites. Nesta versão, alguns textos da interface podem ainda estar em inglês ou ter traduções incorretas. A documentação explica o significado; as capturas mostram a interface sem alterações."><figcaption><p>Versões XRechnung aceites. Nesta versão, alguns textos da interface podem ainda estar em inglês ou ter traduções incorretas. A documentação explica o significado; as capturas mostram a interface sem alterações.</p></figcaption></figure>

O cartão **Validation Setup** mostra o seu perfil de validação atual: o resultado do assistente de configuração, por exemplo *B2G — Public Sector Receiver* (faturas de fornecedores para entidades públicas). Clique em **Edit answers** para voltar a executar o assistente. O assistente pergunta pela sua situação, por exemplo se recebe faturas como cliente do setor público ou como cliente empresarial, e, a partir das respostas, define o padrão face ao qual as suas faturas são validadas.

## Versões XRechnung aceites

A lista **Accepted XRechnung versions** mostra todas as versões de XRechnung. Marque as versões que aceita. Uma fatura cuja versão não esteja marcada é rejeitada antes de qualquer outra verificação, com o código de resultado `VAL-VERSION-NOT-ALLOWED`. Se nenhuma versão estiver marcada, o filtro está desligado e todas as versões são aceites. Cada versão é marcada como **current**, **deprecated** ou **EOL** juntamente com a respetiva data de lançamento.

## Perfis aceites

<figure><img src="../../../../../.gitbook/assets/einvoice-profiles-severity-pt-20261104.png" alt="Perfis ZUGFeRD e Factur-X aceites. Nesta versão, alguns textos da interface podem ainda estar em inglês ou ter traduções incorretas. A documentação explica o significado; as capturas mostram a interface sem alterações."><figcaption><p>Perfis ZUGFeRD e Factur-X aceites. Nesta versão, alguns textos da interface podem ainda estar em inglês ou ter traduções incorretas. A documentação explica o significado; as capturas mostram a interface sem alterações.</p></figcaption></figure>

Escolha que **perfis** aceita (BASIC WL, BASIC, EN 16931 / COMFORT, EXTENDED, XRECHNUNG (CIUS)) através de **Accept all** / **Clear** e, em seguida, **Save**.

Os perfis descrevem a quantidade de dados que uma fatura eletrónica contém, desde o mínimo (BASIC WL) até ao alargado (EXTENDED). Aceite os perfis que os seus fornecedores realmente enviam e que o seu processo consegue tratar, e desmarque os outros.

## Gravidades

Cada regra de validação tem uma **gravidade** que decide o que acontece quando é acionada:

| Gravidade | Efeito |
|-----------|--------|
| **FATAL** | O erro é tão grave que não é possível fazer mais verificações, por isso o DocBits interrompe a etapa de validação atual. O bloqueio do processamento depende também de **Blocking** no tipo de documento. |
| **ERROR** | Um erro de validação. Com **Blocking** ativo, o documento passa ao estado **Error**. É diferente da ação manual **Reject document**. |
| **WARNING** | Surge no relatório de validação, mas o documento prossegue normalmente no fluxo. |
| **INFO** | Uma mensagem informativa no relatório de validação. Não bloqueia o documento. |

### O que o assistente altera

O cartão **Validation Setup** abre o mesmo assistente com **Edit answers**. O assistente **substitui todo o conjunto de alterações de gravidade das regras** da sua organização, incluindo todas as substituições que fez na [tabela de regras](validation-rule-severities.md). O DocBits avisa-o antes de guardar. Verifique com atenção o passo **Review and apply** e anote primeiro as suas substituições se as quiser restaurar.

A seguir: [Gravidade das regras](validation-rule-severities.md) e [Validação para cada tipo de documento](validation-per-document-type.md).
