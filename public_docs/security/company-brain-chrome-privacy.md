# Política de privacidade do DocBits Company Brain para Chrome

Em vigor desde 17 de dezembro de 2026 · Versão 1.2.1

O DocBits Company Brain permite pesquisar na base de conhecimentos da sua organização, fazer perguntas e guardar excertos de páginas Web ou notas no painel lateral do Chrome. **Ao abrir o painel, a página que está a consultar não é enviada para o DocBits.** Cabe-lhe decidir o que pretende capturar. Antes de guardar, verifique a pré-visualização e o espaço de trabalho selecionado.

## O que acontece quando utiliza a extensão

- **Início de sessão.** Escolha Sandbox (Test), Prod (EU) ou Prod (US). Inicie sessão no site do DocBits. A extensão não recebe a sua palavra-passe. O Chrome devolve um código de autorização que a extensão troca por um token de acesso através de OAuth com PKCE. Para apresentar os conteúdos a que tem acesso, o DocBits trata os dados do perfil da sua conta, a informação sobre as organizações a que pertence, as suas permissões e os nomes e identificadores dos espaços de trabalho e das bases de conhecimentos.
- **Pesquisa e conversa.** Quando submete uma consulta, a extensão envia-a para o DocBits, juntamente com a indicação do espaço de trabalho e da base de conhecimentos que selecionou. No caso de perguntas, envia também o identificador da conversa e o modo de resposta. O DocBits pode utilizar mensagens anteriores e passagens relevantes para gerar uma resposta com indicação das fontes. As conversas podem ser armazenadas no servidor.
- **Excertos de páginas Web.** Quando solicita uma captura, a extensão lê temporariamente o título e o URL do separador ativo e, consoante a sua escolha, o texto selecionado, uma área da página ou o texto do artigo. Remove os parâmetros de consulta e os fragmentos dos URL capturados. Os títulos, os caminhos e o texto podem, ainda assim, conter dados pessoais. Ao guardar, são enviados para o DocBits o texto da pré-visualização, o título e a ligação à fonte, caso seja apresentada, ou o URL selecionado. Nas importações por URL, o servidor do DocBits solicita a página ao site de destino. O operador desse site recebe o caminho solicitado e o endereço de rede do servidor.
- **Notas.** Ao guardar uma nota, o título e o texto em Markdown são enviados para a base de conhecimentos selecionada. As pessoas com acesso a essa base podem encontrar e ler as notas e os excertos guardados.
- **Atalhos de teclado.** O Chrome transmite à extensão o comando acionado para abrir o painel, iniciar uma pergunta ou preparar um excerto. A extensão não monitoriza o histórico de navegação nem regista as teclas premidas nas páginas Web.

## Onde são tratados os dados

O filtro de IA opcional do Chrome seleciona parágrafos da pré-visualização no seu dispositivo. Não envia esse texto para um serviço remoto de IA. O DocBits processa as pesquisas, a indexação e as conversas nos seus servidores. Consoante a configuração da sua organização, os prestadores de serviços de alojamento, indexação e IA contratados podem tratar os conteúdos necessários para estas funções, incluindo perguntas, excertos e o contexto das conversas.

A extensão liga-se por HTTPS aos serviços de autenticação e de API do DocBits do ambiente selecionado. Estes serviços recebem dados de ligação, como o seu endereço IP e a hora do pedido, para prestar e proteger o serviço. O DocBits utiliza a infraestrutura da DigitalOcean em Frankfurt para o ambiente de produção da UE e em São Francisco para o dos EUA. Utilize apenas uma região aprovada pela sua organização e use dados de exemplo no Sandbox. Consulte o administrador sobre os prestadores, os locais de tratamento e as garantias previstas no contrato da sua organização para eventuais transferências para fora do Espaço Económico Europeu.

## Armazenamento e eliminação

O Chrome guarda localmente o ambiente selecionado e o identificador público do cliente OAuth até que os dados da extensão sejam apagados ou a extensão seja removida. No caso de atalhos pendentes, o armazenamento temporário da sessão conserva o comando, os identificadores do separador e da janela e a hora. A extensão mantém em memória os tokens de acesso e os rascunhos ainda não guardados. Ao fechar o painel, termina a sessão local. Ao terminar a sessão na conta, é também solicitada a revogação do token.

Quando termina a sessão ou remove a extensão, as conversas, as notas, os excertos e os índices de pesquisa permanecem no servidor. A organização gere a sua conservação ao abrigo do contrato com o DocBits, sem prejuízo das obrigações legais. Para eliminar conteúdos guardados ou conversas, contacte o administrador do espaço de trabalho. As cópias de segurança expiram de acordo com o calendário aplicável. Consulte [Armazenamento, retenção e eliminação de dados](data-storage-and-retention.md) para mais informações sobre alojamento, registos e cópias de segurança.

## Utilização limitada

A utilização e a transferência de dados dos utilizadores pela FELLOWPRO AG, incluindo informações recebidas através das API da Google, respeitam a [Política de Dados dos Utilizadores da Chrome Web Store e os respetivos requisitos de utilização limitada](https://developer.chrome.com/docs/webstore/program-policies/limited-use). Utilizamos os dados apenas para disponibilizar, proteger e melhorar as funções aqui descritas. Não os vendemos nem os utilizamos para publicidade, avaliações de solvabilidade ou concessão de empréstimos. Só os partilhamos na medida em que a política o permita. Os colaboradores e os prestadores de serviços só podem ler os conteúdos com o seu consentimento específico, por motivos de segurança ou legais, ou de forma agregada e anonimizada para operações internas permitidas.

## Responsabilidade, direitos e contactos

A extensão é disponibilizada pela FELLOWPRO AG, Anzinger Straße 21a, 85586 Poing, Alemanha. A sua organização determina a finalidade e o fundamento jurídico do tratamento dos conteúdos do respetivo espaço de trabalho. Quando a FELLOWPRO trata esses conteúdos por conta da organização, atua como subcontratante ao abrigo do acordo de tratamento de dados aplicável. Para as nossas próprias operações de gestão de contas e de segurança, baseamo-nos, quando aplicável, na execução de um contrato consigo e no nosso interesse legítimo em prevenir utilizações indevidas e proteger o acesso (artigo 6.º, n.º 1, alíneas b) e f) do RGPD).

Consoante a legislação aplicável, pode solicitar o acesso aos dados, a sua retificação, apagamento ou portabilidade e a limitação do tratamento, opor-se ao tratamento, retirar o consentimento com efeitos futuros e apresentar uma reclamação junto de uma autoridade de proteção de dados. Para questões relativas aos dados do espaço de trabalho, contacte a sua organização. Para obter ajuda, contacte a equipa de [FELLOWPRO Compliance](mailto:compliance@fellowpro.com) ou o nosso [encarregado da proteção de dados](mailto:info@datenbeschuetzerin.de). Não envie palavras-passe nem tokens de acesso.
