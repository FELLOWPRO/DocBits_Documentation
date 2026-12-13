# Infraestrutura

A página **Infrastructure** dá aos administradores uma visão só de leitura de onde cada parte da plataforma é executada (EU ou US), de como um documento percorre o DocBits e de se o processamento está saudável. Nada nesta página é configurado aqui; as únicas ações são ligações para as páginas onde altera algo (**Activate**, **Edit**) e os botões **Refresh** ou **Retry**.

> **Acesso:** Infrastructure é uma página apenas para administradores. Abra **Settings → Organization & Access → Infrastructure**.

A página tem seis abas. **Document flow** abre por predefinição. Cada aba pode ser aberta diretamente através de uma ligação, para que outras páginas de configurações o possam enviar para o local certo.

| Aba | Responde a |
|-----|---------|
| **Document flow** | Como viaja um documento pelo DocBits e que etapas opcionais estão ativas para a sua organização? |
| **Import channels** | Que pastas FTP e caixas de e-mail alimentam a sua organização com documentos? |
| **Search index** | O índice de pesquisa está ativo e quantos dos seus documentos estão indexados? |
| **Architecture** | Onde é executado cada componente e os críticos estão saudáveis? (Anteriormente chamada **Topology**.) |
| **Processing** | As etapas do processamento de documentos estão a ser executadas e o trabalho está a acumular-se? |
| **Scheduled Tasks** | As tarefas de fundo recorrentes são acionadas dentro do prazo? |

## Document flow

<figure><img src="../../.gitbook/assets/infrastructure-document-flow-20261207-pt.png" alt="Diagrama do fluxo de documentos da caixa de entrada de e-mail, da pasta FTP e do envio para a Web, passando por API, OCR, Extração, Correspondência de PO, Contabilidade Automática e Exportação, com a barra de armazenamento de dados"><figcaption><p>A aba Fluxo de documentos.</p></figcaption></figure>

A aba **Document flow** mostra um diagrama estático do caminho que um documento percorre. Não é animado.

* **Entrada:** **Email inbox**, **FTP folder** e **Web upload**. Email e FTP mostram um contador como «2 of 3 active», ou «not set up», e um selo de região; clicar neles abre **Import channels**. O Web upload está sempre ativo.
* **Etapas:** API, OCR, Extraction, PO Matching, Auto Accounting e Export.
* **Armazenamentos de dados:** uma barra por baixo mostra **Database** e **File storage**.

PO Matching e Auto Accounting são opcionais. Cada um tem um selo **Active** ou **Inactive**. Uma etapa inativa fica cinzenta e oferece uma ligação **Activate**: para PO Matching leva a **Document Types**, para Auto Accounting às configurações do módulo **Order & Finance**.

## Import channels

<figure><img src="../../.gitbook/assets/infrastructure-import-channels-20261207-pt.png" alt="Aba Canais de importação com o interruptor Pasta FTP, o aviso de região e uma fonte inativa"><figcaption><p>A aba Canais de importação com as pastas FTP.</p></figcaption></figure>

A aba **Import channels** lista as fontes que alimentam a sua organização. Use o interruptor no topo para mostrar **FTP folder** ou **Email inbox**. O botão **Edit** abre as configurações de importação, onde as altera.

* **FTP folder:** um aviso de região indica se o destino FTP é executado na região da sua organização e nomeia o host do destino. Por baixo, cada fonte mostra o seu tipo e URL do servidor, um selo **Active** ou **Inactive**, o diretório de importação, o diretório de arquivo, se as subpastas estão incluídas e uma substituição de região, se estiver definida. As credenciais nunca são mostradas.
* **Email inbox:** cada caixa de correio mostra o seu endereço, protocolo, pasta, se é uma caixa de correio partilhada e um selo **Active** ou **Inactive**.

Se nada estiver configurado, a aba indica-o. Se o carregamento falhar, use **Retry**.

## Search index

A aba **Search index** mostra até que ponto os seus documentos estão indexados para pesquisa.

* Se o módulo de pesquisa de texto completo estiver desligado, um aviso indica que não está ativo e oferece **Activate**, que leva às configurações do módulo **Dashboards & Analytics**.
* Caso contrário, a aba mostra o caminho da base de dados até ao índice de pesquisa com selos de região e três barras de cobertura: **slim**, **text** e **vector**. Cada barra compara os documentos indexados com os documentos na base de dados e mostra uma percentagem. A barra vector indica **off** quando a pesquisa vetorial não está ativada para a sua organização.
* Aparece uma nota quando a base de dados e o índice de pesquisa são executados em regiões diferentes. Use **Retry** se o carregamento falhar.

## Architecture

<figure><img src="../../.gitbook/assets/infrastructure-architecture-20261207-pt.png" alt="Aba Arquitetura com as faixas de componentes, os selos de região e os pontos de estado"><figcaption><p>A aba Arquitetura.</p></figcaption></figure>

