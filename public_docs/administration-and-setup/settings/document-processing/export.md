# Exportação

As exportações enviam os documentos aprovados e os respetivos dados extraídos para um sistema de destino: o seu ERP, um arquivo como o Infor IDM, um servidor de ficheiros ou qualquer sistema que aceite um webhook. Aqui define uma ou mais configurações de exportação por tipo de documento. A configuração que é executada para um documento depende do seu tipo de documento e, opcionalmente, da sua suborganização.

## Onde encontrar

**Configurações → Processamento de Documentos → Exportação** (grupo **Processamento de Documentos** da barra lateral).

<figure><img src="../../../.gitbook/assets/s150-export_settings_menu_access-pt.png" alt="A entrada Exportação no grupo Processamento de Documentos da barra lateral das configurações"><figcaption><p>Abra as configurações de exportação a partir do grupo Processamento de Documentos nas Configurações.</p></figcaption></figure>

## A lista de exportações

A página Exportação mostra todas as exportações configuradas e se estão ativas. Cada linha mostra:

* **Indicador de estado**: verde significa que a exportação está ativa, vermelho que está desativada.
* **Nome**: o nome da configuração de exportação.
* **Tipo de documento**: o tipo de documento para o qual a exportação está configurada.
* **Suborganização**: preenchida se a exportação estiver limitada a uma suborganização.
* **Método de exportação**: para onde o documento é enviado (por exemplo, Infor, IDM, SFTP).
* **Ações**: editar, excluir, ou ativar/desativar a configuração.

### Regras para exportações ativas

Para cada tipo de documento dentro de uma organização ou suborganização:

* Só pode ter **uma exportação Infor ativa**.
* Só pode ter **uma exportação não Infor ativa** (por exemplo, Webhook ou SFTP).

Pode ter uma exportação Infor ativa e uma exportação não Infor ativa ao mesmo tempo para o mesmo tipo de documento. Pode também configurar exportações diferentes para suborganizações diferentes, por exemplo uma exportação Infor para a Sub-Org A e outra para a Sub-Org B.

## Criar uma nova exportação

1. Selecione **Nova**.
2. Selecione o **Export Type** (ver a tabela abaixo).
3. Preencha os campos comuns e os campos específicos do tipo de exportação.
4. Guarde a configuração.

<figure><img src="../../../.gitbook/assets/s150-export_create_new_button-pt.png" alt="O formulário de nova configuração de exportação com as suas informações básicas"><figcaption><p>O formulário de uma nova configuração de exportação.</p></figcaption></figure>

## Que tipo de exportação preciso?

| Tipo de exportação | Use-o quando |
| --- | --- |
| **Webhook** | Um sistema seu aceita documentos através de um URL HTTP. |
| **SFTP** | Entrega ficheiros num servidor SFTP, opcionalmente transformados com um ficheiro XSLT. |
| **SMB** | Entrega ficheiros numa partilha de rede Windows, opcionalmente transformados com um ficheiro de mapeamento JPL. |
| **Infor Export to SFTP** | Envia o resultado do mapeamento Infor (IDM e BOD) para uma pasta SFTP. |
| **Infor IDM** | Arquiva documentos no Infor IDM. |
| **Infor ION** | Envia documentos para o Infor através do ION como BOD. |
| **Infor IDM + ION BOD** | Arquiva no IDM e envia um BOD através do ION numa só configuração. |
| **Infor IDM + LN** | Arquiva no IDM e lança no Infor ERP (LN) para CloudSuite. |
| **Infor IDM + M3** | Arquiva no IDM e lança no Infor M3 para CloudSuite. |
| **Infor IDM + M3 (toml)** | Como acima, mas o mapeamento M3 é um ficheiro TOML (por exemplo, criado com o rule manager). |

## Campos comuns

Estes campos existem em todos os tipos de exportação:

| Campo | Descrição |
| --- | --- |
| **Title** | Nome da configuração de exportação, apresentado na lista de exportações. |
| **Sub-Organization** (opcional) | Se estiver vazio, a exportação aplica-se à organização principal. Se estiver selecionada, aplica-se apenas a essa suborganização. |
| **Document Type** | O tipo de documento ao qual esta exportação se aplica. |

