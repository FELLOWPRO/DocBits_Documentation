---
description: "Referência de todas as ações de linha do painel: o ícone de duplicados e cada entrada do menu Ações, com finalidade, efeito, visibilidade e riscos."
---

# Ações de linha

A coluna **Ações** do painel contém duas coisas para cada documento: um ícone que indica possíveis duplicados e o menu de três pontos **Ações**. Esta página explica cada entrada: para que serve, o que faz exatamente ao documento, quem a vê e o que deve ter em atenção.

As entradas que vê dependem das suas permissões, do estado do documento, das definições da organização e dos módulos ativos. Uma entrada que não se aplica a um documento não é apresentada. Se faltar uma entrada que esperava, verifique primeiro as condições da tabela abaixo e depois fale com o administrador.

<!-- screenshots pending: duplicate panel, restart workflows confirmation, workflow log panel, e-invoice download options -->

<figure><img src="../../../.gitbook/assets/row-actions-menu-0101-pt.png" alt="Ações de uma fatura em PDF que aguarda validação" width="248"><figcaption><p>Abra o menu de três pontos na linha da fatura. Estão disponíveis dez ações. As opções de fluxo de trabalho dependem das condições descritas mais abaixo.</p></figcaption></figure>

## Todas as entradas num relance

| Entrada | O que faz | Apresentada quando |
| --- | --- | --- |
| Ícone de duplicados (laranja) | Abre o painel de duplicados para comparar documentos relacionados. Não altera nada. | O documento tem possíveis duplicados. |
| **Validar** | Abre o documento no ecrã de validação. | Pode editar o documento e este não está em processamento, num fluxo de trabalho, a reiniciar, concluído, num estado de erro nem a aguardar confirmação da qualidade. |
| **Atribuir a** | Atribui o documento a um utilizador ou grupo. | Pode atualizar o documento, este não está concluído, num fluxo de trabalho, em processamento nem a reiniciar, e a definição **Atribuir a** permite-o. |
| **Fluxo de documentos** | Mostra as etapas de processamento como cartões numerados. | Sempre. |
| **Download** | Guarda o ficheiro original. | Pode ver o documento e este não está em processamento nem a reiniciar. |
| **Baixar arquivos de visualização** | Guarda o PDF de pré-visualização legível de um documento eletrónico. | O documento tem um ficheiro de pré-visualização. |
| **Reiniciar** | Processa o documento novamente a partir do ficheiro original. Descarta os dados extraídos. | Administradores ou utilizadores a quem a definição **Reiniciar** o permite, consoante o estado. |
| **Reiniciar com páginas** | Como **Reiniciar**, limitado às primeiras páginas. | Igual a **Reiniciar**, mas não enquanto o documento aguarda confirmação da qualidade. |
| **Reiniciar fluxos de trabalho** | Executa novamente os fluxos de trabalho do estado atual. Mantém todos os dados. | Administradores, com Fluxos de trabalho ativados, e apenas em determinados estados. |
| **Registros de documentos** | Mostra o histórico registado do documento. | Sempre. |
| **Registros de fluxo de trabalho** | Mostra as execuções de fluxos de trabalho do documento. | Administradores, com Fluxos de trabalho ativados. |
| **Registros de execução de regras** | Mostra o que as regras fizeram ao documento. | Administradores, e o tipo de documento utiliza uma função de regras. |
| **Analisar** | Abre a análise do assistente ao documento. | O **Assistente de validação** está ativado. |
| **Excluir** | Elimina o documento após confirmação. | Pode eliminá-lo e este não está concluído, exportado, num fluxo de trabalho, em processamento nem a reiniciar. |