A aba **Architecture** desenha a plataforma como faixas de cartões de componentes: Edge / Web, Core API, Import, Background Services, Modules, Data e Authentication. As setas mostram as ligações entre os cartões. Não há comutador de vista nem controlo de reprodução ao vivo; o diagrama é um instantâneo tirado quando abre a aba.

Um aviso acima do diagrama resume a verificação de regiões:

* **Green**: todos os componentes são executados na região da sua organização e o aviso indica essa região (por exemplo **EU**). Não é mostrado enquanto existir um aviso de advertência.
* **Red**: um componente crítico é executado fora da região da sua organização («A component is in the WRONG region»).
* **Amber**: **Cross-region (non-blocking)** indica componentes não críticos que estão noutra região. Trata-se de uma diferença de região, não de uma falha.

Cada cartão mostra o nome do componente e um selo de região, com o host numa dica. Os componentes críticos (Database, Cache/Queue e Search Store) mostram também um ponto de estado: verde com a latência em milissegundos quando o componente responde, vermelho quando não responde.

| Selo | Significado |
|-------|---------|
| **EU ✓** / **US ✓** | O componente é executado na região da sua organização. |
| **SHARED** | Um componente global como o CDN, sem uma região única. É o esperado. |
| **EU ⓘ** / **US ⓘ** | O componente é executado noutra região e é comunicado como aviso. |
| **EU ⚠** / **US ⚠** | O componente é executado noutra região e é comunicado como erro. Comunique-o ao suporte. |
| **N/A** | A região deste componente não é conhecida. |

### Módulos opcionais

Os cartões de Full-Text Search, DocFlow, Auto-Accounting e DocNet têm um selo **Active** ou **Inactive**. Um módulo inativo oferece **Activate**, que leva às configurações do módulo: **Dashboards & Analytics** para Full-Text Search, **Document Integration** para DocFlow e DocNet, e **Order & Finance** para Auto-Accounting. PO Matching aparece apenas na aba **Document flow**.

## Processing

<figure><img src="../../.gitbook/assets/infrastructure-processing-20261207-pt.png" alt="Aba Processamento com as etapas, as últimas execuções e os selos de estado"><figcaption><p>A aba Processamento.</p></figcaption></figure>

A aba **Processing** mostra quando cada etapa do processamento de documentos foi executada pela última vez para a sua organização. **Refresh** recarrega os valores.

| Coluna | Descrição |
|--------|-------------|
| **Process** | A etapa de processamento: Document Processing, OCR, TR-OCR, Barcode Split, Barcode Extraction, Extraction e PO Match. Uma etapa só é listada quando tem dados. |
| **Last run** | Há quanto tempo a etapa foi executada pela última vez. Passe o cursor por cima para ver o registo de data e hora exato. **Never run yet** significa que nenhum documento chegou ainda a esta etapa. |
| **Status** | Um ou mais selos (ver abaixo). |

Os selos de estado são sinais independentes, e os números contam tarefas:

* **Errors (N)** a vermelho: `N` tarefas falharam nesta etapa nas últimas 24 horas.
* **In progress (N)** a âmbar: `N` tarefas estão abertas (pendentes ou iniciadas), independentemente da idade. As tarefas bloqueadas há muito tempo estão incluídas, pelo que um número persistentemente alto merece investigação.
* **OK** a verde: sem erros nas últimas 24 horas e sem tarefas abertas.

Como os erros e as tarefas abertas são contados em separado, uma etapa pode mostrar ambos os selos ao mesmo tempo.

## Scheduled Tasks

<figure><img src="../../.gitbook/assets/infrastructure-scheduled-tasks-20261207-pt.png" alt="Aba Tarefas Agendadas com a lista das tarefas em segundo plano, a última execução e o estado"><figcaption><p>A aba Tarefas Agendadas.</p></figcaption></figure>

A aba **Scheduled Tasks** lista as tarefas de fundo recorrentes que mantêm o DocBits a funcionar, por exemplo atualizações de cache, alertas de estado, tempos limite de documentos e sincronizações de saída. Estas tarefas pertencem a toda a instância do DocBits, não à sua organização, pelo que a lista é a mesma para todas as organizações nela. **Refresh** recarrega os valores.

| Coluna | Descrição |
|--------|-------------|
| **Task** | O nome da tarefa agendada, com os separadores substituídos por espaços. |
| **Last run** | Há quanto tempo foi executada pela última vez. Passe o cursor por cima para ver o registo de data e hora exato. **Never run yet** significa que ainda não foi acionada. |
| **Status** | Estado do agendamento (ver abaixo). |

| Estado | Significado |
|--------|---------|
| **On schedule** (verde) | A tarefa é executada no intervalo esperado. |
| **Delayed** (vermelho) | A próxima execução está atrasada. Investigue ou comunique ao suporte. |
| **Unknown** (cinzento) | Não foi possível determinar o estado do agendamento. |

**Guias relacionados** · [Fluxo do documento](../../end-user-and-partner-section/end-user-section/dashboard/document-flow.md) · [Infraestrutura Infor](../../overview-and-basics/infor-infrastructure.md)
