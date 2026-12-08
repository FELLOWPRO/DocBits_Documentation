# Configuração da validação e versões aceites

Esta página explica o assistente de configuração, as versões XRechnung aceites e os perfis ZUGFeRD / Factur-X aceites da página [Validação de faturas eletrónicas](./) (**Configurações → Processamento de Documentos → Documentos eletrônicos → Validação de faturas eletrônicas**, separador **Regras e políticas**). Só os administradores da organização podem alterar estas definições.

Use estes cartões para decidir **que faturas eletrónicas aceita** e **com que rigor o DocBits as avalia**. Fazê-lo uma vez, no início, evita os dois extremos: rejeitar faturas de fornecedores que quer manter, ou deixar passar faturas que o seu processo não consegue tratar.

## Configuração da validação

O cartão **Configuração de Validação** mostra o seu perfil de validação atual e o respetivo estado (por exemplo **Salvo** e _B2G — Receptor do setor público_). Clique em **Editar respostas** para iniciar o assistente de configuração. O assistente tem dois passos: **Configurar** e **Análise**.

No passo **Configurar** escolhe um de cinco perfis rápidos:

<figure><img src="../../../../../.gitbook/assets/einvoice-wizard-step1-20261207-pt.png" alt="O passo 1 Configurar do assistente de validação com os cinco perfis rápidos"><figcaption><p>Passo 1 do assistente: os cinco perfis rápidos.</p></figcaption></figure>

| Perfil rápido | Situação de negócio | O que define |
| --- | --- | --- |
| **B2G — Receptor do setor público** | Recebe faturas XRechnung como entidade do setor público alemão. | Verificações mais rigorosas, aceita as versões XRechnung 2.2 e posteriores e apenas o perfil XRECHNUNG, bloqueia as faturas inválidas e notifica o fornecedor. |
| **B2B Doméstico — Padrão Alemão B2B** (**Padrão**) | Faturas normais entre empresas na Alemanha. | Gravidades padrão (predefinição KoSIT), aceita XRechnung 2.x e posteriores e os perfis conformes com a EN 16931, não bloqueia. |
| **Transfronteiriço B2B UE** | Faturas de fornecedores de outros países da UE. | Verificações de identificação e fiscais mais rigorosas, verificações bancárias mais flexíveis (IBAN não alemães), não bloqueia. |
| **Migração / Testes** | Está a começar com faturas eletrónicas e quer que os fornecedores se ajustem sem perder faturas. | Cada violação é apenas um aviso, nada é bloqueado. |
| **Personalizado — responda a perguntas detalhadas** | Nenhum dos anteriores se adequa. | Parte da base B2B Doméstico e conduz-o por perguntas detalhadas (formato do documento, dados bancários, impostos, identificação, comportamento). |

No passo **Análise** vê o que o validador irá aplicar depois de guardar: as categorias de regras, as versões e os perfis aceites, e o comportamento de bloqueio e de notificação. Selecione **Save & apply** para o ativar.

{% hint style="warning" %}
O assistente faz mais do que definir gravidades. Também **substitui as versões e os perfis aceites, a definição de bloqueio e a definição de notificação ao fornecedor**, e **substitui todas as alterações manuais de gravidade** que fez na [tabela de regras](validation-rule-severities.md). O DocBits mostra um aviso antes de guardar. Anote primeiro as suas alterações manuais se quiser restaurá-las. Os [relatórios de validação](validation-report.md) já guardados não são alterados.
{% endhint %}

Se tiver dúvidas, comece com **B2B Doméstico — Padrão Alemão B2B** (não bloqueia nada) e ative **Bloqueio** por tipo de documento mais tarde, ver [Validação para cada tipo de documento](validation-per-document-type.md).

## Versões XRechnung aceites

O cartão **Versões aceitas do XRechnung** lista as versões de XRechnung. Cada versão tem um distintivo **atual**, **obsoleto** ou **Fim da vida**, a data de lançamento e uma nota. Marque as versões que aceita e selecione **Save**.

