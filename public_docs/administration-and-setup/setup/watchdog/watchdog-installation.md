# Instalação do WatchDog

**Antes de começar: pré-requisitos e pastas**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-installation-setup-part1/v1/pt.mp4" %}

**Baixar, vincular e instalar o serviço**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-installation-setup-part2/v1/pt.mp4" %}

**Iniciar, verificar, parar e remover**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-installation-setup-part3/v1/pt.mp4" %}

**Opções de linha de comando e autenticação**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-installation-setup-part4/v1/pt.mp4" %}

<figure><img src="../../../.gitbook/assets/watchdog-setup-1164-pt.svg" alt="Instalar o WatchDog no Windows"><figcaption><p>Etapas para instalar o serviço e confirmar a conexão com a organização.</p></figcaption></figure>

> **Recomendado:** Use a configuração moderna descrita abaixo. As configurações do WatchDog agora são criadas diretamente no aplicativo DocBits — não são necessários arquivos de configuração locais.

## Pré-requisitos

* Windows Server ou Windows 10/11
* Acesso de administrador
* Conectividade de rede com a API do DocBits
* Chave de API do DocBits (disponível em Configurações → WatchDog → aba **Em geral**)

## Etapas de instalação

### 1. Criar as pastas necessárias

Crie um diretório principal e subpastas para o WatchDog:

```
C:\WatchDog\              ← WatchDog executable
C:\WatchDog\Import\       ← Watch folder for incoming documents
C:\WatchDog\Processed\    ← Success folder for processed documents
C:\WatchDog\Export\        ← Export folder for exported files
```

> **Observação:** Recomenda-se usar caminhos locais. Caminhos de rede UNC (por exemplo, `\\server\share`) são suportados, mas podem exigir um Polling Observer para uma detecção confiável de arquivos.

### 2. Baixar o WatchDog

Baixe o `WatchDog.exe` no aplicativo DocBits:

**Configurações → WatchDog → Em geral → Baixe agora**

<figure><img src="../../../.gitbook/assets/watchdog-download-1164-pt.png" alt="Baixe o WatchDog com o botão Baixe agora"><figcaption><p>A imagem mostra um ambiente de teste. Baixe o programa no ambiente DocBits da sua organização.</p></figcaption></figure>

Coloque o arquivo `WatchDog.exe` baixado em `C:\WatchDog\`.

### 3. Configurar a conexão com a API

Abra o **Prompt de Comando (CMD)** como **administrador** e execute:

```powershell
cd C:\WatchDog
WatchDog.exe -api YOUR_API_KEY
```

Isso conecta o WatchDog à sua organização no DocBits e busca as configurações automaticamente.

### 4. Instalar como serviço do Windows

```powershell
WatchDog.exe install
```

### 5. Iniciar o serviço

```powershell
WatchDog.exe start
```

### 6. Criar configurações no DocBits

No DocBits, acesse **Configurações → WatchDog → Configurações**:

<figure><img src="../../../.gitbook/assets/watchdog-config-1164-pt.png" alt="Aba Configurações com as opções de criar uma importação ou uma exportação"><figcaption><p>Confira a suborganização, o tipo de documento e o status de cada configuração.</p></figcaption></figure>

* Clique em **Nova configuração de importação** para configurar as pastas monitoradas
* Clique em **Nova configuração de exportação** para configurar os destinos de exportação

> **Importante:** As configurações de exportação exigem um **tipo de documento**. Todas as configurações são gerenciadas de forma centralizada no DocBits, não em arquivos de configuração locais.

### 7. Definir a inicialização automática

1. Abra **Serviços** (`Win + R` → `services.msc`)
2. Localize o **WatchDog** na lista de serviços
3. Clique duas vezes para abrir as propriedades
4. Defina o **Tipo de inicialização** como **Automático (Atraso na Inicialização)**
5. Clique em **OK**

## Verificar a instalação

Após a instalação, verifique o status do WatchDog no DocBits:

**Configurações → WatchDog → Em geral**

<figure><img src="../../../.gitbook/assets/watchdog-online-1164-pt.png" alt="Status do serviço WatchDog com a última conexão, a versão e os recursos do sistema"><figcaption><p>O campo “Disco grátis” indica o espaço livre em disco. Para confirmar o recebimento de um documento, consulte a aba Registros.</p></figcaption></figure>

* ✅ **Online** — o WatchDog está conectado e enviando heartbeats
* Confira a versão e o horário da última conexão. Depois [configure as pastas](watchdog-v2-configuration.md) e teste a importação de um documento. Em caso de falha, consulte a [FAQ do administrador](watchdog-admin-faq.md).

## Referência de comandos

| Comando | Descrição |
| :--- | :--- |
| `WatchDog.exe -api KEY` | Configura a chave de API |
| `WatchDog.exe install` | Instala como serviço do Windows |
| `WatchDog.exe start` | Inicia o serviço |
| `WatchDog.exe stop` | Para o serviço |
| `WatchDog.exe debug` | Executa em modo console (para solução de problemas) |
| `WatchDog.exe remove` | Desinstala o serviço |
| `WatchDog.exe --version` | Exibe a versão atual |
| `WatchDog.exe --list-folders` | Lista as pastas monitoradas configuradas |
| `WatchDog.exe --add-folder PATH` | Adiciona uma pasta monitorada |
| `WatchDog.exe --remove-folder PATH` | Remove uma pasta monitorada |

---

## Legado: configuração V1 (obsoleta)

O método de configuração V1 abaixo, com arquivos de configuração locais, está **obsoleto**. Use a configuração moderna baseada em API descrita acima.

<details>
<summary>Configuração V1 (clique para expandir)</summary>

As quatro imagens a seguir mostram a interface antiga em inglês. Para instalar a versão atual, siga as etapas acima.

### Configurando o WatchDog no DocBits (V1)

1. **Acessar as configurações do WatchDog**
   * Acesse **Configurações → Sistema e administração → WatchDog**
2. **Configurações de pasta**
   * Defina os caminhos: `C:/WatchDog/Read` e `C:/WatchDog/Processed`

   <figure><img src="../../../.gitbook/assets/watchdog_folder_settings.png" alt="V1 · Pastas de entrada e saída"><figcaption><p>Pastas de entrada e saída (imagem de arquivo da versão 1 em inglês).</p></figcaption></figure>

3. **Configurações gerais**
   * Selecione os tipos de documento e configure o destino de exportação

   <figure><img src="../../../.gitbook/assets/watchdog_general_settings_doctypes.png" alt="V1 · Tipos de documento e destino"><figcaption><p>Tipos de documento e destino (imagem de arquivo da versão 1 em inglês).</p></figcaption></figure>

4. **Configurações de exportação**
   * Mostra as exportações configuradas para processamento local

   <figure><img src="../../../.gitbook/assets/watchdog_export_configurations_list.png" alt="V1 · Lista de configurações de exportação"><figcaption><p>Lista de configurações de exportação (imagem de arquivo da versão 1 em inglês).</p></figcaption></figure>

5. **Baixar configuração**
   * Baixe o `watchdog-config.json` e coloque-o em `C:\WatchDog\`

   <figure><img src="../../../.gitbook/assets/watchdog_download_configuration.png" alt="V1 · Download do arquivo de configuração"><figcaption><p>Download do arquivo de configuração (imagem de arquivo da versão 1 em inglês).</p></figcaption></figure>

</details>

**Guias relacionados** · [WatchDog](README.md)
