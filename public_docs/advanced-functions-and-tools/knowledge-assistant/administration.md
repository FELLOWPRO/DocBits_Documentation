# Administração

Em Definições, Organização, Funções, vê o estado de cada função. **Ativado:** a organização permite a função. **Desativado:** a função é oferecida, mas está desativada; verifique os pré-requisitos, depois um administrador pode ativá-la. **Ainda não disponível:** a função não é oferecida de momento no seu ambiente e não pode ser ativada. [Como trabalhar com vários agentes](multi-agent.md)

Esta página destina-se a administradores. Lista tudo o que configura para o Company Brain e onde o encontrar. Os membros sem direitos de administrador utilizam o Chat, as bases de conhecimento e os agentes que lhes disponibilizar.

## Ativar o Company Brain

1. Abra **Settings** → **Module** → **Document Integration**.
2. Localize o cartão **Company Brain** e ative-o.

A entrada **Company Brain** aparece então no menu à esquerda. O cartão indica também onde ficam as funções: «The functions of Company Brain (web search, skills, memory, knowledge graph and more) are set in the Company Brain settings, under Functions.» Um botão abre essas definições.

## O separador Organisation

Tudo o resto que define para toda a organização está em **Company Brain** → **Configurações** → **Organisation**. Apenas os administradores veem este separador. **My settings**, ao lado, contém as suas definições pessoais. Consulte [Aprovações e níveis de acesso](approvals.md).

O separador tem três partes: **Model Settings**, **Modelos da indústria** (**Industry templates**) e **Functions**.

### Model Settings

A lista mostra os modelos da sua organização por tipo: **Chat**, **Embedding**, **ReRank** e **Vision**. Os modelos padrão do DocBits são **DocBits Fast**, **DocBits Vision**, **DocBits Embedding** e **DocBits Reranker**. Pode acrescentar um modelo próprio com **Add Model**. Um modelo próprio vale para toda a organização, incluindo todas as suborganizações. Todos os membros o podem utilizar e ninguém consegue ler a chave. As perguntas e o conteúdo dos documentos seguem para o fornecedor desse modelo.

### Modelos da indústria

Nove cartões, um por setor. **Ligar** cria três bases de conhecimento e três agentes para toda a organização. Desligar remove de novo os agentes. As bases de conhecimento e os documentos mantêm-se. Consulte [Modelos setoriais](industry-templates/README.md).

<figure><img src="../../.gitbook/assets/cb-templates-pt.png" alt="Secção Modelos da indústria com os cartões Construção, Produtos químicos, Elétrica, Troca, Comida, Ciências da vida, Engenharia Mecânica, Legal and contracts e Transporte, cada um com a indicação Agentes 3 e bases de conhecimento 3 e um botão Ligar"><figcaption><p>Os nove modelos setoriais. Os cartões dos modelos desligados oferecem Ligar.</p></figcaption></figure>

### Functions

Algumas funções enviam dados para fora do DocBits ou são executadas fora da sua organização. Cada uma está desligada até a ligar, e a definição aplica-se a toda a organização, incluindo todas as suborganizações. As funções definem-se apenas aqui, não nas definições do módulo.

<figure><img src="../../.gitbook/assets/cb-functions-pt.png" alt="Secção Functions com interruptores para Web search, Web search without confirmation, Import from web addresses, Data sources e outras funções"><figcaption><p>As funções do Company Brain. Cada interruptor aplica-se a toda a organização.</p></figcaption></figure>