## Campos por tipo de exportação

### Webhook

<figure><img src="../../../.gitbook/assets/prior-t006-pt.png" alt="Configuração de exportação Webhook"><figcaption><p>Configuração de exportação Webhook</p></figcaption></figure>

| Campo | Descrição |
| --- | --- |
| **Export URL** | O URL de destino para o qual o documento é enviado. |

### SFTP

<figure><img src="../../../.gitbook/assets/prior-t007-pt.png" alt="Configuração de exportação SFTP"><figcaption><p>Configuração de exportação SFTP</p></figcaption></figure>

| Campo | Descrição |
| --- | --- |
| **Username** | Nome de utilizador do servidor SFTP. |
| **Password** | Palavra-passe da conta SFTP. A conta precisa de acesso de escrita à pasta. |
| **Server URL** | Nome do anfitrião ou endereço IP do servidor SFTP. |
| **Port** | Porta do servidor SFTP. |
| **Folder** | Caminho no servidor para onde os documentos são carregados (por exemplo, `/incoming/invoices/`). A pasta tem de existir e permitir escrita. |
| **XSLT File (optional)** | Transforma o formato de exportação predefinido do DocBits. Use-o apenas se o sistema recetor precisar de uma estrutura diferente. Deixe-o vazio se o formato predefinido for suficiente. |

**Definições avançadas**

| Definição | Descrição |
| --- | --- |
| **Filename Export Mode** | Se o ficheiro exportado mantém o nome de ficheiro original ou é renomeado com o ID do documento no DocBits. |
| **Include Document History** | Se estiver ativada, o ficheiro exportado inclui o histórico do documento, com base nos registos disponíveis no painel. |

<figure><img src="../../../.gitbook/assets/prior-u016-pt.png" alt="Opções avançadas da exportação SFTP"><figcaption><p>Opções avançadas da exportação SFTP</p></figcaption></figure>

### Infor Export to SFTP

<figure><img src="../../../.gitbook/assets/prior-u017-pt.png" alt="Configuração de exportação Infor Export to SFTP"><figcaption><p>Configuração de exportação Infor Export to SFTP</p></figcaption></figure>

| Campo | Descrição |
| --- | --- |
| **IDM Mapping File** | Selecione um ficheiro de mapeamento no gestor de ficheiros. Consulte o [Guia de mapeamento IDM](../../../infor-integration-and-configuration/exporting-to-infor/creating-an-idm-mapping-file.md). |
| **BOD Mapping File** | Selecione um ficheiro de mapeamento no gestor de ficheiros. Consulte o [Guia de mapeamento BOD](../../../infor-integration-and-configuration/exporting-to-infor/creating-a-bod-mapping-file.md). |
| **Folder** | Caminho no servidor para onde os documentos são carregados (por exemplo, `/incoming/invoices/`). A pasta tem de existir e permitir escrita. |

### SMB

<figure><img src="../../../.gitbook/assets/prior-u018-pt.png" alt="Configuração de exportação SMB"><figcaption><p>Configuração de exportação SMB</p></figcaption></figure>

| Campo | Descrição |
| --- | --- |
| **Username** | Nome de utilizador da partilha SMB. |
| **Password** | Palavra-passe para a autenticação SMB. |
| **Server URL** | Endereço do servidor SMB. |
| **Port** | Porta da partilha SMB. |
| **Folder** | Caminho da pasta dentro da partilha onde os documentos são guardados (por exemplo, `/incoming/invoices/`). A pasta tem de existir e permitir escrita. |
| **JPL Mapping File (optional)** | Transforma os dados exportados antes de serem escritos na partilha. Use-o apenas se os dados tiverem de corresponder a uma formatação externa ou às expectativas do sistema. Deixe-o vazio se não for necessária nenhuma transformação. |

### Infor IDM

<figure><img src="../../../.gitbook/assets/prior-u019-pt.png" alt="Configuração de exportação Infor IDM"><figcaption><p>Configuração de exportação Infor IDM</p></figcaption></figure>

