# Configuração da validação e versões aceites

Esta página explica o assistente de configuração, as versões XRechnung aceites e os perfis ZUGFeRD / Factur-X aceites da página [Validação de faturas eletrónicas](./) (**Configurações → Processamento de Documentos → Documentos eletrônicos → Validação de faturas eletrônicas**, separador **Regras e políticas**). Só os administradores da organização podem alterar estas definições.

[As doze perguntas do assistente de validação](validation-questions.md)

## Configuração da validação

O cartão **Configuração de Validação** mostra o seu perfil de validação atual e o respetivo estado (por exemplo **Salvo** e _B2G — Receptor do setor público_). Clique em **Editar respostas** para iniciar o assistente de configuração. O assistente tem dois passos: **Configurar** e **Análise**.

No passo **Configurar** escolhe um de cinco perfis rápidos:

<figure><img src="../../../../../.gitbook/assets/einvoice-wizard-step1-20261207-pt.png" alt="O passo 1 Configurar do assistente de validação com os cinco perfis rápidos"><figcaption><p>Passo 1 do assistente: os cinco perfis rápidos.</p></figcaption></figure>

| Perfil rápido | Situação de negócio | O que define |
| --- | --- | --- |
| **B2G — Receptor do setor público** | Recebe faturas XRechnung como entidade do setor público alemão. | XRechnung 2.2, 2.3, 3.0 · XRECHNUNG. Bloqueio e notificações ativos. |
| **B2B Doméstico — Padrão Alemão B2B** (**Padrão**) | Faturas normais entre empresas na Alemanha. | XRechnung 2.0–2.3, 3.0 · BASIC, EN 16931, EXTENDED, XRECHNUNG. Bloqueio desativado. |
| **Transfronteiriço B2B UE** | Faturas de fornecedores de outros países da UE. | Verificações de identificação e fiscais mais rigorosas, verificações bancárias mais flexíveis (IBAN não alemães), não bloqueia. |
| **Migração / Testes** | Está a começar com faturas eletrónicas e quer que os fornecedores se ajustem sem perder faturas. | Pode consultar o relatório enquanto o processamento continua. |
| **Personalizado — responda a perguntas detalhadas** | Nenhum dos anteriores se adequa. | Parte da base B2B Doméstico e conduz-o por perguntas detalhadas (formato do documento, dados bancários, impostos, identificação, comportamento). |

No passo **Análise** vê o que o validador irá aplicar depois de guardar: as categorias de regras, as versões e os perfis aceites, e o comportamento de bloqueio e de notificação. Selecione **Save & apply** para o ativar.

{% hint style="warning" %}
O assistente mantém os níveis de gravidade ajustados manualmente. Antes de guardar, confirme as versões, os perfis, o bloqueio e as notificações. Os relatórios anteriores permanecem inalterados. [Gravidade das regras](validation-rule-severities.md)
{% endhint %}

Se tiver dúvidas, comece com **B2B Doméstico — Padrão Alemão B2B** (não bloqueia nada) e ative **Bloqueio** por tipo de documento mais tarde, ver [Validação para cada tipo de documento](validation-per-document-type.md).

## Versões XRechnung aceites

O cartão **Versões aceitas do XRechnung** lista as versões de XRechnung. Cada versão tem um distintivo **atual**, **obsoleto** ou **Fim da vida**, a data de lançamento e uma nota. Marque as versões que aceita e selecione **Save**.

* **Finalidade:** deixar de fora versões que o seu processo ou o seu ERP não conseguem tratar, ou que estão desatualizadas.
* `VAL-VERSION-NOT-ALLOWED`. Selecione as versões usadas pelos fornecedores. Uma versão excluída interrompe a validação antes da verificação do esquema.
* A seleção de `3.0.2` abrange a família `3.0`.
* **Aceitar tudo:** aceita todas as versões, incluindo as que forem acrescentadas mais tarde. É guardado de imediato, sem **Salvar**. É a predefinição se nunca configurou uma política.
* **Pelo menos uma entrada:** não pode guardar uma seleção vazia. Se quiser aceitar tudo, use **Aceitar tudo**.
* Use 4.0 Preview apenas em testes. `VAL-VERSION-NO-BUNDLE` indica que o DocBits não verificou o esquema nem as regras de negócio. [Códigos do relatório de validação](validation-findings.md)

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

Um perfil excluído gera `VAL-PROFILE-NOT-ALLOWED`. A seleção não afeta ficheiros XRechnung UBL.

<figure><img src="../../../../../.gitbook/assets/einvoice-setup-versions-20261207-pt.png" alt="O cartão Configuração de Validação e o cartão Versões aceitas do XRechnung com as caixas de seleção das versões"><figcaption><p>Versões XRechnung aceites.</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/einvoice-profiles-20261207-pt.png" alt="O cartão Perfis ZUGFeRD / Factur-X aceitos com as caixas de seleção dos perfis"><figcaption><p>Perfis ZUGFeRD e Factur-X aceites.</p></figcaption></figure>

## Gravidades

Cada regra de validação tem uma **gravidade** que decide o que acontece quando é acionada. Os mesmos nomes aparecem no cartão **O que significam esses níveis de gravidade?** da página:

| Gravidade | Efeito |
| --- | --- |
| **Erro fatal** | Interrompe de imediato a validação. Não se executa mais nenhuma verificação. O bloqueio do documento depende também da definição **Bloqueio** do tipo de documento. |
| **Erro** | Se o relatório indicar um erro mas a fatura continuar a ser processada, verifique a opção **Bloqueio** do tipo de documento. Quando está desativada, o DocBits regista o erro e prossegue com o processamento. |
| **Aviso** | Aparece no relatório de validação, mas o documento prossegue normalmente no fluxo. |
| **Informações** | Registado apenas a título informativo. Não rejeita nem bloqueia o documento. |

A seguir: [Gravidade das regras](validation-rule-severities.md) e [Validação para cada tipo de documento](validation-per-document-type.md).
