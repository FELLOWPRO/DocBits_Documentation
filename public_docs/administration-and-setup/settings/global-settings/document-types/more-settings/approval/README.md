# Aprovação e rejeição

Use a aprovação quando um documento precisa de ser verificado e liberado por uma pessoa responsável antes de ser exportado, por exemplo uma fatura que exige a validação de um responsável pelo orçamento. Com a aprovação ativada, um documento validado aguarda uma decisão de aprovação em vez de seguir diretamente para a exportação. Um revisor pode aprová-lo, rejeitá-lo com um motivo ou, com uma segunda etapa de aprovação, encaminhá-lo a um segundo revisor independente.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/invoice-approval-admin/v2/pt.mp4" %}
Configurar e testar aprovações de faturas
{% endembed %}

[Assistir com legendas](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/invoice-approval-admin/v2/pt.html)

## Antes de começar

* Decida qual tipo de documento precisa de aprovação. Todas as configurações de aprovação se aplicam a um tipo de documento de cada vez.
* Decida quem aprova. Um interruptor, por si só, não atribui uma pessoa: os revisores precisam de estar num grupo com a permissão de aprovação da etapa em que trabalham, e o documento tem de lhes estar atribuído. Veja [Grupos, usuários e permissões](../../../groups-users-and-permissions/README.md).
* Decida se precisa de uma segunda revisão independente.

## Ativar a aprovação

Abra **Configurações → Processamento de documentos → Tipos de documentos**, selecione o ícone de engrenagem no cartão do tipo de documento para abrir **Mais configurações** e expanda **Aprovação e Rejeição**. As alterações são guardadas quando você muda um interruptor; recarregue a página para verificar o que foi guardado.

| Configuração | O que faz |
| --- | --- |
| Aprovar antes de exportar | Exige uma decisão de aprovação antes de o documento seguir para a exportação. |
| Aprovar antes da exportação V2 | Usa a tela de aprovação mais recente. Com a V2 ativada, a tela **Pronto para aprovação** mostra um formulário de aprovação reconstruído que pode restringir campos para o aprovador. Deixe a V2 desativada para manter a tela de aprovação anterior. Veja [Status do documento](../../../../../../end-user-and-partner-section/end-user-section/dashboard/document-status.md) para saber onde um documento aguarda aprovação. |
| Segunda Aprovação | Adiciona uma segunda etapa de aprovação ao processo configurado. |
| [Histórico de aprovação](approval-history.md) | Mostra quem aprovou ou rejeitou o documento, quando e com que nota, na tela de aprovação e na validação de campos. |
| [Selo de aprovação](approval-stamp.md) | Coloca no documento, quando é aprovado, um selo com o nome do aprovador e a data. |