| Campo | Descrição |
| --- | --- |
| **ION Mapping File** | Selecione um ficheiro de mapeamento no gestor de ficheiros. |
| **IDM Mapping File** | Selecione um ficheiro de mapeamento no gestor de ficheiros. Consulte o [Guia de mapeamento IDM](../../../infor-integration-and-configuration/exporting-to-infor/creating-an-idm-mapping-file.md). |
| **Cloud / On-Prem toggle** | Cloud: selecione esta opção para Infor CloudSuite. On-Prem: selecione-a se o Infor for alojado por si. |

### Infor ION

<figure><img src="../../../.gitbook/assets/prior-u020-pt.png" alt="Configuração de exportação Infor ION"><figcaption><p>Configuração de exportação Infor ION</p></figcaption></figure>

| Campo | Descrição |
| --- | --- |
| **ION Mapping File** | Selecione um ficheiro de mapeamento no gestor de ficheiros. |
| **BOD Mapping File** | Selecione um ficheiro de mapeamento no gestor de ficheiros. Consulte o [Guia de mapeamento BOD](../../../infor-integration-and-configuration/exporting-to-infor/creating-a-bod-mapping-file.md). |
| **Cloud / On-Prem toggle** | Cloud: selecione esta opção para Infor CloudSuite. On-Prem: selecione-a se o Infor for alojado por si. |

### Infor IDM + ION BOD

<figure><img src="../../../.gitbook/assets/prior-u021-pt.png" alt="Configuração de exportação Infor IDM + ION BOD"><figcaption><p>Configuração de exportação Infor IDM + ION BOD</p></figcaption></figure>

| Campo | Descrição |
| --- | --- |
| **ION Mapping File** | Selecione um ficheiro de mapeamento no gestor de ficheiros. |
| **IDM Mapping File** | Selecione um ficheiro de mapeamento no gestor de ficheiros. Consulte o [Guia de mapeamento IDM](../../../infor-integration-and-configuration/exporting-to-infor/creating-an-idm-mapping-file.md). |
| **BOD Mapping File** | Selecione um ficheiro de mapeamento no gestor de ficheiros. Consulte o [Guia de mapeamento BOD](../../../infor-integration-and-configuration/exporting-to-infor/creating-a-bod-mapping-file.md). |
| **Cloud / On-Prem toggle** | Cloud: selecione esta opção para Infor CloudSuite. On-Prem: selecione-a se o Infor for alojado por si. |

### Infor IDM + LN (CloudSuite)

<figure><img src="../../../.gitbook/assets/prior-u022-pt.png" alt="Configuração de exportação Infor IDM + LN"><figcaption><p>Configuração de exportação Infor IDM + LN</p></figcaption></figure>

| Campo | Descrição |
| --- | --- |
| **ION Mapping File** | Selecione um ficheiro de mapeamento no gestor de ficheiros. |
| **IDM Mapping File** | Selecione um ficheiro de mapeamento no gestor de ficheiros. Consulte o [Guia de mapeamento IDM](../../../infor-integration-and-configuration/exporting-to-infor/creating-an-idm-mapping-file.md). |
| **LN Mapping File** | Selecione um ficheiro de mapeamento no gestor de ficheiros. Consulte o [Exemplo de mapeamento LN](../../../infor-integration-and-configuration/exporting-to-infor/ln/example-export-ln/). |

### Infor IDM + M3 (CloudSuite)

<figure><img src="../../../.gitbook/assets/prior-u023-pt.png" alt="Configuração de exportação Infor IDM + M3"><figcaption><p>Configuração de exportação Infor IDM + M3</p></figcaption></figure>

| Campo | Descrição |
| --- | --- |
| **ION Mapping File** | Selecione um ficheiro de mapeamento no gestor de ficheiros. |
| **IDM Mapping File** | Selecione um ficheiro de mapeamento no gestor de ficheiros. Consulte o [Guia de mapeamento IDM](../../../infor-integration-and-configuration/exporting-to-infor/creating-an-idm-mapping-file.md). |
| **M3 Mapping File** | Selecione um ficheiro de mapeamento no gestor de ficheiros. Consulte o [Exemplo de mapeamento M3](../../../infor-integration-and-configuration/exporting-to-infor/m3/example-export-m3.md). |