* **Finalidade:** deixar de fora versões que o seu processo ou o seu ERP não conseguem tratar, ou que estão desatualizadas.
* **Efeito:** uma fatura cuja versão não esteja marcada é rejeitada antes de qualquer outra verificação, com o código de resultado `VAL-VERSION-NOT-ALLOWED`. Esta verificação aplica-se ao tipo de documento Fatura.
* **Comparação:** as versões são comparadas pelo número principal e secundário (por exemplo 3.0). Uma fatura XRechnung não indica o número de correção, pelo que marcar `3.0.2` também aceita faturas da família 3.0.
* **Aceitar tudo:** aceita todas as versões, incluindo as que forem acrescentadas mais tarde. É guardado de imediato, sem **Salvar**. É a predefinição se nunca configurou uma política.
* **Pelo menos uma entrada:** não pode guardar uma seleção vazia. Se quiser aceitar tudo, use **Aceitar tudo**.
* **Versões de pré-visualização**, como a 4.0 Preview, são listadas mas não marcadas. Marque-as apenas para testes com fornecedores que já enviam a nova versão.
* **Risco:** se remover uma versão que um fornecedor ainda envia, as faturas dele são rejeitadas. Verifique a sua base de fornecedores antes de desmarcar uma versão **current**.

## Perfis ZUGFeRD / Factur-X aceites

O cartão **Perfis ZUGFeRD / Factur-X aceitos** funciona como o cartão das versões. Os perfis descrevem a quantidade de dados que uma fatura contém, do mínimo ao alargado:

| Perfil | Significado |
| --- | --- |
| **MINIMUM** | Apenas os dados básicos do cabeçalho. Distintivo **não EN 16931**. |
| **BASIC WL** | Dados do cabeçalho sem linhas de fatura. Distintivo **não EN 16931**. |
| **BASIC** | Dados do cabeçalho e linhas de fatura. |
| **EN 16931 / COMFORT** | Norma europeia completa. |
| **EXTENDED** | Norma mais extensões. |
| **XRECHNUNG (CIUS)** | A variante alemã para o setor público. |

Um documento que declare um perfil fora da sua seleção é rejeitado com `VAL-PROFILE-NOT-ALLOWED`. Os ficheiros XRechnung UBL simples não são afetados. Selecione **Aceitar tudo** ou marque os perfis e selecione **Salvar**. Aceite os perfis que os seus fornecedores realmente enviam e que o seu processo consegue tratar. Os perfis assinalados com **não EN 16931** não contêm todos os dados da norma europeia, pelo que os documentos nestes perfis podem precisar de ser completados manualmente.

<figure><img src="../../../../../.gitbook/assets/einvoice-setup-versions-20261207-pt.png" alt="O cartão Configuração de Validação e o cartão Versões aceitas do XRechnung com as caixas de seleção das versões"><figcaption><p>Versões XRechnung aceites.</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/einvoice-profiles-20261207-pt.png" alt="O cartão Perfis ZUGFeRD / Factur-X aceitos com as caixas de seleção dos perfis"><figcaption><p>Perfis ZUGFeRD e Factur-X aceites.</p></figcaption></figure>

## Gravidades

Cada regra de validação tem uma **gravidade** que decide o que acontece quando é acionada. Os mesmos nomes aparecem no cartão **O que significam esses níveis de gravidade?** da página:

| Gravidade | Efeito |
| --- | --- |
| **Erro fatal** | Interrompe de imediato a validação. Não se executa mais nenhuma verificação. O bloqueio do documento depende também da definição **Bloqueio** do tipo de documento. |
| **Erro** | O documento é rejeitado. Os outros resultados do mesmo documento continuam a ser mostrados e o fornecedor é notificado se isso estiver ativado. Com **Bloqueio** desativado para o tipo de documento, o documento não é parado. |
| **Aviso** | Aparece no relatório de validação, mas o documento prossegue normalmente no fluxo. |
| **Informações** | Registado apenas a título informativo. Não rejeita nem bloqueia o documento. |

A seguir: [Gravidade das regras](validation-rule-severities.md) e [Validação para cada tipo de documento](validation-per-document-type.md).
