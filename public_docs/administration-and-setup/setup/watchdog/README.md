# WatchDog

**1. O que é o WatchDog e onde ele é executado**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-overview-part1/v1/pt.mp4" %}

**2. Como funciona e como se diferencia da nuvem**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-overview-part2/v1/pt.mp4" %}

**3. O caminho de um documento pelo sistema**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-overview-part3/v1/pt.mp4" %}

<figure><img src="../../../.gitbook/assets/watchdog-overview-pt.svg" alt="WatchDog: monitorização de pastas, processamento no DocBits e destinos de exportação."><figcaption><p>WatchDog: monitorização de pastas, processamento no DocBits e destinos de exportação.</p></figcaption></figure>

<figure><img src="../../../.gitbook/assets/watchdog-route-1164-pt.svg" alt="Como acompanhar um documento"><figcaption><p>Da pasta monitorada à entrega do arquivo, acompanhe o mesmo documento pelo ID.</p></figcaption></figure>

O **WatchDog** é um serviço on-premise baseado em Windows que monitora pastas locais em busca de documentos recebidos, envia-os para a DocBits Cloud para processamento e exporta os documentos finalizados de volta para pastas locais ou sistemas ERP.

O WatchDog aguarda o fim da gravação do arquivo na pasta local ou de rede antes de enviá-lo ao DocBits. Se o documento não chegar ao ERP, confira a conexão em **Em geral** e procure o ID do documento em **Registros**. Verifique a pasta de destino antes de enviar o arquivo outra vez.

## Principais Recursos

* **Monitoramento automático de pastas** — observa caminhos locais e caminhos de rede UNC em busca de novos PDFs
* **Suporte a várias configurações** — várias configurações de importação/exportação por instância
* **6 métodos de exportação** — pasta local, Infor IDM, Infor BOD, ION API, GLS840MI, REST API
* **Atualização automática** — em caso de falha, o serviço volta à versão anterior
* **Gerenciamento remoto** — reinicie, atualize e configure pela interface do DocBits

## Início Rápido

<figure><img src="../../../.gitbook/assets/watchdog-download-1164-pt.png" alt="Baixe o WatchDog com o botão Baixe agora"><figcaption><p>A imagem mostra um ambiente de teste. Baixe o programa no ambiente DocBits da sua organização.</p></figcaption></figure>

### 1. Baixe o WatchDog

Baixe o `WatchDog.exe` em **Configurações → WatchDog → Em geral → Baixe agora** no aplicativo DocBits.

### 2. Configure a chave de API <a href="#id-2.-configure-com-a-api-key" id="id-2.-configure-com-a-api-key"></a>

Abra o **Prompt de Comando** como **administrador** e execute:

```powershell
WatchDog.exe -api YOUR_API_KEY
```

> **Nota:** A chave de API está disponível nas configurações do DocBits, na aba **Em geral** do WatchDog. Ela conecta o WatchDog à sua organização no DocBits.

### 3. Instale como Serviço do Windows

```powershell
WatchDog.exe install
WatchDog.exe start
```

### 4. Crie as Configurações no DocBits

Todas as configurações de importação e exportação são criadas diretamente no **aplicativo DocBits**:

**Configurações → WatchDog → Configurações**

<figure><img src="../../../.gitbook/assets/watchdog-config-1164-pt.png" alt="Aba Configurações com as opções de criar uma importação ou uma exportação"><figcaption><p>Confira a suborganização, o tipo de documento e o status de cada configuração.</p></figcaption></figure>

* Em **Nova configuração de importação**, escolha as pastas monitoradas e os tipos de documento.
* Em **Nova configuração de exportação**, defina o destino e o modelo XSLT, se necessário.

> **Importante:** As configurações de exportação exigem um **tipo de documento** (`doc_type`). Configurações sem tipo de documento serão rejeitadas.

### 5. Início Automático (Opcional)

Para iniciar o WatchDog automaticamente na inicialização:

1. Abra **Serviços** (`Win + R` → `services.msc`)
2. Encontre **WatchDog** na lista
3. Defina **Tipo de inicialização** como **Automático (Atraso na Inicialização)**

## Referência de Comandos

| Comando | Descrição |
| :--- | :--- |
| `WatchDog.exe -api KEY` | Configura a API Key e conecta ao DocBits |
| `WatchDog.exe install` | Instala como Serviço do Windows |
| `WatchDog.exe start` | Inicia o serviço |
| `WatchDog.exe stop` | Para o serviço |
| `WatchDog.exe debug` | Executa em modo console para solução de problemas |
| `WatchDog.exe --version` | Mostra a versão atual |
| `WatchDog.exe --list-folders` | Lista as pastas monitoradas configuradas |
| `WatchDog.exe remove` | Desinstala o serviço |

## Mais Recursos

* [Instalação do WatchDog](watchdog-installation.md)
* [Configuração do WatchDog](watchdog-v2-configuration.md)
* [FAQ do Administrador do WatchDog](watchdog-admin-faq.md)
