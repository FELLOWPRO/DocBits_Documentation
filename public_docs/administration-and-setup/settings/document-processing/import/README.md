# Importar

## Visão geral

Utilize **Import** para configurar como os documentos chegam automaticamente ao DocBits, sem carregamento manual: a partir de um servidor FTP/SFTP, de uma caixa de correio ligada ou por e-mail para o endereço de entrada do DocBits. É necessária uma conta de administrador para criar uma ligação. Verifique a organização e o ambiente atuais antes de introduzir os dados da ligação.

| Se os seus documentos... | Use |
| --- | --- |
| são colocados como ficheiros num servidor FTP, FTPS ou SFTP | [FTP Import](#ftp-import) |
| chegam a uma caixa de correio sua (IMAP ou Microsoft 365) | [Email Import](#email-import) |
| podem simplesmente ser enviados para um endereço DocBits por remetentes aprovados | [Inbound Emails](#inbound-emails) |

<figure><img src="../../../../.gitbook/assets/import-overview-20261207-pt.png" alt="Página Importar com o botão Visualizar fluxo de importação, o cartão Importação FTP e o cartão Importação de e-mail, cada um com Novo e um botão de log"><figcaption><p>A página <strong>Importar</strong>: os cartões <strong>Importação FTP</strong> e <strong>Importação de e-mail</strong>, cada um com <strong>Novo</strong> e um botão de log, e <strong>Visualizar fluxo de importação</strong> no canto superior direito. Os servidores, utilizadores e caixas de correio são valores de exemplo.</p></figcaption></figure>

## Como aceder

1. Navegue até **Configurações** → **Processamento de Documentos** → **Importar**.
2. Expanda a secção necessária. **Importação FTP** e **Importação de e-mail** têm cada uma o seu próprio botão **Novo**. A secção **E-mails de entrada** só é apresentada quando a opção Inbound Emails está ativada para a sua organização (veja [Inbound Emails](#inbound-emails)).

## View import flow

O botão **Visualizar fluxo de importação**, no canto superior direito, abre **Configurações** → **System & Administration** → **Infrastructure** no separador **Import channels**. Oferece uma vista geral só de leitura das suas pastas FTP e caixas de entrada de e-mail configuradas, incluindo se cada uma está ativa. O botão **Edit** aí apresentado leva-o de volta a esta página. Consulte [Infraestrutura](../../infrastructure.md#import-channels).

## FTP Import

<figure><img src="../../../../.gitbook/assets/import-ftp-list-20261207-pt.png" alt="Cartão Importação FTP com os botões Novo e de log e as colunas Tipo, URL Do Servidor, Nome De Usuário, Porta, Suborganizações, Diretório Principal e Ações"><figcaption><p>O cartão <strong>Importação FTP</strong>: <strong>Novo</strong> inicia o assistente, o botão de log ao lado abre o log de importação. O servidor e o utilizador são valores de exemplo.</p></figcaption></figure>

### Requisitos

* Um servidor FTP, FTPS ou SFTP acessível ao serviço de importação.
* O endereço do servidor, o protocolo, a porta, o nome de utilizador e a palavra-passe fornecidos pelo seu administrador.
* Um diretório de importação e, se for necessário arquivar, um diretório de arquivo aprovado.

### Adicionar nova ligação

Clique em **Novo** em **Importação FTP**. A ligação é criada num assistente de três passos (**Configuração do servidor**, **Opções**, **Configuração**). Utilize **Próximo** e **Voltar** para se mover entre os passos; **Salvar** só está disponível no último passo. Os campos obrigatórios estão marcados com um asterisco. **Cancelar** ou o ícone de fechar sai do assistente sem guardar.



**Passo 1: Configuração do servidor**

<figure><img src="../../../../.gitbook/assets/import-ftp-wizard-server-20261207-pt.png" alt="Passo 1 Configuração do servidor do assistente FTP com Tipo SFTP, Porta 22, Nome do servidor, Nome de usuário e Senha e a Dica de conexão"><figcaption><p>Passo 1: <strong>Configuração do servidor</strong>. Valores de exemplo; o assistente não foi guardado.</p></figcaption></figure>

* **Tipo**: o protocolo de transferência (**FTP**, **FTPS** ou **SFTP**). Predefinição: **SFTP**. Escolha o protocolo exigido pelo fornecedor do seu servidor. O FTP simples envia os dados sem encriptação; por isso, use SFTP ou FTPS sempre que o servidor o suporte.
* **Porta**: predefinição **22** (a porta SFTP padrão). Altere-a quando o seu servidor utilizar outra porta, por exemplo a porta FTP habitual 21 ou a porta FTPS 990. O assistente mostra uma **Dica de conexão** com esta indicação.
* **Nome do servidor**: nome do anfitrião ou endereço do servidor.
* **Nome de usuário** e **Senha**: o início de sessão da conta técnica no servidor. Use uma conta dedicada que só veja a pasta de importação.
* **Ignore certificate** (apenas para **FTP** e **FTPS**): ignora a verificação do certificado de segurança do servidor. Predefinição: desligado. Ative-o apenas para um servidor com certificado autoassinado em que confie; remove a proteção contra um servidor falsificado.

**Passo 2: Opções**

<figure><img src="../../../../.gitbook/assets/import-ftp-wizard-options-20261207-pt.png" alt="Passo 2 Opções do assistente FTP com Diretório principal, Diretório de importação, Incluir arquivos de subpasta, Arquivar e Excluir após a importação, Tipo de documento, padrões de nomes de arquivo e tentativa de reconexão"><figcaption><p>Passo 2: <strong>Opções</strong> com os diretórios de importação, as duas opções exclusivas de <strong>Após a importação</strong> e a tentativa de reconexão.</p></figcaption></figure>

* **Diretório principal**: o diretório base no servidor.
* **Diretório de importação**: a pasta que o DocBits lê. A lista de pastas é carregada a partir do servidor, pelo que só está disponível depois de a ligação ter sido guardada. Guarde a ligação e depois abra **Edit** para selecionar a pasta.
* **Incluir arquivos de subpasta**: lê também os ficheiros em subpastas. Predefinição: desligado.
* **Após a importação** define o que acontece a um ficheiro depois de importado. As duas opções excluem-se mutuamente:
  * **Arquivar após a importação** move o ficheiro para um **Archive directory** que selecionar. Recomendado, porque pode sempre verificar o original. Com **Incluir arquivos de subpasta** ativo, o diretório de arquivo não pode estar dentro da pasta de importação; caso contrário, o assistente mostra um erro.
  * **Excluir após a importação** remove o ficheiro do servidor e mostra um aviso. Use-o apenas quando o sistema de origem mantém a sua própria cópia, porque o ficheiro não pode ser recuperado do servidor depois.
  * Se nenhuma estiver ativa, os ficheiros permanecem onde estão.
* **Tipo de documento**: o tipo de documento atribuído aos ficheiros importados.
* **Padrões de correspondência de nomes de arquivo**: limita os nomes de ficheiro importados. Deixe vazio para considerar todos os ficheiros.
* **Intervalo entre tentativas (min)** e **Duração da nova tentativa (horas)**: com que frequência e durante quanto tempo o DocBits repete uma ligação com falhas. Predefinições: **60** minutos e **48** horas. Valores permitidos: 5 a 1440 minutos e 1 a 168 horas. Quando a duração de repetição termina sem sucesso, o DocBits desativa a ligação automaticamente e mostra, ao abri-la de novo, um aviso com o último erro de ligação.
* **E-mails de notificação (separados por vírgulas)**: endereços notificados sobre problemas de ligação, por exemplo a desativação automática. Os endereços inválidos são rejeitados ao guardar.

**Passo 3: Configuração**

<figure><img src="../../../../.gitbook/assets/import-ftp-wizard-config-20261207-pt.png" alt="Passo 3 Configuração do assistente FTP com Suborganizações, a chave de API oculta com o ícone de olho e Cópia, Voltar e Salvar"><figcaption><p>Passo 3: <strong>Configuração</strong> com a suborganização e a chave de API existente (oculta).</p></figcaption></figure>

* **Suborganizações**: atribui os documentos importados a uma suborganização.
* **Chave de API**: a chave de subscrição de aplicação existente da sua organização. O ícone de olho mostra ou oculta a chave; **Cópia** copia-a para a área de transferência. Estes controlos não criam uma nova chave. Mantenha-a confidencial; não a inclua em capturas de ecrã ou mensagens de suporte.
* Para uma ligação já guardada, o passo 3 oferece também **Test connection** (verifica agora o início de sessão) e **Import** (inicia uma importação de imediato; use-o de forma deliberada).

Clique em **Salvar** para criar a ligação. No menu **Ações** da linha guardada, escolha **Activate** quando as importações estiverem autorizadas a ser executadas.

### FTP Import Log

O botão de registo junto a **Novo**, em **Importação FTP**, abre o **Log de importação** de todas as ligações FTP. Lista cada ficheiro com o seu estado (**Concluído**, **Fracassado** ou em curso), o passo alcançado, o nome do ficheiro, o caminho de origem e de destino, a ligação (configuração) a que pertence, a hora de criação e o erro, se existir. Use o filtro de estado e o campo de pesquisa para restringir a lista. Verifique a coluna de erro antes de repetir uma importação.

<figure><img src="../../../../.gitbook/assets/import-ftp-log-20261207-pt.png" alt="Log de importação do FTP com os filtros Todos, Concluído e Fracassado e as colunas Status, Etapa, Nome Do Documento, Caminho De Origem, Caminho De Destino, Configuração, Criado e Erro"><figcaption><p>O <strong>Log de importação</strong> do FTP com os filtros <strong>Todos</strong>, <strong>Concluído</strong> e <strong>Fracassado</strong>. Os caminhos de exemplo estão simplificados.</p></figcaption></figure>

### Ações para FTP

O menu **Ações** da ligação guardada disponibiliza:

* **Test connection**: contacta o servidor configurado para verificar a ligação.
* **Connection Logs**: inspeciona as tentativas de ligação e os erros.
* **Import Log**: mostra os ficheiros importados desta ligação.
* **Activate/Deactivate**: ativa ou interrompe o processamento automático desta ligação.
* **Edit**: altera a sua configuração.
* **Delete**: remove a ligação.

Testar, ativar, editar e eliminar afetam uma ligação real. Verifique a linha e a organização selecionadas antes de os utilizar.

## Email Import

Uma caixa de correio ligada é independente do endereço de e-mail de entrada do DocBits descrito em [Inbound Emails](#inbound-emails). Escolha o método que se adequa ao seu processo.

A lista mostra, por ligação, o nome de utilizador, o endereço de e-mail, o endereço de e-mail partilhado, o protocolo, a encriptação, as suborganizações, a pasta, o encaminhamento de documentos, quem fez a última alteração (**Atualizado Por**) e quando (**Última Modificação Em**). O texto introdutório contém uma ligação para mais informações no sítio web do DocBits.

<figure><img src="../../../../.gitbook/assets/import-email-list-20261207-pt.png" alt="Cartão Importação de e-mail com Novo, o botão de log e as colunas de Nome De Usuário até Última Modificação Em"><figcaption><p>O cartão <strong>Importação de e-mail</strong> com <strong>Novo</strong>, o botão de log e a lista de ligações, incluindo <strong>Atualizado Por</strong> e <strong>Última Modificação Em</strong>. Os nomes das caixas de correio e os endereços são valores de exemplo.</p></figcaption></figure>

{% hint style="warning" %}
**Note**: Apenas serão importados documentos com os seguintes tipos de ficheiro.
{% endhint %}

* `.pdf`
* `.tiff` / `.tif`
* `.eml`
* `.dat`
* `.xml`
* `.edi`
* `.purchaseorder`

{% hint style="info" %}
**Como os anexos são reconhecidos**

Para além das extensões de ficheiro indicadas acima, o DocBits também identifica um documento pelo seu **conteúdo real** (assinatura do ficheiro) e não apenas pelo tipo de conteúdo declarado pelo sistema de correio que o envia. Isto é relevante para mensagens **reencaminhadas**: os servidores ou gateways de correio intermédios reetiquetam frequentemente um anexo com um tipo genérico (`application/octet-stream`) em vez de, por exemplo, `application/pdf` ou `application/xml`. O DocBits continua a reconhecer e a importar corretamente esses anexos.

* Mensagens **`.eml` reencaminhadas** e anexos Outlook **`winmail.dat`** (TNEF) são descompactados e os documentos que contêm são importados.
* **Codificação XML:** quando uma fatura XML é reetiquetada com um tipo genérico (`application/octet-stream`), o DocBits reconhece-a pela sua declaração `<?xml`, tolerando um byte-order mark (BOM) inicial **UTF-8** ou **UTF-16** (LE/BE) — atualmente apenas estas codificações BOM são detetadas automaticamente a partir do conteúdo. Um anexo que mantenha um nome de ficheiro `.xml` é importado independentemente da sua codificação.
* **Ignorado:** as imagens incorporadas que acompanham uma mensagem (logótipos de assinatura ou gráficos incorporados — PNG, JPG, GIF, BMP) são ignoradas silenciosamente e **não** são contabilizadas como importações falhadas.

Se um anexo não puder ser importado e a opção **“Responder a este e-mail se a importação não puder ser feita”** estiver ativada para o endereço de entrada, o endereço de resposta configurado é notificado.
{% endhint %}

### Adicionar nova ligação IMAP

1. Clique em **Novo** em **Importação de e-mail** e selecione **IMAP** em **Protocol**.
2. Em **Email Server Setup**, introduza o nome do servidor, a porta, a encriptação (**SSL** ou **TLS**), o nome de utilizador, o endereço de e-mail e a palavra-passe. Utilize os valores exigidos pelo seu fornecedor de correio; a porta 993 é a porta habitual de IMAP sobre SSL, mas tem de corresponder ao seu fornecedor.

<figure><img src="../../../../.gitbook/assets/dbdc-179-email-imap-step1-en-20261030.png" alt="IMAP Email Server Setup com protocolo, servidor, porta, encriptação, credenciais da conta e Next"><figcaption><p><em>Imagem · inglês</em> — Preencha os campos obrigatórios do servidor e da conta antes de Next. A área da palavra-passe está ocultada; neste exemplo não foram submetidas credenciais de caixa de correio.</p></figcaption></figure>

O ícone de cópia junto a **Password** copia a palavra-passe introduzida para a área de transferência. **Cancelar** ou o ícone de fechar encerra este assistente de nova ligação sem o guardar.

3. Clique em **Próximo** para abrir **Opções**. Escolha se pretende **Merge attached documents** ou **Block duplicate filename import**. **Email Notification** ativa um e-mail de confirmação após a importação; ative-a apenas quando esse comportamento for pretendido.

<figure><img src="../../../../.gitbook/assets/dbdc-179-email-imap-options-en-20261030.png" alt="Passo IMAP Options com merge attachments, filtragem de nomes de ficheiro duplicados, notificação por e-mail, Back e Next"><figcaption><p><em>Imagem · inglês</em> — Options separa o comportamento de importação da notificação por e-mail. Ambas as caixas de verificação e o interruptor de notificação estão desligados neste exemplo não guardado.</p></figcaption></figure>

4. Clique em **Próximo** para abrir **Configuração**. Selecione as **Suborganizações** necessárias, reveja a **Chave de API** existente, defina o destinatário para erros de importação e verifique **Document Routing**. Expanda **Advanced Settings** apenas quando o processo necessitar de opções adicionais.

<figure><img src="../../../../.gitbook/assets/dbdc-179-email-imap-config-en-20261030.png" alt="Passo IMAP Config com organização, chave API ocultada, notificações de erro, encaminhamento de documentos, Advanced Settings e Save"><figcaption><p><em>Imagem · inglês</em> — Config reúne a atribuição de organização, a chave existente, as notificações de erro e o encaminhamento. A chave está ocultada e Save não foi utilizado.</p></figcaption></figure>

Em **Configuração**, o ícone de olho mostra ou oculta a **Chave de API** existente e **Cópia** copia-a para a área de transferência. Nenhum dos controlos gera uma nova chave.

5. Clique em **Salvar** quando a configuração estiver pronta. Em seguida, utilize **Activate** no menu **Ações** da ligação guardada para iniciar o processamento automático.

Para uma ligação IMAP guardada, **Edit** disponibiliza opções de pasta e de tratamento após a importação. Selecione a pasta de origem e a pasta de destino das mensagens movidas apenas depois de a ligação ter sido criada e de as pastas disponíveis poderem ser carregadas.

### Ações para IMAP

O menu **Ações** da ligação guardada disponibiliza **Test Connection**, **Connection Logs**, **Import Log**, **Activate/Deactivate**, **Edit** e **Delete**. O teste de ligação contacta a caixa de correio configurada; a ativação permite o processamento. Reveja os registos antes de repetir uma importação falhada.

### Adicionar nova ligação OAuth Office365

1. Clique em **Novo** em **Importação de e-mail** e selecione **OAuth Office365** em **Protocol**. Para uma aplicação de tenant gerida pelo administrador, selecione **OAuth Office365 - Tenant** e siga [O365 Tenant](o365-tenant.md).
2. Reveja **Document Routing** antes da autenticação.

<figure><img src="../../../../.gitbook/assets/dbdc-179-email-oauth-before-authentication-en-20261030.png" alt="Configuração OAuth Office365 com Document Routing e o botão Authenticate antes da autenticação Microsoft"><figcaption><p><em>Imagem · inglês</em> — Selecione a rota antes de Authenticate. Esta vista é anterior ao início de sessão; não foi iniciada nenhuma autenticação Microsoft.</p></figcaption></figure>

3. Clique em **Authenticate** quando a ligação à caixa de correio estiver autorizada. Conclua o início de sessão por código de dispositivo da Microsoft com o código apresentado pelo DocBits e, em seguida, regresse e selecione **Finish Authentication**.
4. Após a autenticação, reveja a organização, a pasta, a caixa de correio partilhada, a pasta de destino e as opções de notificação de erros disponibilizadas para a ligação. Utilize **Próximo** para continuar para **Configuração** quando estiver disponível e, depois, guarde as definições pretendidas.
5. Ative a ligação guardada quando as importações automáticas deverem ser executadas. **Import**, quando disponibilizado para uma ligação guardada, inicia uma importação real; utilize-o de forma deliberada.

### Ações para OAuth Office365

O menu **Ações** da ligação guardada disponibiliza **Connection Logs**, **Import Log**, **Activate/Deactivate**, **Edit** e **Delete**. A desativação interrompe o processamento automático; a eliminação remove a configuração.

### Import Log

Utilize o ícone de registo no canto superior direito de **Importação de e-mail** para rever as importações de todas as ligações de caixa de correio configuradas. Utilize a ação **Import Log** de uma linha guardada para essa ligação. Inspecione o assunto, o remetente, o estado e os detalhes de erro disponíveis antes de decidir se deve repetir.

## Inbound Emails

Inbound Emails é a forma mais simples de receber documentos: cada organização tem o seu próprio endereço de receção DocBits e qualquer pessoa que aprove pode enviar documentos para esse endereço. Não é necessário iniciar sessão numa caixa de correio. Isto é independente das ligações de caixa de correio acima.

A secção **E-mails de entrada** só é apresentada quando a opção Inbound Emails está ativada para a sua organização. Um administrador pode ativá-la nas definições de módulos da organização (**Document Integration**); se não vir a secção, contacte o seu administrador ou o suporte do DocBits.

* **Informações / E-mail**: o endereço de receção da organização e do ambiente atuais. O ícone de cópia copia-o. Use exatamente o endereço aqui apresentado.
* **Importar documento somente de e-mail(s) predefinidos**: ative para restringir o endereço a remetentes aprovados. As mensagens de um remetente não aprovado são rejeitadas e aparecem como erros no registo. Use **Adicionar** para indicar outro remetente aprovado e, opcionalmente, atribuir uma suborganização. Remova uma linha com o respetivo botão de eliminar.
* **Receiver**: ative para introduzir um endereço de destinatário para esta organização. O campo de endereço não pode estar vazio quando o interruptor está ativo.
* **Notificar o remetente quando a importação falhar** e **Responda ao remetente confirmando o recebimento do e-mail.**: interruptores para mensagens automáticas ao remetente (o segundo na receção da mensagem). Ambos estão desligados por predefinição numa configuração nova; ative-os apenas quando os remetentes devem receber mensagens automáticas.
* **Enviar notificações de falha para o(s) endereço(s) de e-mail definido(s)**: quando ativo, introduza os endereços que são informados sobre importações falhadas.
* **Salvar** guarda a configuração. Adicionar uma linha ou alterar apenas um interruptor não a guarda. **Registros** abre o registo de e-mails recebidos.

No registo, **Erros** mostra apenas as mensagens falhadas, **Entrada** e **Saída** selecionam a direção da mensagem e o campo de pesquisa restringe a lista. Expanda uma linha com o respetivo chevron para ver cada anexo com o seu estado, o documento criado e o motivo de uma falha. O ícone de cópia junto ao ID de rastreio copia esse ID para resolução de problemas. **Original email**, quando disponível para uma linha de entrada, transfere a mensagem original selecionada como um ficheiro `.eml`; não repete a importação.

<figure><img src="../../../../.gitbook/assets/import-inbound-emails-20261207-pt.png" alt="Cartão E-mails de entrada com o endereço de receção, o interruptor de remetentes aprovados ativado com uma linha de remetente, Adicionar e os interruptores de notificação"><figcaption><p>O cartão <strong>E-mails de entrada</strong> com a restrição de remetentes ativada e um remetente aprovado introduzido (ainda não guardado). O endereço e o remetente são valores de exemplo.</p></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/import-inbound-log-errors-20261207-pt.png" alt="Log de importação de e-mails de entrada filtrado por Erros, com as linhas falhadas, a razão e os nomes de ficheiro falhados"><figcaption><p>O <strong>Log de importação</strong> de e-mails de entrada com o filtro <strong>Erros</strong>: cada linha falhada mostra a razão e os nomes dos ficheiros falhados.</p></figcaption></figure>

## Tutorial em vídeo: caixa de entrada de e-mail e resolução de erros

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/email-import-admin/v2/pt.mp4" %}
Caixa de entrada de e-mail e resolução de erros
{% endembed %}

[Ver com legendas e navegação por capítulos](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/email-import-admin/v2/pt.html)

O vídeo mostra o endereço de entrada do DocBits (distinto de uma caixa de correio ligada). Pontos principais:

* Verifique o endereço de receção apresentado. Pertence exatamente a esta organização e ao seu ambiente; use o endereço aí apresentado.
* Restrinja a caixa de entrada a remetentes aprovados, guarde e volte a abrir a definição para confirmar que a lista de remetentes foi mantida.
* No registo, verifique o assunto, o remetente e o anexo; depois abra o documento criado e compare o nome do ficheiro, o número da fatura, o fornecedor e o valor. Uma importação bem-sucedida não diz nada sobre uma aprovação ou um registo no ERP.
* Para uma mensagem rejeitada, pesquise no registo de entrada com o filtro de erros. Os detalhes indicam a causa (por exemplo, um remetente não aprovado). Verifique a lista de remetentes e, em caso de erros técnicos, entregue o ID de rastreio e a mensagem de erro ao suporte em vez de acionar a importação repetidamente.

**Que mensagens de correio são importadas?** · [Ligações e acesso](../../../../practice/50-cases.md#set-4) · Onde verifico a pasta FTP? [Cliente · faltam faturas](../../../../practice/50-cases.md#chat-1)