### Infor IDM + M3 (toml) (CloudSuite)

[Exportar para o M3 com um mapeamento TOML](../../../infor-integration-and-configuration/exporting-to-infor/m3/toml-mapping.md)

<figure><img src="../../../.gitbook/assets/prior-u024-pt.png" alt="Configuração de exportação Infor IDM + M3 com TOML"><figcaption><p>Configuração de exportação Infor IDM + M3 com TOML</p></figcaption></figure>

| Campo | Descrição |
| --- | --- |
| **ION Mapping File** | Selecione um ficheiro de mapeamento no gestor de ficheiros. |
| **IDM Mapping File** | Selecione um ficheiro de mapeamento no gestor de ficheiros. Consulte o [Guia de mapeamento IDM](../../../infor-integration-and-configuration/exporting-to-infor/creating-an-idm-mapping-file.md). |
| **M3 toml Mapping File** | Selecione um ficheiro de mapeamento no gestor de ficheiros, ou use a opção **Select TOML** para usar um ficheiro TOML criado com o rule manager. Consulte o [Guia do Rule Manager](rule-manager/README.md). |

## Tutorial em vídeo: Configurar e testar a exportação para o ERP

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/erp-export-admin/v1/pt.mp4" %}
Configurar e testar a exportação para o ERP
{% endembed %}

[Ver com legendas e capítulos](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/erp-export-admin/v1/pt.html)

O vídeo usa uma configuração de teste dedicada com faturas sintéticas e um recetor de teste que não efetua lançamentos num ERP de produção. Alguns rótulos nativos do produto podem permanecer noutro idioma; os identificadores técnicos dos campos são preservados.

### Passos mostrados no vídeo

1. Na configuração de exportação, verifique o tipo de documento, a organização e o tipo de exportação. O exemplo usa uma exportação Generic API na nuvem. As credenciais (JSON) e o mapeamento de campos TOML são ficheiros separados.
2. Carregue o ficheiro de mapeamento TOML corrigido e guarde a configuração. Abra-a novamente para confirmar que a alteração foi guardada.
3. Regresse à fatura cuja exportação falhou e reinicie a exportação uma vez. Aguarde que o processamento termine; a simples aceitação do pedido não comprova que a transmissão foi bem-sucedida.
4. Verifique que o DocBits mostra a fatura como concluída e que o comprovativo de receção do recetor coincide com a fatura (número da fatura, fornecedor, montante, moeda).

<figure><img src="../../../.gitbook/assets/admin-configuration-pt-recovery-export-v1.png" alt="Configuração de exportação limitada ao tipo de documento de formação"><figcaption><p>Configuração de exportação limitada ao tipo de documento de formação.</p></figcaption></figure>

<figure><img src="../../../.gitbook/assets/admin-receipt-pt-recovery-export-v1.png" alt="Comprovativo de receção no recetor de teste; sem lançamento no ERP"><figcaption><p>Comprovativo de receção no recetor de teste. Um comprovativo confirma a transmissão, não um lançamento no ERP.</p></figcaption></figure>

{% hint style="info" %}
No vídeo, o número da fatura enviado ao recetor provém do campo `invoice_id` do DocBits. O teste cobre apenas os dados de cabeçalho. As linhas da fatura e os lançamentos no ERP exigem verificações de negócio próprias em cada projeto. Em projetos reais, o sistema de destino, as permissões e a suborganização têm de corresponder ao processo pretendido.
{% endhint %}

## Faturas para Infor LN e CSD

Consulte [Infor LN](../../../infor-integration-and-configuration/exporting-to-infor/ln/README.md), [Infor CSD](../../../infor-integration-and-configuration/exporting-to-infor/csd/README.md) e a [lista de verificação](../../../infor-integration-and-configuration/exporting-to-infor/integration-checklist.md). Use a interface e o mapeamento acordados para o ERP de destino.
