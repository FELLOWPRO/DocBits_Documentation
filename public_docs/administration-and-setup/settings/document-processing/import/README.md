# Importar

## Visão geral

Utilize **Import** para configurar como os documentos chegam automaticamente ao DocBits, sem carregamento manual: a partir de um servidor FTP/SFTP, de uma caixa de correio ligada ou por e-mail para o endereço de entrada do DocBits. É necessária uma conta de administrador para criar uma ligação. Verifique a organização e o ambiente atuais antes de introduzir os dados da ligação.

| Se os seus documentos... | Use |
| --- | --- |
| são colocados como ficheiros num servidor FTP, FTPS ou SFTP | [FTP Import](#ftp-import) |
| chegam a uma caixa de correio sua (IMAP ou Microsoft 365) | [Email Import](#email-import) |
| podem simplesmente ser enviados para um endereço DocBits por remetentes aprovados | [Inbound Emails](#inbound-emails) |

<figure><img src="../../../../.gitbook/assets/import-settings-overview-pt-20261109.png" alt="Página de definições de Import com a lista FTP Import e a lista Email Import, cada uma com o seu próprio botão New"><figcaption><p>A página Import: a lista FTP Import e a lista Email Import, cada uma com o seu próprio botão <strong>New</strong>.</p></figcaption></figure>

## Como aceder

1. Navegue até **Configurações** → **Processamento de Documentos** → **Importar**.
2. Expanda a secção necessária. **FTP Import** e **Email Import** têm cada uma o seu próprio botão **New**. A secção **Inbound Emails** só é apresentada quando a opção Inbound Emails está ativada para a sua organização (veja [Inbound Emails](#inbound-emails)).

## View import flow

O botão **View import flow**, no canto superior direito, abre **Configurações** → **System & Administration** → **Infrastructure** no separador **Import channels**. Oferece uma vista geral só de leitura das suas pastas FTP e caixas de entrada de e-mail configuradas, incluindo se cada uma está ativa. O botão **Edit** aí apresentado leva-o de volta a esta página. Consulte [Infraestrutura](../../infrastructure.md#import-channels).

## FTP Import

<figure><img src="../../../../.gitbook/assets/dbdc-179-ftp-overview-en-20261030.png" alt="Tabela FTP Import com o botão New e colunas para tipo, servidor, nome de utilizador, porta, suborganização e diretório"><figcaption><p>Utilize New em FTP Import para adicionar uma ligação a um servidor. As linhas de ligações existentes estão ocultadas neste exemplo.</p></figcaption></figure>

### Requisitos

* Um servidor FTP, FTPS ou SFTP acessível ao serviço de importação.
* O endereço do servidor, o protocolo, a porta, o nome de utilizador e a palavra-passe fornecidos pelo seu administrador.
* Um diretório de importação e, se for necessário arquivar, um diretório de arquivo aprovado.

### Adicionar nova ligação

Clique em **New** em **FTP Import**. A ligação é criada num assistente de três passos (**Server Configuration**, **Options**, **Config**). Utilize **Next** e **Back** para se mover entre os passos; **Save** só está disponível no último passo. Os campos obrigatórios estão marcados com um asterisco. **Cancel** ou o ícone de fechar sai do assistente sem guardar.

<figure><img src="../../../../.gitbook/assets/dbdc-179-ftp-blank-form-en-20261030.png" alt="Assistente de nova ligação FTP com SFTP, porta 22 e campos de diretório"><figcaption><p>O assistente de ligação FTP. Os campos de palavra-passe e de chave API estão ocultados; este exemplo não foi guardado.</p></figcaption></figure>

**Passo 1: Server Configuration**

* **Type**: o protocolo de transferência (**FTP**, **FTPS** ou **SFTP**). Predefinição: **SFTP**. Escolha o protocolo exigido pelo fornecedor do seu servidor. O FTP simples envia os dados sem encriptação; por isso, use SFTP ou FTPS sempre que o servidor o suporte.
* **Port**: predefinição **22** (a porta SFTP padrão). Altere-a quando o seu servidor utilizar outra porta, por exemplo a porta FTP habitual 21 ou a porta FTPS 990. O assistente mostra uma **Connection Tip** com esta indicação.
* **Server name**: nome do anfitrião ou endereço do servidor.
* **Username** e **Password**: o início de sessão da conta técnica no servidor. Use uma conta dedicada que só veja a pasta de importação.
* **Ignore certificate** (apenas para **FTP** e **FTPS**): ignora a verificação do certificado de segurança do servidor. Predefinição: desligado. Ative-o apenas para um servidor com certificado autoassinado em que confie; remove a proteção contra um servidor falsificado.

**Passo 2: Options**

* **Primary Directory**: o diretório base no servidor.
* **Import Directory**: a pasta que o DocBits lê. A lista de pastas é carregada a partir do servidor, pelo que só está disponível depois de a ligação ter sido guardada. Guarde a ligação e depois abra **Edit** para selecionar a pasta.
* **Include Subfolder Files**: lê também os ficheiros em subpastas. Predefinição: desligado.
* **After Import** define o que acontece a um ficheiro depois de importado. As duas opções excluem-se mutuamente:
  * **Archive after Import** move o ficheiro para um **Archive directory** que selecionar. Recomendado, porque pode sempre verificar o original. Com **Include Subfolder Files** ativo, o diretório de arquivo não pode estar dentro da pasta de importação; caso contrário, o assistente mostra um erro.
  * **Delete after Import** remove o ficheiro do servidor e mostra um aviso. Use-o apenas quando o sistema de origem mantém a sua própria cópia, porque o ficheiro não pode ser recuperado do servidor depois.
  * Se nenhuma estiver ativa, os ficheiros permanecem onde estão.
* **Document Type**: o tipo de documento atribuído aos ficheiros importados.
* **File name matching patterns**: limita os nomes de ficheiro importados. Deixe vazio para considerar todos os ficheiros.
* **Retry interval (min)** e **Retry duration (hours)**: com que frequência e durante quanto tempo o DocBits repete uma ligação com falhas. Predefinições: **60** minutos e **48** horas. Valores permitidos: 5 a 1440 minutos e 1 a 168 horas. Quando a duração de repetição termina sem sucesso, o DocBits desativa a ligação automaticamente e mostra, ao abri-la de novo, um aviso com o último erro de ligação.
* **Notification emails (comma-separated)**: endereços notificados sobre problemas de ligação, por exemplo a desativação automática. Os endereços inválidos são rejeitados ao guardar.

**Passo 3: Config**

* **Sub-Organizations**: atribui os documentos importados a uma suborganização.
* **API Key**: a chave de subscrição de aplicação existente da sua organização. O ícone de olho mostra ou oculta a chave; **Copy** copia-a para a área de transferência. Estes controlos não criam uma nova chave. Mantenha-a confidencial; não a inclua em capturas de ecrã ou mensagens de suporte.
* Para uma ligação já guardada, o passo 3 oferece também **Test connection** (verifica agora o início de sessão) e **Import** (inicia uma importação de imediato; use-o de forma deliberada).

Clique em **Save** para criar a ligação. No menu **Actions** da linha guardada, escolha **Activate** quando as importações estiverem autorizadas a ser executadas.

### FTP Import Log

O botão de registo junto a **New**, em **FTP Import**, abre o **Import Log** de todas as ligações FTP. Lista cada ficheiro com o seu estado (**Completed**, **Failed** ou em curso), o passo alcançado, o nome do ficheiro, o caminho de origem e de destino, a ligação (configuração) a que pertence, a hora de criação e o erro, se existir. Use o filtro de estado e o campo de pesquisa para restringir a lista. Verifique a coluna de erro antes de repetir uma importação.

### Ações para FTP

O menu **Actions** da ligação guardada disponibiliza:

* **Test connection**: contacta o servidor configurado para verificar a ligação.
* **Connection Logs**: inspeciona as tentativas de ligação e os erros.
* **Import Log**: mostra os ficheiros importados desta ligação.
* **Activate/Deactivate**: ativa ou interrompe o processamento automático desta ligação.
* **Edit**: altera a sua configuração.
* **Delete**: remove a ligação.

Testar, ativar, editar e eliminar afetam uma ligação real. Verifique a linha e a organização selecionadas antes de os utilizar.

## Email Import

Uma caixa de correio ligada é independente do endereço de e-mail de entrada do DocBits descrito em [Inbound Emails](#inbound-emails). Escolha o método que se adequa ao seu processo.

A lista mostra, por ligação, o nome de utilizador, o endereço de e-mail, o endereço de e-mail partilhado, o protocolo, a encriptação, as suborganizações, a pasta, o encaminhamento de documentos, quem fez a última alteração (**Updated By**) e quando (**Last Modified On**). O texto introdutório contém uma ligação para mais informações no sítio web do DocBits.

<figure><img src="../../../../.gitbook/assets/dbdc-179-email-overview-en-20261030.png" alt="Tabela Email Import com New, o ícone do registo de importação e colunas de configuração da caixa de correio"><figcaption><p>Utilize New para uma ligação de caixa de correio ou o ícone de registo para rever as importações. As linhas de ligações existentes e a ligação informativa estão ocultadas.</p></figcaption></figure>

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

Se um anexo não puder ser importado e a opção **“Reply to this email if import can not be done”** estiver ativada para o endereço de entrada, o endereço de resposta configurado é notificado.
{% endhint %}

### Adicionar nova ligação IMAP

1. Clique em **New** em **Email Import** e selecione **IMAP** em **Protocol**.
2. Em **Email Server Setup**, introduza o nome do servidor, a porta, a encriptação (**SSL** ou **TLS**), o nome de utilizador, o endereço de e-mail e a palavra-passe. Utilize os valores exigidos pelo seu fornecedor de correio; a porta 993 é a porta habitual de IMAP sobre SSL, mas tem de corresponder ao seu fornecedor.

<figure><img src="../../../../.gitbook/assets/dbdc-179-email-imap-step1-en-20261030.png" alt="IMAP Email Server Setup com protocolo, servidor, porta, encriptação, credenciais da conta e Next"><figcaption><p>Preencha os campos obrigatórios do servidor e da conta antes de Next. A área da palavra-passe está ocultada; neste exemplo não foram submetidas credenciais de caixa de correio.</p></figcaption></figure>

O ícone de cópia junto a **Password** copia a palavra-passe introduzida para a área de transferência. **Cancel** ou o ícone de fechar encerra este assistente de nova ligação sem o guardar.

3. Clique em **Next** para abrir **Options**. Escolha se pretende **Merge attached documents** ou **Block duplicate filename import**. **Email Notification** ativa um e-mail de confirmação após a importação; ative-a apenas quando esse comportamento for pretendido.

<figure><img src="../../../../.gitbook/assets/dbdc-179-email-imap-options-en-20261030.png" alt="Passo IMAP Options com merge attachments, filtragem de nomes de ficheiro duplicados, notificação por e-mail, Back e Next"><figcaption><p>Options separa o comportamento de importação da notificação por e-mail. Ambas as caixas de verificação e o interruptor de notificação estão desligados neste exemplo não guardado.</p></figcaption></figure>

4. Clique em **Next** para abrir **Config**. Selecione as **Sub-Organizations** necessárias, reveja a **API Key** existente, defina o destinatário para erros de importação e verifique **Document Routing**. Expanda **Advanced Settings** apenas quando o processo necessitar de opções adicionais.

<figure><img src="../../../../.gitbook/assets/dbdc-179-email-imap-config-en-20261030.png" alt="Passo IMAP Config com organização, chave API ocultada, notificações de erro, encaminhamento de documentos, Advanced Settings e Save"><figcaption><p>Config reúne a atribuição de organização, a chave existente, as notificações de erro e o encaminhamento. A chave está ocultada e Save não foi utilizado.</p></figcaption></figure>

Em **Config**, o ícone de olho mostra ou oculta a **API Key** existente e **Copy** copia-a para a área de transferência. Nenhum dos controlos gera uma nova chave.

5. Clique em **Save** quando a configuração estiver pronta. Em seguida, utilize **Activate** no menu **Actions** da ligação guardada para iniciar o processamento automático.

Para uma ligação IMAP guardada, **Edit** disponibiliza opções de pasta e de tratamento após a importação. Selecione a pasta de origem e a pasta de destino das mensagens movidas apenas depois de a ligação ter sido criada e de as pastas disponíveis poderem ser carregadas.

### Ações para IMAP

O menu **Actions** da ligação guardada disponibiliza **Test Connection**, **Connection Logs**, **Import Log**, **Activate/Deactivate**, **Edit** e **Delete**. O teste de ligação contacta a caixa de correio configurada; a ativação permite o processamento. Reveja os registos antes de repetir uma importação falhada.

### Adicionar nova ligação OAuth Office365

1. Clique em **New** em **Email Import** e selecione **OAuth Office365** em **Protocol**. Para uma aplicação de tenant gerida pelo administrador, selecione **OAuth Office365 - Tenant** e siga [O365 Tenant](o365-tenant.md).
2. Reveja **Document Routing** antes da autenticação.

<figure><img src="../../../../.gitbook/assets/dbdc-179-email-oauth-before-authentication-en-20261030.png" alt="Configuração OAuth Office365 com Document Routing e o botão Authenticate antes da autenticação Microsoft"><figcaption><p>Selecione a rota antes de Authenticate. Esta vista é anterior ao início de sessão; não foi iniciada nenhuma autenticação Microsoft.</p></figcaption></figure>

3. Clique em **Authenticate** quando a ligação à caixa de correio estiver autorizada. Conclua o início de sessão por código de dispositivo da Microsoft com o código apresentado pelo DocBits e, em seguida, regresse e selecione **Finish Authentication**.
4. Após a autenticação, reveja a organização, a pasta, a caixa de correio partilhada, a pasta de destino e as opções de notificação de erros disponibilizadas para a ligação. Utilize **Next** para continuar para **Config** quando estiver disponível e, depois, guarde as definições pretendidas.
5. Ative a ligação guardada quando as importações automáticas deverem ser executadas. **Import**, quando disponibilizado para uma ligação guardada, inicia uma importação real; utilize-o de forma deliberada.

### Ações para OAuth Office365

O menu **Actions** da ligação guardada disponibiliza **Connection Logs**, **Import Log**, **Activate/Deactivate**, **Edit** e **Delete**. A desativação interrompe o processamento automático; a eliminação remove a configuração.

### Import Log

Utilize o ícone de registo no canto superior direito de **Email Import** para rever as importações de todas as ligações de caixa de correio configuradas. Utilize a ação **Import Log** de uma linha guardada para essa ligação. Inspecione o assunto, o remetente, o estado e os detalhes de erro disponíveis antes de decidir se deve repetir.

## Inbound Emails

Inbound Emails é a forma mais simples de receber documentos: cada organização tem o seu próprio endereço de receção DocBits e qualquer pessoa que aprove pode enviar documentos para esse endereço. Não é necessário iniciar sessão numa caixa de correio. Isto é independente das ligações de caixa de correio acima.

A secção **Inbound Emails** só é apresentada quando a opção Inbound Emails está ativada para a sua organização. Um administrador pode ativá-la nas definições de módulos da organização (**Document Integration**); se não vir a secção, contacte o seu administrador ou o suporte do DocBits.

* **Info / E-Mail**: o endereço de receção da organização e do ambiente atuais. O ícone de cópia copia-o. Use exatamente o endereço aqui apresentado.
* **Senders**: ative para restringir o endereço a remetentes aprovados. As mensagens de um remetente não aprovado são rejeitadas e aparecem como erros no registo. Use **Add new** para indicar outro remetente aprovado e, opcionalmente, atribuir uma suborganização. Remova uma linha com o respetivo botão de eliminar.
* **Receiver**: ative para introduzir um endereço de destinatário para esta organização. O campo de endereço não pode estar vazio quando o interruptor está ativo.
* **Notify sender** e **Notify sender on receipt**: interruptores para mensagens automáticas ao remetente (o segundo na receção da mensagem). Ambos estão desligados por predefinição numa configuração nova; ative-os apenas quando os remetentes devem receber mensagens automáticas.
* **Notify error recipients**: quando ativo, introduza os endereços que são informados sobre importações falhadas.
* **Save** guarda a configuração. Adicionar uma linha ou alterar apenas um interruptor não a guarda. **Logs** abre o registo de e-mails recebidos.

No registo, **Errors** mostra apenas as mensagens falhadas, **Inbound** e **Outbound** selecionam a direção da mensagem e o campo de pesquisa restringe a lista. Expanda uma linha com o respetivo chevron para ver cada anexo com o seu estado, o documento criado e o motivo de uma falha. O ícone de cópia junto ao ID de rastreio copia esse ID para resolução de problemas. **Original email**, quando disponível para uma linha de entrada, transfere a mensagem original selecionada como um ficheiro `.eml`; não repete a importação.

<figure><img src="../../../../.gitbook/assets/admin-save-en-accounting-email-v1.png" alt="Remetente permitido guardado com as notificações desativadas"><figcaption><p>Remetente permitido guardado com as notificações desativadas</p></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/admin-error-en-accounting-email-v1.png" alt="Importação falhada com anexo, motivo e rastreio"><figcaption><p>Importação falhada com anexo, motivo e rastreio</p></figcaption></figure>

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
