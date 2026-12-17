# Teste sua conexão BOD com Postman

## Visão Geral

Esta página explica como verificar o processamento bem-sucedido do seu BOD (Business Object Document) usando o Postman. Você testará o endpoint relevante da API enviando uma solicitação com seu arquivo de mapeamento BOD. Siga os passos abaixo para concluir o processo.

## Acessando sua Chave de API e Arquivo de Mapeamento BOD

### Recuperando sua Chave de API

1.  Vá para **Settings → System & Administration → Integration & SSO**.

    <figure><img src="../../.gitbook/assets/test-bod-connection-integration-sso-20261014.png" alt="The API Keys table on the Integration &amp; SSO settings page, showing each key's masked prefix, name, expiry, last use, status, copy icon and three-dot Actions menu."><figcaption><p>A tabela <strong>API Keys</strong> na página <strong>Integration &amp; SSO</strong>. Cada linha mostra o prefixo mascarado da chave, nome, validade, último uso e status.</p></figcaption></figure>
2.  Você pode copiar sua **API key** manualmente ou clicar no botão de copiar para copiá-la para a área de transferência.

    <figure><img src="../../.gitbook/assets/test-bod-connection-api-key-copy-20261014.png" alt="Close-up of an API key row in the API Keys table: the masked key prefix, its copy icon, the key name and the three-dot Actions menu."><figcaption><p>Clique no ícone de copiar ao lado de uma chave para copiar seu valor. Por segurança, a tabela mostra apenas o prefixo da chave seguido de `****`; a chave completa é exibida apenas uma vez, quando a chave é criada. Se você não tiver mais a chave completa, crie uma nova conforme descrito em <a href="../../administration-and-setup/settings/global-settings/integration/api-key-management.md">Gestão de Chaves de API</a>.</p></figcaption></figure>

    A lista de chaves, o ícone de copiar e o menu de três pontos **Actions** são descritos em detalhes na página [Gestão de Chaves de API](../../administration-and-setup/settings/global-settings/integration/api-key-management.md).

### **Baixando o Arquivo de Mapeamento BOD**

1.  Vá para **Settings → Document Processing → Export**.

    <figure><img src="../../.gitbook/assets/test-bod-connection-export-list-20261014.png" alt="The Export settings list with one Infor ION export configuration and its row action menu open, showing Deactivate, Edit and Delete."><figcaption><p>A lista <strong>Export</strong>. Cada linha é uma configuração de exportação; a coluna <strong>Export Method</strong> mostra como os documentos são enviados.</p></figcaption></figure>
2.  Na coluna **Actions** da entrada de exportação relevante, clique no menu de três pontos e selecione **Edit**.

    <figure><img src="../../.gitbook/assets/test-bod-connection-export-list-20261014.png" alt="The Export list with the three-dot Actions menu open on the first row, showing Deactivate, Edit and Delete."><figcaption><p>O menu <strong>Actions</strong> da linha está aberto com <strong>Edit</strong> disponível. <strong>Edit</strong> abre a configuração de exportação; <a href="../../administration-and-setup/settings/document-processing/export/README.md">Export</a> explica cada coluna e ação.</p></figcaption></figure>
3.  Localize o campo **BOD Mapping File** e clique no botão **Download** para salvá-lo.

    <figure><img src="../../.gitbook/assets/test-bod-connection-bod-mapping-20261014.png" alt="The Infor IDM + ION BOD export configuration form in edit mode, showing the ION API File, IDM Mapping File and BOD Mapping File fields, each with a Download button."><figcaption><p>A configuração de exportação no modo de edição. Em <strong>Export Configuration</strong>, o campo <strong>BOD Mapping File</strong> tem um botão <strong>Download</strong> que salva o arquivo de mapeamento (BOD-Mapping.properties) no seu computador. Para editar esse arquivo, consulte <a href="../../infor-integration-and-configuration/exporting-to-infor/creating-a-bod-mapping-file.md">Criando um Arquivo de Mapeamento BOD</a>.</p></figcaption></figure>

## Teste o Endpoint no Postman

1.  **Cole o Comando cURL no Postman**

    Abra o Postman e cole o seguinte comando cURL na seção **Import**. O Postman configurará automaticamente a solicitação.

    ```bash
    curl -X 'POST' \
      'https://api.docbits.com/prod-api/import/purchase_order_bod' \
      -H 'accept: application/json' \
      -H 'X-API-KEY:' \
      -H 'Content-Type: multipart/form-data' \
      -F 'org_id=' \
      -F 'sub_org_id=' \
      -F 'file=@file.xml;type=text/xml' \
      -F 'custom_fields_mapping='
    ```

    <figure><img src="../../.gitbook/assets/test_bod_connection_postman_4.png" alt="Postman's start screen with the Import and New buttons in the top bar."><figcaption><p>No Postman, o botão <strong>Import</strong> fica na barra superior da janela.</p></figcaption></figure>

    <figure><img src="../../.gitbook/assets/test_bod_connection_postman_5.png" alt="Postman's Import dialog with the 'Paste cURL to import' field."><figcaption><p>Na caixa de diálogo <strong>Import</strong>, cole o comando cURL acima no campo <strong>Paste cURL to import</strong>. O Postman o transforma em uma solicitação pronta.</p></figcaption></figure>
2.  **Defina a Chave de API**\
    Vá para a aba **Headers**, localize o cabeçalho `X-API-KEY` e cole sua chave de API na coluna **Value**.

    <figure><img src="../../.gitbook/assets/test_bod_connection_postman_6.png" alt="The imported Postman request with the Headers tab open and the X-API-KEY header row."><figcaption><p>A aba <strong>Headers</strong> da solicitação importada. Cole a chave de API que você copiou no DocBits na coluna <strong>Value</strong> da linha <code>X-API-KEY</code>.</p></figcaption></figure>
3.  **Faça o Upload do Arquivo BOD**\
    Vá para a aba **Body**, localize a chave `file`, clique em **Select Files** na coluna **Value** e faça o upload do seu arquivo BOD XML.

    <figure><img src="../../.gitbook/assets/test_bod_connection_postman_7.png" alt="The Postman request with the Body tab open in form-data mode and the Select Files button on the file row."><figcaption><p>A aba <strong>Body</strong> no modo <strong>form-data</strong>. Na linha <code>file</code>, clique em <strong>Select Files</strong> e escolha o arquivo BOD XML que você deseja testar.</p></figcaption></figure>
4.  **Envie a Solicitação**\
    Clique em **Send** para fazer a chamada da API.

    <figure><img src="../../.gitbook/assets/test_bod_connection_postman_8.png" alt="The completed Postman request with the Send button in the request bar."><figcaption><p>Com a chave e o arquivo definidos, clique em <strong>Send</strong> para executar a solicitação na API do DocBits.</p></figcaption></figure>
5.  **Verifique a Resposta**\
    Verifique a resposta para confirmar que seu BOD foi processado com sucesso.

    <figure><img src="../../.gitbook/assets/test_bod_connection_postman_9.png" alt="The Postman response pane showing Status 200 OK and a JSON body with success true."><figcaption><p>Uma chamada bem-sucedida retorna <strong>200 OK</strong> e um corpo JSON com <code>"success": true</code> — o BOD foi processado.</p></figcaption></figure>
