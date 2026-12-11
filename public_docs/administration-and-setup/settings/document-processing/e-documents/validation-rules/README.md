# Validação de faturas eletrónicas

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/einvoice-validation/v1/pt.mp4" %}

Se o relatório indicar um erro mas a fatura continuar a ser processada, verifique a opção **Bloqueio** do tipo de documento. Quando está desativada, o DocBits regista o erro e prossegue com o processamento.

[Validação para cada tipo de documento](validation-per-document-type.md) · [Códigos do relatório de validação](validation-findings.md)

## Validar faturas eletrónicas com as regras da KoSIT

Numa XRechnung, o DocBits verifica o XML em UBL ou CII com os esquemas e as regras da [KoSIT](https://github.com/itplr-kosit/validator-configuration-xrechnung). Aos requisitos europeus da EN 16931 juntam-se os alemães, como a referência do comprador (`BR-DE-15`).

Em ZUGFeRD e Factur-X, o DocBits verifica também o formato do PDF e a forma como o XML está incorporado. Um PDF digitalizado sem o XML da fatura segue o processamento habitual dos PDF. A organização pode ainda definir verificações para o IBAN e os arredondamentos.

**Configurações → Processamento de Documentos → Documentos eletrônicos → Validação de faturas eletrônicas**

Antes de ativar o bloqueio, experimente uma fatura correta e uma cópia com um erro num ambiente de teste. Desative as notificações ao fornecedor durante o teste. Compare os relatórios e confirme a versão das regras aplicadas.

[As doze perguntas do assistente de validação](validation-questions.md) · [Encaminhamento de notificações](../notification-routing.md)

Se aparecer `BR-CO-26`, procure o identificador do vendedor no XML. Se constar apenas do PDF, peça ao fornecedor que o inclua no XML e reenvie a fatura.

[Relatório de validação](validation-report.md)

A página tem dois separadores: **Regras e políticas** (todas as definições) e **Registro de alterações** (quem alterou o quê). Apenas os administradores da organização alteram estas definições.

> Esta página é para **faturas eletrónicas** (XRechnung, ZUGFeRD, Factur-X). Não é o mesmo que **Data Validation Rules**, que verificam campos extraídos dos documentos.

## O que existe nesta página

<figure><img src="../../../../../.gitbook/assets/einvoice-settings-table-20261207-pt.png" alt="Página Validação de faturas eletrônicas, separador Regras e políticas, com a tabela Validação para cada tipo de documento e os interruptores Habilitado e Bloqueio"><figcaption><p>Validação e bloqueio por tipo de documento.</p></figcaption></figure>

O separador **Regras e políticas** contém, de cima para baixo: a tabela **Validação para cada tipo de documento**, o cartão **Configuração de Validação**, os cartões **Versões aceitas do XRechnung** e **Perfis ZUGFeRD / Factur-X aceitos**, a explicação **O que significam esses níveis de gravidade?** e a tabela de regras com todas as regras.

| Tópico | O que faz | Para quem |
| ----------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------- |
| [Configuração da validação e versões aceites](validation-setup.md) | O assistente de configuração, as versões de XRechnung aceites, os perfis aceites e o que significa cada gravidade. | Administradores da organização |
| [Gravidade das regras](validation-rule-severities.md) | A tabela de regras: alterar a gravidade de cada regra para a sua organização. | Administradores da organização |
| [Validação por tipo de documento](validation-per-document-type.md) | Ativar a validação (**Habilitado**) e decidir se uma verificação falhada bloqueia o documento (**Bloqueio**). Cada alteração exige confirmação. | Administradores da organização |
| [Registo de alterações](validation-change-log.md) | Cada alteração das definições: quando, quem, que regra, de → para. | Administradores da organização |
| [O ecrã de erro de uma fatura eletrónica rejeitada](validation-error-screen.md) | O que vê quando carrega um XML incorreto: a explicação, a linha com erro e o passo seguinte. | Todos os que processam faturas |
| [Relatório de validação](validation-report.md) | O que um utilizador vê quando uma fatura falha: as constatações em linguagem clara. Abre-se a partir do documento, não desta página. | Todos os que processam faturas |
| [Passo seguinte e rejeitar um documento](validation-next-step-and-reject.md) | O que fazer depois de ler o relatório, as transferências do relatório e **Reject document**. | Todos os que processam faturas |