Os formulários que os revisores veem são desenhados no mesmo cartão; veja [Desenhar os formulários de aprovação](#desenhar-os-formulários-de-aprovação) abaixo.

{% hint style="warning" %}
Ativar a aprovação muda o percurso de todos os novos documentos deste tipo. Os documentos aguardam uma decisão até que um revisor autorizado atue, por isso confirme primeiro os revisores e as permissões. O histórico de aprovação, por si só, não prova que um documento chegou ao ERP.
{% endhint %}

<figure><img src="../../../../../../.gitbook/assets/admin-options-en-2322c0ba802b.png" alt="Configurações de aprovação guardadas no cartão Aprovação e Rejeição de um tipo de documento"><figcaption><p>Configurações de aprovação de um tipo de documento (captura de ecrã com a interface em inglês).</p></figcaption></figure>

## Verificar o processo com documentos de teste

Antes de usar o processo em documentos reais, passe um documento de teste por todas as etapas:

1. Dê ao primeiro e ao segundo revisor grupos separados, com a permissão da respetiva etapa, e atribua-lhes o documento.
2. Como primeiro revisor, verifique o documento, adicione uma nota e aprove. O documento deve continuar a aguardar a segunda aprovação, e esta conta não deve poder executar a segunda etapa.
3. Atribua o documento em espera ao segundo revisor, verifique-o e aprove com uma nota separada.
4. Abra o histórico de aprovação e confirme os dois revisores, as horas e as notas.
5. Rejeite outro documento de teste com um motivo e confirme essa decisão depois de recarregar. Primeira aprovação, segunda aprovação pendente e rejeição são resultados diferentes, e os valores da fatura devem permanecer inalterados após cada decisão.

<figure><img src="../../../../../../.gitbook/assets/admin-second-en-2322c0ba802b.png" alt="Histórico de aprovação com dois revisores diferentes e as respectivas notas de revisão"><figcaption><p>Dois revisores diferentes e as suas notas de revisão guardadas (captura de ecrã com a interface em inglês).</p></figcaption></figure>

## Desenhar os formulários de aprovação

Cada etapa de aprovação mostra o seu próprio formulário ao revisor. Desenhe o formulário antes de ativar a etapa, para que o revisor veja os campos certos na ordem certa.

Com **Aprovar antes de exportar** ativado, o painel mostra um link junto a cada etapa de aprovação. Selecione o link para abrir o construtor desse formulário:

| Link no painel | Junto a | Formulário que o revisor vê |
| --- | --- | --- |
| **DESIGN APPROVAL FORM** | **Aprovar antes de exportar** | O formulário de aprovação padrão de um documento que aguarda aprovação. |
| **DESIGN APPROVAL FORM V2** | **Aprovar antes da exportação V2** | O formulário de aprovação da tela de aprovação mais recente. |
| **DESIGN SECOND APPROVAL FORM** | **Segunda Aprovação** | O formulário da segunda etapa de aprovação. |
| **DESIGN IN REVIEW FORM** | linha própria, exibida enquanto **Aprovar antes de exportar** está ativado | O formulário que um revisor usa ao verificar um documento em revisão. |
| **DESIGN REJECT FORM** | linha própria | O formulário que um revisor usa para rejeitar um documento, para registrar um motivo. |

Um link só aparece quando a etapa correspondente está ativada. A linha **Design In Review Form** é exibida enquanto **Aprovar antes de exportar** estiver ativado; a linha **Design Reject Form** está sempre disponível no painel. O painel do exemplo acima tem **Aprovar antes de exportar** ativado, por isso já mostra o link **DESIGN APPROVAL FORM** e as linhas **Design In Review Form** e **Design Reject Form**:

<figure><img src="../../../../../../.gitbook/assets/approval-design-form-buttons-en-20261012.png" alt="Painel Aprovação e Rejeição com o link DESIGN APPROVAL FORM e as linhas Design In Review Form e Design Reject Form"><figcaption>As etapas de aprovação e os seus links Design (interface em inglês). Cada link abre o construtor de formulários dessa etapa.</figcaption></figure>

Selecionar um link abre o **construtor de formulários** desse formulário. É o mesmo construtor usado para os layouts de documentos: a barra superior começa com o seletor de origem de idioma (aqui **DEFAULT**), seguido de um selo colorido que indica o formulário que está a editar — **Approval**, **Review** ou **Reject**. O painel esquerdo tem três separadores:

- **Settings** (ícone de engrenagem) — controla o comportamento do formulário: **Show Tab Index** e **Auto generate tab index** para a ordem de tabulação, **Disable Extraction** e o **Validation time spent counter**.
- **Elements** — expanda **GROUPS**, **FIELDS** e **FORM ELEMENTS** e arraste o que precisar para a área de edição. **Fields** contém os campos do documento; **Form Elements** contém os controlos que coloca no formulário, como **Text**, **Label**, **Check Box**, **Horizontal Separator**, **Notes** e **Button**, bem como os controlos de aprovador **Document Approver** e **Second Approver**.
- **Properties** — selecione algo na área de edição para alterar o rótulo, o tamanho, a cor e outras definições.

A barra superior oferece ainda **Use default template** para descartar as suas alterações, **Edit JSON** para trabalhar diretamente na definição do formulário e **Save**. Guardar armazena o formulário apenas para essa etapa e tipo de documento, pelo que o formulário de aprovação, o de revisão e o de rejeição são mantidos separados e nenhum deles altera o layout do documento.

Veja [Navegar no Layout Builder](../../layout-manager/navigating-the-layout-manager.md) para um passeio pelos painéis e [Salvar e aplicar alterações](../../layout-manager/save-and-apply-changes.md) para saber o que a gravação faz.

## Páginas relacionadas

- [Grupos, usuários e permissões](../../../groups-users-and-permissions/README.md)
- [Histórico de aprovação](approval-history.md)
- [Selo de aprovação](approval-stamp.md)

**Quem dá a segunda aprovação?** · [Aprovação e fluxo de trabalho](../../../../../../practice/50-cases.md#set-5)
