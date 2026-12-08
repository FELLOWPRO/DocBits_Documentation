# Validação para cada tipo de documento

Os administradores decidem, para cada tipo de documento, se o DocBits valida as faturas eletrónicas recebidas e se uma verificação falhada bloqueia o documento. Cada alteração é confirmada e escrita no [registo de alterações](validation-change-log.md).

> Só os **administradores da organização** podem alterar estas definições.

## A tabela

Vá a **Settings → Document Processing → E-Documents → E-Invoice Validation**. O separador **Regras e políticas** começa com a tabela **Validation for each document type**.

<figure><img src="../../../../../.gitbook/assets/einvoice-validation-settings-pt-20261104.png" alt="Validação e bloqueio por tipo de documento"><figcaption><p>A tabela com os interruptores Enabled e Blocking.</p></figcaption></figure>

A tabela tem quatro colunas: **Document Type**, **Enabled**, **Blocking** e **Accepted Versions And Profiles**. Os tipos de documento aparecem com os respetivos nomes de apresentação, por exemplo Fatura ou Nota de crédito.

| Interruptor | O que faz |
| --- | --- |
| **Enabled** | O DocBits valida cada fatura eletrónica recebida deste tipo de documento e guarda um [relatório de validação](validation-report.md). |
| **Blocking** | Um resultado que é um erro para o documento. Fica com o estado **Error**. Com o bloqueio desativado, o DocBits guarda o relatório e o documento continua. Só pode ativar **Blocking** quando **Enabled** está ativo. |

Ambos os interruptores mostram **On** ou **Off**. A coluna **Accepted Versions And Profiles** mostra as versões XRechnung e os perfis ZUGFeRD / Factur-X aceites que se aplicam ao tipo de documento, conforme definido em [Configuração da validação e versões aceites](validation-setup.md). Se um tipo de documento tiver definições de subtipo, a tabela mostra ao lado a nota "Subtype settings override this policy.".

Quando alterar: ative **Enabled** para os tipos de documento que chegam regularmente como faturas eletrónicas. Ative **Blocking** quando confiar nas regras e quiser parar as faturas inválidas antes de chegarem ao seu processo. Risco de **Blocking**: as faturas com erro não são processadas até serem corrigidas ou rejeitadas; por isso, se tiver dúvidas, comece com **Blocking** desativado (ver **Migration / Testing** no assistente de configuração).

## Alterar uma definição

1. Selecione o interruptor que quer alterar.
2. O DocBits mostra **Confirm validation change** com o tipo de documento e a alteração, por exemplo _Invoice: Blocking → On_, e uma linha que indica o que acontece, por exemplo "New documents of this type are checked.".

<figure><img src="../../../../../.gitbook/assets/einvoice-validation-confirm-pt.png" alt="A caixa de diálogo Confirm validation change"><figcaption><p>Cada alteração exige uma confirmação</p></figcaption></figure>

3. Leia a nota: **Os relatórios já guardados não serão alterados.** A alteração aplica-se apenas a novas verificações, inclusive quando reinicia o processamento de um documento.
4. Selecione **Confirm change**, ou **Cancel** para manter a definição anterior.

Se não tiver a permissão, o DocBits mostra uma mensagem a dizer que é necessário um administrador da organização, e nada muda.

## Páginas relacionadas

* [Validação de faturas eletrónicas](./)
* [Registo de alterações](validation-change-log.md)
* [Configuração da validação e versões aceites](validation-setup.md)
* [Relatório de validação](validation-report.md)
* [Ativar ou desativar a validação de faturas eletrónicas](../#ativar-ou-desativar-a-validacao-de-faturas-eletronicas)