| Função | O que faz |
| --- | --- |
| **Pesquisa na Web** (Web search) | O assistente pode pesquisar na internet. Os textos de pesquisa saem do DocBits. Consulte [Ativar e controlar a pesquisa web](web-search-admin.md). |
| **Pesquisa na Web sem confirmação** (Web search without confirmation) | Um texto de pesquisa que provém da própria pergunta é enviado sem pedir confirmação. Exige que a pesquisa web esteja ativada. |
| **Importação de endereços da web** (Import from web addresses) | Podem ser adicionadas páginas de endereços web às bases de conhecimento. O DocBits obtém esses endereços na internet. |
| **Fontes de dados** (Data sources) | Ligue serviços externos como fonte de documentos. Há troca de dados com esses serviços. |
| **Sandbox de código** (Code sandbox) | O assistente executa código de programa num ambiente isolado e pode criar ficheiros com ele. |
| **Habilidades** (Skills) | Instalar e executar capacidades adicionais para o assistente. Provêm de fontes externas. Exige o code sandbox. |
| **Navegador local** (Local browser) | O assistente pode controlar um navegador num computador ligado e abrir páginas web nele. |
| **Memória** (Memory) | O assistente recorda pormenores sobre pessoas entre conversas e guarda-os. |
| **Entrada de voz** (Voice input) | A entrada falada é enviada a um serviço de voz e convertida em texto. |
| **Modelos próprios** (Own models) | Utilizar os seus próprios modelos de IA com a sua própria chave. |
| **Canais** (Channels) | Tornar o assistente acessível a partir do exterior, por exemplo através de serviços de chat. |
| **Serviços MCP** (MCP services) | Serviços de ferramentas externos que o assistente pode chamar. As perguntas e os dados são enviados a esses serviços. |
| **Imagens e documentos com figuras** (Images and documents with pictures) | As imagens das perguntas e dos documentos são enviadas ao serviço de IA da plataforma para serem descritas. As fotografias podem mostrar pessoas. |
| **Grafo de conhecimento** (Knowledge graph) | Entidades e relações são extraídas dos documentos com o modelo de IA e guardadas com a base de conhecimento. Necessário para as partes de contratos e para perguntas sobre o grafo. Consulte [Grafo de conhecimento](knowledge-graph.md). |
| **Importação automática de documentos do DocBits** (Automatic import of DocBits documents) | Os documentos dos tipos escolhidos são copiados para uma base de conhecimento quando atingem o estado escolhido. Eliminar um documento no DocBits remove a cópia. |
| **Invoice processing times** | O assistente pode consultar para onde foram os dias de uma fatura. Consulte [Configurar os tempos de processamento de faturas](invoice-processing-times-setup.md). |
| **Unit of measure reconciliation** | O assistente compara fatura, encomenda, receção de mercadorias e conhecimento de embarque linha a linha. Só leitura. Consulte [Configurar a reconciliação de unidades de medida](uom-reconcile-setup.md). |
| **Supply chain investigations** | Cinco ferramentas de investigação para alterações de encomendas, receção de mercadorias, prazos, reconciliação e qualidade de fornecedores. Apenas investigação, sem lançamentos. |

Alguns interruptores mostram **Ainda não disponível.** no seu ambiente. Essa função não é oferecida aí. Os modelos que adicionou só podem ser usados enquanto **Modelos próprios** (Own models) estiver em **Ativado**. Não prometemos a pesquisa na Web, os canais, o sandbox de código, as fontes de dados nem um canal ou uma ligação concretos para o seu ambiente; o ecrã Funções mostra o que a sua organização pode usar. No nosso ambiente de desenvolvimento, **Modelos próprios** mostrava, na última verificação, **Ativado**, e **Pesquisa na Web** (Web search), **Canais** (Channels), **Sandbox de código** (Code sandbox) e **Fontes de dados** (Data sources) mostravam **Ainda não disponível.**

<!-- Beleg: Oberfläche dev (Company Brain, Settings, Organisation, Functions), Stand 14.12.2026 (Ticket CORE-7990). Eigene Modelle An; Websuche, Kanäle, Code-Umgebung und Datenquellen Noch nicht verfügbar. Nicht als Zusage für andere Umgebungen formuliert. -->

## Suborganizações

Uma base de conhecimento pertence a uma suborganização. Isto mantém separados os documentos e as respostas entre as unidades de uma mesma organização.

* Na organização principal pode ler e atribuir, mas não é possível criar nem carregar nada. Crie bases de conhecimento e carregue documentos numa suborganização.
* As bases de conhecimento sem suborganização estão marcadas como **Organisation-wide** e são só de leitura na vista da suborganização. O aviso «organisation-wide knowledge bases without a sub-organisation, read-only in this view» tem o botão **Assign**. Um cartão oferece **Assign to sub-organisation**.
* Os agentes e as automações seguem a mesma atribuição. Um membro vê as bases de conhecimento, os agentes e as automações da suborganização em que trabalha.
* As funções e os modelos aplicam-se a toda a organização, incluindo todas as suborganizações.

## Funções dos utilizadores

* **Administrator:** ativa e desativa o módulo, os modelos setoriais e as funções, e define o limite do nível de acesso.
* **Contributor (função predefinida dos membros):** carrega, edita e elimina as suas próprias bases de conhecimento e cria novas.
* **Viewer:** lê e faz perguntas. Carregar, editar, eliminar, criar e descarregar estão bloqueados.

## Lista de verificação para começar

1. Ative o **Company Brain** em **Settings** → **Module** → **Document Integration**.
2. Abra **Company Brain** → **Configurações** → **Organisation** e ligue o modelo do seu setor.
3. Decida de que funções precisa. Deixe as restantes desligadas.
4. Verifique o **Nível de acesso mais alto** em **My settings** → **Assistant**.
5. Crie ou escolha uma suborganização e carregue os primeiros documentos.
6. Faça três perguntas cujas respostas conhece e uma sobre algo que não consta dos documentos.
