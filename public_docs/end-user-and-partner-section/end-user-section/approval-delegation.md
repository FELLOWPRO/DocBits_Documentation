# Delegação no fluxo de trabalho de aprovação

Durante a sua ausência, outra pessoa pode aprovar documentos em seu nome. Os documentos continuam atribuídos a si. Pode continuar a aprová-los pessoalmente.

## Aceder às delegações

Abra **Delegações** na barra lateral para aceder diretamente a **Minha delegação**. Para os responsáveis de equipa e os administradores, o grupo **Delegações** contém duas entradas, **Minha delegação** e **Minha equipe**. Quando a barra lateral está recolhida, um único ícone abre o submenu.

Utilize a pesquisa `/sitemap?q=Vertretung` para encontrar as páginas disponíveis para o seu perfil. Se a entrada não aparecer, pergunte ao administrador da sua organização se a funcionalidade está ativada.

![Delegações na barra lateral recolhida com o submenu aberto](../../.gitbook/assets/approval-delegation/approval-delegation-menu-entry-de.png)

## Planear a sua substituição

1. Em **Minha delegação**, selecione o botão **Configurar delegação**. O campo **Pessoa representada** tem o valor fixo **Você**.
2. Escolha dias completos ou indique as horas de início e fim no fuso horário apresentado. Para dias completos, o último dia está incluído. As datas seguem o formato da sua conta.
3. Em **Delegar**, pesquise pelo nome e selecione uma pessoa disponível.
4. Na pré-visualização, verifique quantas aprovações pendentes que a pessoa escolhida pode tratar. O DocBits volta a verificar as permissões no momento da aprovação.
5. Guarde a substituição. Termina automaticamente no momento escolhido.

![Nova delegação com aviso por e-mail ativo](../../.gitbook/assets/approval-delegation/approval-delegation-dialog-preview-de.png)

Uma substituição pode começar assim que a anterior terminar. Se houver sobreposição, abra a substituição existente ou ajuste os horários.

Pode indicar uma pessoa de reserva. Essa pessoa só assume a função quando ativar a substituição de reserva. A nota de passagem de tarefas anterior é então eliminada.

### Avisos e comentários

Em **Minha delegação**, encontra o cartão **Avisos**. Um ponto na barra lateral indica que há avisos por ler. Não existe um sino específico para as delegações.

{% hint style="info" %}
Para avisar a pessoa que o substitui, ative a opção de e-mail antes de guardar. Está desativada por predefinição. A pessoa recebe uma mensagem ao guardar e um lembrete no primeiro dia. Ambos podem incluir o seu comentário. Se a delegação começar hoje, ambas as mensagens podem chegar hoje.
{% endhint %}

### Alterar ou revogar uma delegação

Abra a entrada no calendário. Selecione **Editar deputado** para ajustar o período. Se regressar mais cedo, selecione **Revogar o mandato**. A pessoa representada, o atual responsável da sua equipa e os administradores da organização podem gerir a regra. O substituto não pode alterá-la nem revogá-la.

## Aprovar em nome de outras pessoas

{% hint style="info" %}
Passe o cursor sobre o ícone laranja de delegação no painel para ver quem está a substituir. Clique para ver apenas as aprovações pendentes que pode tratar em nome dessas pessoas. Volte a clicar para remover o filtro. Se todas as delegações começarem mais tarde, o ícone fica cinzento. Clique no ícone para filtrar a lista no painel. A lista fica vazia até ao início da primeira delegação. Use o menu lateral para gerir as delegações. O número no ícone indica quantas aprovações pode tratar. Se substituir várias pessoas, clique no ícone e escolha uma pessoa ou todas.
{% endhint %}

![Painel filtrado por duas pessoas](../../.gitbook/assets/approval-delegation/approval-delegation-inbox-for-others-de.png)

1. Abra o documento com a sua própria conta. No formulário de aprovação, verifique em nome de quem está a agir e em que nível.
2. Verifique o documento. Como substituto, só pode utilizar **Aprovar** e **Aprovar e corrigir**. As opções **Rejeitar**, **Segurar** e **Rejeitar e corrigir** estão excluídas.
3. Consulte o histórico de aprovações. O histórico indica que foi quem tomou a decisão e indica em nome de quem aprovou o documento.

![Histórico de aprovações com o substituto e a pessoa representada](../../.gitbook/assets/approval-delegation/approval-delegation-history-de.png)

### Quando a delegação não se aplica

* Só é possível delegar passos atribuídos individualmente. Um passo atribuído a um grupo continua a cargo do grupo, mesmo que também esteja indicada uma pessoa.
* A pessoa representada tem de ter autorização para aprovar o passo. Precisa de autorização para o mesmo nível e o mesmo tipo de documento. Não pode transferir a delegação para outra pessoa.
* O servidor aplica a **regra dos quatro olhos**. Se já tomou uma decisão na mesma ronda de aprovação deste documento, não pode aprovar outro passo como substituto. Depois de aprovar como substituto, também não pode voltar a decidir em nome próprio nessa ronda.
* Se o servidor não conseguir verificar um limite de montante ou uma moeda, não permite a aprovação por delegação. Atualmente, o servidor não lê esses valores no momento da decisão. Por isso, as regras com uma destas restrições não abrangem **nenhum documento**.

