# Configuração da validação e versões aceites

Esta página explica o assistente de configuração, as versões XRechnung aceites e os perfis ZUGFeRD / Factur-X aceites da página [Validação de faturas eletrónicas](./) (**Settings → Document Processing → E-Documents → E-Invoice Validation**, separador **Regras e políticas**). Só os administradores da organização podem alterar estas definições.

Use estes cartões para decidir **que faturas eletrónicas aceita** e **com que rigor o DocBits as avalia**. Fazê-lo uma vez, no início, evita os dois extremos: rejeitar faturas de fornecedores que quer manter, ou deixar passar faturas que o seu processo não consegue tratar.

## Configuração da validação

O cartão **Configuração de Validação** mostra o seu perfil de validação atual e o respetivo estado (por exemplo **Saved** e _B2G — Public sector receiver_). Clique em **Editar respostas** para iniciar o assistente de configuração. O assistente tem dois passos: **Setup** e **Review**.

No passo **Setup** escolhe um de cinco perfis rápidos:

| Perfil rápido | Situação de negócio | O que define |
| --- | --- | --- |
| **B2G — Public sector receiver** | Recebe faturas XRechnung como entidade do setor público alemão. | Verificações mais rigorosas, aceita as versões XRechnung 2.2 e posteriores e apenas o perfil XRECHNUNG, bloqueia as faturas inválidas e notifica o fornecedor. |
| **B2B Domestic** (predefinição) | Faturas normais entre empresas na Alemanha. | Gravidades padrão (predefinição KoSIT), aceita XRechnung 2.x e posteriores e os perfis conformes com a EN 16931, não bloqueia. |
| **B2B EU Cross-border** | Faturas de fornecedores de outros países da UE. | Verificações de identificação e fiscais mais rigorosas, verificações bancárias mais flexíveis (IBAN não alemães), não bloqueia. |
| **Migration / Testing** | Está a começar com faturas eletrónicas e quer que os fornecedores se ajustem sem perder faturas. | Cada violação é apenas um aviso, nada é bloqueado. |
| **Custom** | Nenhum dos anteriores se adequa. | Parte da base B2B Domestic e conduz-o por perguntas detalhadas (formato do documento, dados bancários, impostos, identificação, comportamento). |

No passo **Review** vê o que o validador irá aplicar depois de guardar: as categorias de regras, as versões e os perfis aceites, e o comportamento de bloqueio e de notificação. Selecione **Save & apply** para o ativar.

{% hint style="warning" %}
O assistente faz mais do que definir gravidades. Também **substitui as versões e os perfis aceites, a definição de bloqueio e a definição de notificação ao fornecedor**, e **substitui todas as alterações manuais de gravidade** que fez na [tabela de regras](validation-rule-severities.md). O DocBits mostra um aviso antes de guardar. Anote primeiro as suas alterações manuais se quiser restaurá-las. Os [relatórios de validação](validation-report.md) já guardados não são alterados.
{% endhint %}

Se tiver dúvidas, comece com **B2B Domestic** (não bloqueia nada) e ative **Blocking** por tipo de documento mais tarde, ver [Validação para cada tipo de documento](validation-per-document-type.md).

## Versões XRechnung aceites

O cartão **Accepted XRechnung versions** lista as versões de XRechnung. Cada versão tem um distintivo **current**, **deprecated** ou **EOL** (fim de vida), a data de lançamento e uma nota. Marque as versões que aceita e selecione **Save**.

* **Finalidade:** deixar de fora versões que o seu processo ou o seu ERP não conseguem tratar, ou que estão desatualizadas.
* **Efeito:** uma fatura cuja versão não esteja marcada é rejeitada antes de qualquer outra verificação, com o código de resultado `VAL-VERSION-NOT-ALLOWED`. Esta verificação aplica-se ao tipo de documento Fatura.
* **Comparação:** as versões são comparadas pelo número principal e secundário (por exemplo 3.0). Uma fatura XRechnung não indica o número de correção, pelo que marcar `3.0.2` também aceita faturas da família 3.0.
* **Accept all:** aceita todas as versões, incluindo as que forem acrescentadas mais tarde. É guardado de imediato, sem **Save**. É a predefinição se nunca configurou uma política.
* **Pelo menos uma entrada:** não pode guardar uma seleção vazia. Se quiser aceitar tudo, use **Accept all**.
* **Versões de pré-visualização**, como a 4.0 Preview, são listadas mas não marcadas. Marque-as apenas para testes com fornecedores que já enviam a nova versão.
* **Risco:** se remover uma versão que um fornecedor ainda envia, as faturas dele são rejeitadas. Verifique a sua base de fornecedores antes de desmarcar uma versão **current**.

## Perfis ZUGFeRD / Factur-X aceites

O cartão **Accepted ZUGFeRD / Factur-X profiles** funciona como o cartão das versões. Os perfis descrevem a quantidade de dados que uma fatura contém, do mínimo ao alargado:

| Perfil | Significado |
| --- | --- |
| **MINIMUM** | Apenas os dados básicos do cabeçalho. Distintivo **not EN 16931**. |
| **BASIC WL** | Dados do cabeçalho sem linhas de fatura. Distintivo **not EN 16931**. |
| **BASIC** | Dados do cabeçalho e linhas de fatura. |
| **EN 16931 / COMFORT** | Norma europeia completa. |
| **EXTENDED** | Norma mais extensões. |
| **XRECHNUNG (CIUS)** | A variante alemã para o setor público. |

Um documento que declare um perfil fora da sua seleção é rejeitado com `VAL-PROFILE-NOT-ALLOWED`. Os ficheiros XRechnung UBL simples não são afetados. Selecione **Accept all** ou marque os perfis e selecione **Save**. Aceite os perfis que os seus fornecedores realmente enviam e que o seu processo consegue tratar. Os perfis assinalados com **not EN 16931** não contêm todos os dados da norma europeia, pelo que os documentos nestes perfis podem precisar de ser completados manualmente.

<figure><img src="../../../../../.gitbook/assets/einvoice-setup-versions-pt-20261104.png" alt="Versões XRechnung aceites"><figcaption><p>Versões XRechnung aceites.</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/einvoice-profiles-severity-pt-20261104.png" alt="Perfis ZUGFeRD e Factur-X aceites"><figcaption><p>Perfis ZUGFeRD e Factur-X aceites.</p></figcaption></figure>

## Gravidades

Cada regra de validação tem uma **gravidade** que decide o que acontece quando é acionada. Os mesmos nomes aparecem no cartão **What do these severities mean?** da página:

| Gravidade | Efeito |
| --- | --- |
| **Fatal error** | Interrompe de imediato a validação. Não se executa mais nenhuma verificação. O bloqueio do documento depende também da definição **Blocking** do tipo de documento. |
| **Error** | O documento é rejeitado. Os outros resultados do mesmo documento continuam a ser mostrados e o fornecedor é notificado se isso estiver ativado. Com **Blocking** desativado para o tipo de documento, o documento não é parado. |
| **Warning** | Aparece no relatório de validação, mas o documento prossegue normalmente no fluxo. |
| **Information** | Registado apenas a título informativo. Não rejeita nem bloqueia o documento. |

A seguir: [Gravidade das regras](validation-rule-severities.md) e [Validação para cada tipo de documento](validation-per-document-type.md).