Outras entradas só aparecem em situações especiais; consulte [Entradas condicionais](#entradas-condicionais).

## Mostrar duplicados (ícone laranja)

**Finalidade:** verificar se um documento já foi importado ou introduzido anteriormente.

O ícone laranja de duplicados aparece junto ao menu Ações de um documento com possíveis duplicados. A sua dica de ferramenta indica **Mostrar duplicados**. Selecione-o para abrir o painel de duplicados abaixo da tabela e comparar os documentos relacionados. O ícone apenas apresenta informação e não altera nenhum documento.

A forma como o DocBits encontra duplicados é definida por tipo de documento; consulte [Detecção de duplicatas](../../../administration-and-setup/settings/global-settings/document-types/more-settings/duplicate-document-handling.md). O ícone é um controlo diferente do ponto de exclamação vermelho a seguir ao menu, que indica que o documento precisa de ser reiniciado.

<figure><img src="../../../.gitbook/assets/row-actions-dup-0102-pt.png" alt="Possível duplicado com o nome do ficheiro, o número de páginas, a data de importação e o estado" width="638"><figcaption><p>Compare o ficheiro apresentado com o documento selecionado. Um resultado por si só não confirma que se trata de um duplicado.</p></figcaption></figure>

## Validar

**Finalidade:** rever e corrigir o documento.

**Validar** abre o documento no ecrã de validação, exatamente como ao selecionar a sua linha. Vê a entrada quando pode editar o documento e o respetivo estado o permite. Não é oferecida para documentos em processamento, num fluxo de trabalho, a reiniciar, concluídos, num estado de erro ou a aguardar confirmação da qualidade.

## Atribuir a

**Finalidade:** entregar um documento à pessoa ou à equipa que o deve processar.

**Atribuir a** abre uma caixa de diálogo. Se quiser, selecione primeiro uma suborganização, escolha se o documento vai para um **Utilizador** ou um **Grupo**, selecione depois o utilizador ou o grupo e confirme. A lista é atualizada em seguida.

Vê a entrada se pode atualizar o documento, se este não estiver concluído, num fluxo de trabalho, em processamento nem a reiniciar, e se a definição **Atribuir a** da sua organização o permitir: **Apenas para Admin** (apenas administradores, o valor predefinido) ou **Todos os usuários**. Consulte [Painel (definições)](../../../administration-and-setup/settings/global-settings/dashboard/README.md).

<figure><img src="../../../.gitbook/assets/row-actions-assign-0101-pt.png" alt="Seleção da suborganização e do destinatário" width="400"><figcaption><p>Escolha um utilizador ou um grupo. Confirme o destinatário antes de guardar.</p></figcaption></figure>

## Fluxo de documentos

**Finalidade:** perceber por que etapas de processamento um documento passou e onde ficou parado.

**Fluxo de documentos** está disponível para todos os documentos e abre o histórico de processamento numa página própria, com cartões numerados que mostram módulo, estado, duração e registos de cada etapa. Consulte [Fluxo do documento](document-flow.md) para saber como ler os cartões.

<figure><img src="../../../.gitbook/assets/row-actions-flow-0101-pt.png" alt="Progresso da fatura no fluxo de documentos" width="320"><figcaption><p>Dos 15 passos, 12 estão concluídos e 3 estão em espera. Por isso, o progresso é de 80%.</p></figcaption></figure>

## Download

**Finalidade:** recuperar o ficheiro original.

**Download** guarda o ficheiro original do documento. É apresentado se pode ver o documento e este não está em processamento nem a reiniciar. Outras entradas, como **Download ZUGFeRD**, **Download Peppol** ou **Download annotated**, só aparecem quando o documento tem esse formato; consulte [Entradas condicionais](#entradas-condicionais).

## Baixar arquivos de visualização

**Finalidade:** ler um documento eletrónico (por exemplo, uma fatura eletrónica) numa forma legível.

**Baixar arquivos de visualização** guarda o PDF de pré-visualização legível que o DocBits criou para um documento eletrónico. A entrada só é apresentada para documentos que tenham esse ficheiro de pré-visualização; documentos digitalizados ou PDF simples normalmente não o têm.

<figure><img src="../../../.gitbook/assets/row-actions-xml-0102-pt.png" alt="Menu de ações de uma fatura XML com duas opções de download" width="246"><figcaption><p>Selecione “Download” para guardar o ficheiro XML original. Para ler a fatura em PDF, selecione “Baixar arquivos de visualização”.</p></figcaption></figure>

## Reiniciar

**Finalidade:** processar um documento novamente de raiz, por exemplo depois de alterar definições que afetam a extração ou quando o processamento terminou com erro.

**Reiniciar** processa o documento novamente a partir do ficheiro original. O DocBits descarta os dados extraídos, o estado da correspondência com encomendas, os avisos, a atribuição de grupo e o registo de exportação do documento e executa todo o processamento de novo. As correções que fez não são mantidas.

**Quem vê a entrada:** administradores ou outros utilizadores, se a definição **Reiniciar** da organização o permitir (**Apenas para Admin**, **Apenas Admin e Atribuído**, **Todos os usuários**) e se puderem atualizar o documento. Para utilizadores que não são administradores, o estado tem de ser **Pronto para validação**, um estado de erro ou **Erro de exportação**, ou o documento está assinalado como exigindo reinício. Os documentos concluídos não podem ser reiniciados.

**Limites:** um documento que já está a ser processado não pode ser reiniciado, a menos que esteja assinalado como exigindo reinício. Se a sua organização bloqueia os documentos concluídos, um documento bloqueado é recusado. Um documento que aguarda confirmação da qualidade é apenas confirmado, não é extraído novamente.

{% hint style="warning" %}
Reiniciar descarta os dados extraídos e as suas correções. Verifique primeiro as mensagens de processamento (consulte [Fluxo do documento](document-flow.md)) e utilize [Reiniciar fluxos de trabalho](#reiniciar-fluxos-de-trabalho) se apenas os fluxos de trabalho precisarem de ser executados novamente.
{% endhint %}

## Reiniciar com páginas

**Finalidade:** processar apenas as primeiras páginas de um documento muito longo, ou todas as páginas de um documento que ficou cortado.

**Reiniciar com páginas** faz o mesmo que **Reiniciar**, mas pergunta primeiro quantas páginas processar. Escolha **Todas as páginas** para processar o ficheiro completo. Se escolher **Variam de**, introduza a última página no campo da direita. O processamento começa sempre na página 1 e termina por predefinição na página 5. Selecione **Reiniciar**. O documento é processado novamente a partir do ficheiro original, apenas com as páginas até esse número. O limite fica guardado no documento, pelo que os reinícios simples seguintes o mantêm até escolher **Todas as páginas**. Os valores inválidos são recusados.

Aplicam-se as mesmas regras de visibilidade de **Reiniciar**, e a entrada não está disponível enquanto o documento aguarda confirmação da qualidade. Aplica-se o mesmo aviso sobre os dados descartados.

<figure><img src="../../../.gitbook/assets/row-actions-range-0101-pt.png" alt="Intervalo limitado à primeira página" width="420"><figcaption><p>O intervalo começa sempre na página 1. Para processar apenas essa página, introduza 1 no campo da direita.</p></figcaption></figure>

<figure><img src="../../../.gitbook/assets/row-actions-all-0101-pt.png" alt="Todas as páginas selecionadas" width="420"><figcaption><p>Selecione todas as páginas para remover o limite anterior no próximo reinício.</p></figcaption></figure>

## Reiniciar fluxos de trabalho

**Finalidade:** executar novamente os fluxos de trabalho de um documento sem o extrair outra vez.

**Reiniciar fluxos de trabalho** mantém os dados capturados tal como estão. Os fluxos de trabalho que pertencem ao estado atual do documento são executados novamente. Uma caixa de diálogo de confirmação mostra quantos documentos são afetados; depois, uma mensagem indica quantos fluxos de trabalho foram iniciados, ignorados ou falharam. Um documento conta como falhado se nenhum fluxo de trabalho pôde ser executado, por exemplo enquanto se aplica um período de espera ou um limite de execução.

É apresentada aos administradores se os Fluxos de trabalho estiverem ativados, e apenas para documentos que aguardam revisão ou aprovação, que foram rejeitados ou que estão num estado de erro. Os documentos exportados são excluídos de propósito, para evitar exportar duas vezes. Os resultados aparecem em [Registos do Fluxo de Trabalho](../../../administration-and-setup/workflow/workflow-logs.md).

Em **Todos os fluxos de trabalho correspondentes**, desmarque os fluxos que pretende excluir do reinício. Antes de confirmar, verifique o número de fluxos indicado no botão. Selecione **Cancelar** para fechar a janela sem reiniciar nenhum fluxo.

<figure><img src="../../../.gitbook/assets/row-actions-bulk-0102-pt.png" alt="Dois fluxos de trabalho selecionados para uma fatura, «Aprovação da fatura» e «Verificar o prazo de pagamento»" width="560"><figcaption><p>Neste exemplo, o número 1 na pergunta indica que selecionou um documento. O número 2 no botão indica quantos fluxos de trabalho vão ser reiniciados.</p></figcaption></figure>

## Registros de documentos

**Finalidade:** ver o que aconteceu a um documento e quem alterou o seu estado.

**Registros de documentos** abre uma janela com as entradas registadas (**Modificado Por/Em**, **Descrição**, **Status Anterior**, **Status Atual**). Consulte [Registros de documentos](README.md#registros-de-documentos) no guia do painel para os pormenores da janela. A entrada é sempre apresentada.

<figure><img src="../../../.gitbook/assets/row-actions-logs-0101-pt.png" alt="Cabeçalhos do registo do documento" width="800"><figcaption><p>Compare as duas últimas colunas para identificar a mudança de estado. À esquerda pode ver quem fez a alteração, a data e a descrição.</p></figcaption></figure>

## Registros de fluxo de trabalho

**Finalidade:** verificar que fluxos de trabalho foram executados para o documento e com que resultado.

**Registros de fluxo de trabalho** abre um painel lateral junto à tabela com as execuções de fluxos de trabalho do documento; pode ser aberto como página completa. É apresentado aos administradores quando os Fluxos de trabalho estão ativados. Consulte [Registos do Fluxo de Trabalho](../../../administration-and-setup/workflow/workflow-logs.md).

<figure><img src="../../../.gitbook/assets/row-actions-logs-0102-pt.png" alt="Execução bem-sucedida de «Aprovação da fatura» com data, hora e duração" width="635"><figcaption><p>O visto verde indica que o fluxo de trabalho foi concluído com êxito. Selecione a seta à esquerda do nome para ver os detalhes desta execução.</p></figcaption></figure>

## Registros de execução de regras

**Finalidade:** perceber por que uma regra de validação, de transformação ou de seleção de layout foi acionada, alterou um valor ou ficou em silêncio.

**Registros de execução de regras** abre o registo de regras do documento numa caixa de diálogo em ecrã completo; o documento e o respetivo tipo de documento já vêm preenchidos. A vista é só de leitura. É apresentado aos administradores quando o tipo de documento utiliza Gerir layouts, Regras de transformação ou Regras de validação personalizadas. Consulte [Registos de Execução de Regras](../../../administration-and-setup/settings/global-settings/document-types/rule-execution-logs.md).

<figure><img src="../../../.gitbook/assets/row-actions-rules-0101-pt.png" alt="Filtros de execução das regras" width="508"><figcaption><p>Escolha o tipo de regra e verifique se a regra foi executada e com que resultado.</p></figcaption></figure>

## Analisar

**Finalidade:** obter uma explicação de como o documento foi processado, incluindo os tempos.

**Analisar** abre a análise do assistente ao documento num painel junto à tabela; em janelas estreitas o painel sobrepõe-se à tabela. Se selecionar **Analisar** novamente para o mesmo documento, a análise recomeça. A entrada está disponível quando um administrador ativou o **Assistente de validação** em **Configurações → Organização e Acesso → Informações da empresa → Assistentes**; consulte [Informações da empresa](../../../administration-and-setup/settings/global-settings/company-information/README.md). A mesma análise abre-se a partir da janela do estado. Se não foram registados tempos de processamento para o documento, o painel indica-o.

<figure><img src="../../../.gitbook/assets/row-actions-analysis-0101-pt.png" alt="Duração de cada fase de processamento" width="380"><figcaption><p>A extração demorou 4,46 segundos. Os tempos de espera aparecem em separado. Algumas fases técnicas têm nomes em inglês.</p></figcaption></figure>

## Excluir

**Finalidade:** remover documentos de que não precisa, como carregamentos de teste ou duplicados.

**Excluir** remove o documento do painel depois de confirmar o aviso **Document will be deleted**. Precisa da permissão para eliminar o documento. Os documentos já exportados ou concluídos, e os documentos que estão a ser processados (em execução, num fluxo de trabalho, a reiniciar), não podem ser eliminados.

A eliminação marca o documento como eliminado (eliminação lógica); consulte [Validade dos documentos](../../../administration-and-setup/settings/document-processing/documents-expiry.md) para saber durante quanto tempo os documentos eliminados são conservados. Se eliminar vários documentos de uma vez e alguns não puderem ser eliminados, uma mensagem indica os motivos.

<figure><img src="../../../.gitbook/assets/row-actions-delete-0101-pt.png" alt="Confirmação da eliminação do documento" width="470"><figcaption><p>Cancele a operação para manter o documento.</p></figcaption></figure>

## Entradas condicionais

Estas entradas só aparecem em situações especiais.

| Entrada | Apresentada quando | Efeito |
| --- | --- | --- |
| **Download ZUGFeRD**, **Download Peppol**, **Download annotated** | Aplicam-se as condições de **Download** e o documento tem esse formato. | Guarda o ficheiro nesse formato. |
| **Go to export** | O documento tem um resultado de exportação com um endereço. | Abre o endereço da exportação num novo separador do navegador. |
| **Restart export** | Pode atualizar o documento e o seu estado é **Erro de exportação** ou está assinalado como exigindo reinício. | Inicia a exportação novamente. |
| **Retry failed export** | Estado **Erro de exportação**. | Repete a exportação apenas para os destinos que falharam. |
| **Return to validation** | É administrador e a opção da organização **Voltar à Validação (Documentos Exportados)** está ativa. | Devolve um documento exportado à validação. |
| **Unarchive** | O documento está arquivado e pode atualizá-lo. | Restaura o documento do arquivo. |
| **Export history** | O estado é **Erro de exportação**, **Concluído** ou **Exportado**. | Mostra as tentativas de exportação do documento. |

Antes de repetir uma exportação várias vezes, leia primeiro o erro de exportação; a causa costuma estar no mapeamento ou no sistema recetor.

## Páginas relacionadas

* [Painel](README.md)
* [Estado dos documentos](document-status.md)
* [Fluxo do documento](document-flow.md)
