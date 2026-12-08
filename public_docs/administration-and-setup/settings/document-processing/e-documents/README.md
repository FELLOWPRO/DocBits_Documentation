# Documentos eletrónicos

O DocBits valida as faturas eletrónicas recebidas (e-invoices) face aos padrões oficiais — **XRechnung**, **ZUGFeRD** e **Factur-X** — e encaminha quaisquer problemas detetados para o responsável adequado. Estes padrões descrevem os dados estruturados dentro de um ficheiro de fatura, para que a fatura possa ser processada sem reintrodução manual. O grupo de definições **Documentos eletrónicos** (**Settings → Document Processing → E-Documents**) tem estas páginas:

* **[Validação de faturas eletrónicas](validation-rules/README.md)** — escolha que versões e perfis de fatura eletrónica aceita e defina a gravidade de cada regra de validação para a sua organização.
* **[Relatório de validação](validation-rules/validation-report.md)** — o que o utilizador vê quando uma fatura falha na validação: os resultados em linguagem simples, o próximo passo e a opção de rejeitar o documento.
* **[Validação para cada tipo de documento](validation-rules/validation-per-document-type.md)** — para administradores: ative a validação e defina se bloqueia, por tipo de documento, com um registo de alterações.
* **[Encaminhamento de notificações](notification-routing.md)** — apresentado como **Actions** na barra lateral; decida que resultados são passados a que responsável (um agente automático) para seguimento.
* **[Mapeamento de códigos fiscais](tax-code-mapping.md)** — associe as categorias de IVA das faturas eletrónicas aos códigos fiscais do seu ERP antes da exportação.

Em conjunto, permitem decidir **o que conta como um problema** numa fatura eletrónica recebida e **quem trata disso**.

## Ativar ou desativar a validação de faturas eletrónicas

As páginas de Documentos eletrónicos só têm efeito depois de a **validação de faturas eletrónicas estar ativada para o tipo de documento**. O interruptor principal está no próprio tipo de documento.

Vá a **Settings → Document Processing → Document Types**, selecione o ícone de engrenagem (**More Settings**) no cartão **Invoice** e abra o cartão **E-Invoice Validation**.

<figure><img src="../../../../.gitbook/assets/einvoice-enable-toggle-pt.png" alt="Os interruptores de validação de faturas eletrónicas no tipo de documento Fatura"><figcaption><p>Ative ou desative a validação de faturas eletrónicas por tipo de documento, com notificação opcional ao fornecedor</p></figcaption></figure>

* **Validar faturas eletrónicas recebidas** — o interruptor principal. Quando **ativado**, cada fatura carregada é verificada segundo as regras oficiais do XRechnung (o conjunto de regras KoSIT), os requisitos de formato PDF/A-3 do ficheiro de fatura incorporado e as verificações do IBAN e do número de IVA, usando as gravidades que definiu na página [Validação de faturas eletrónicas](validation-rules/README.md). As faturas inválidas são bloqueadas. Quando **desativado**, as faturas ignoram totalmente a validação de faturas eletrónicas e as páginas Validação de faturas eletrónicas e Encaminhamento de notificações não têm efeito.
* **Notificar o fornecedor em caso de rejeição** — aparece assim que a validação é ativada. Quando **ativado**, uma fatura rejeitada gera um e-mail ao fornecedor com os campos em falta ou incorretos para que possa reemiti-la. Quem recebe e trata cada resultado configura-se na página [Encaminhamento de notificações](notification-routing.md).

> O interruptor descrito aqui está disponível para o tipo de documento **Fatura**. A tabela [Validação para cada tipo de documento](validation-rules/validation-per-document-type.md) na página E-Invoice Validation mostra o estado da validação por tipo de documento e permite aos administradores decidir também se uma verificação falhada bloqueia o documento.

Também pode saltar diretamente para aqui com a **pesquisa rápida global**: prima <kbd>Cmd</kbd> + <kbd>K</kbd> (<kbd>Ctrl</kbd> + <kbd>K</kbd> no Windows e Linux) em qualquer parte do DocBits e escreva *e-invoice*.

<figure><img src="../../../../.gitbook/assets/einvoice-quicksearch-pt.png" alt="A pesquisa rápida global abre a Validação de faturas eletrónicas"><figcaption><p>Escreva «e-invoice» na pesquisa rápida para saltar diretamente para o interruptor.</p></figcaption></figure>