{% hint style="warning" %}
Numa vista em cache, uma nova delegação poderá só ficar visível quando a cache expirar. Nessa altura, volte a carregar a vista. Não foi confirmado um tempo de espera fixo.
{% endhint %}

## Designar um substituto para um membro da equipa

1. Abra **Delegações > Minha equipe > Calendário**. Os responsáveis de equipa veem o seu ramo da hierarquia e os administradores da organização veem toda a organização. O calendário abrange quatro semanas.
2. Pesquise pelo nome ou selecione um responsável em **Escopo**. O calendário apresenta o ramo desse responsável. Utilize **Status** para filtrar, por exemplo, as pessoas com ou sem substituto.
3. Selecione o primeiro dia na linha da pessoa. Defina o período e escolha o substituto. Selecione **Ative agora** ou, para começar mais tarde, **Cronograma para …**.

![Calendário de equipa de quatro semanas com filtros de âmbito e estado](../../.gitbook/assets/approval-delegation/approval-delegation-team-calendar-de.png)

{% hint style="warning" %}
**Sem representante** não implica automaticamente **Descoberto hoje**. Só existe uma falha de cobertura se a ausência da pessoa estiver confirmada para hoje e não houver uma substituição efetiva. Atualmente, não há nenhuma fonte de dados sobre ausências ligada ao ambiente de produção. Sem estes dados, a vista de falhas de cobertura não apresenta casos. Verifique pessoalmente as ausências conhecidas no calendário.
{% endhint %}

## Configurar a delegação para a sua organização

Só os administradores da organização podem ativar e desativar a funcionalidade. Por predefinição, está desativada.

1. Abra **Configurações > Informações da empresa**.
2. Abra a secção **Delegação no fluxo de trabalho de aprovação** e ative **Habilitar delegações**.

![Interruptor das delegações nas informações da empresa](../../.gitbook/assets/approval-delegation/approval-delegation-admin-switch-de.png)

Ao desativar a funcionalidade, as entradas de menu e as páginas desaparecem. As regras guardadas mantêm-se. O DocBits volta a verificar as aprovações como antes da ativação. Ninguém pode voltar a aprovar como substituto enquanto a funcionalidade estiver desativada.

### Editar a hierarquia no organograma

Como administrador da organização, abra **Delegações > Minha equipe > Organograma > Cartas**. A atribuição permite ao responsável gerir as delegações da sua equipa. Não concede acesso a documentos nem permissões de aprovação.

Se a sua organização tiver ativado o assistente de definições, pode abri-lo como administrador da organização na vista das suas delegações, na vista da equipa e no organograma. Pergunte como atribuir um responsável, utilizar sugestões de grupos ou importar um ficheiro CSV. Faça as alterações diretamente no organograma. Para partilhar dados da equipa com o assistente, selecione os indicadores ou a estrutura sem nomes.

* **Posicionar um cartão.** Arraste uma pessoa de **Sem gerente** para uma área livre do organigrama. Mova o cartão para a posição pretendida. O DocBits guarda a posição para a sua conta nesta organização. Para guardar a relação hierárquica da equipa, largue o cartão sobre o cartão do responsável.
* **Criar uma ligação.** Trace uma linha desde o ponto de ligação inferior do cartão do responsável até ao ponto superior do cartão do membro da equipa. Também pode começar na parte superior do cartão do membro da equipa e arrastar a linha até ao responsável.
* **Remover uma ligação.** Clique na linha e depois em **×**. Selecione **Desfazer** para restabelecer a ligação.
* **Atribuir pessoas.** Arraste uma pessoa de **Sem gerente** para o cartão do responsável. Para atribuir várias pessoas, marque os nomes, escolha **Atribuir seleção** e procure o responsável.

O DocBits rejeita atribuições que criem um ciclo, excedam a profundidade máxima da hierarquia ou atribuam a uma pessoa vários superiores diretos. As opções **Importar CSV** e **Sugestões de grupos** em **Criar uma organização** servem de ponto de partida. Verifique as atribuições antes de as aplicar.

![Organograma com pontos de ligação e pessoas sem superior](../../.gitbook/assets/approval-delegation/approval-delegation-orgchart-de.png)

## Páginas relacionadas

* [Aprovar ou rejeitar uma fatura](approve-or-reject-invoices.md)
* [Configurar e testar aprovações de faturas](../../administration-and-setup/settings/global-settings/document-types/more-settings/approval/README.md)
* [Opções de Configuração do Usuário](user-configuration-options.md)
