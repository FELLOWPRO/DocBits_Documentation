# Teste sua conexão BOD com Postman

## Visão Geral

Esta página explica como verificar o processamento bem-sucedido do seu BOD (Business Object Document) usando Postman. Você testará o endpoint da API relevante enviando uma solicitação com seu arquivo de mapeamento BOD. Siga os passos abaixo para completar o processo.

## Acessando sua Chave de API e Arquivo de Mapeamento BOD

### Recuperando sua Chave de API

1.  Vá para **Settings → Sistema e Administração → Integração e SSO**.

    Abra as configurações de integração · [Integração e SSO](../../administration-and-setup/settings/global-settings/integration/README.md)
2.  Você pode copiar manualmente sua **Chave de API** ou clicar no botão de copiar para copiá-la para a área de transferência.

    Copie apenas a chave do sistema pretendido. Não a inclua em exemplos ou capturas de tela. · [Gestão de chaves API](../../administration-and-setup/settings/global-settings/integration/api-key-management.md)

### **Baixando o Arquivo de Mapeamento BOD**

1.  Vá para **Settings → Document Processing → Exportar**.

    Compare a configuração de exportação com o guia · [Exportação](../../administration-and-setup/settings/document-processing/export.md)
2.  Na coluna **Ações** da entrada de exportação relevante, clique no menu de três pontos e selecione **Edit**.

    Verifique se a entrada corresponde ao tipo de documento e ao sistema de destino.
3.  Localize o **Arquivo de mapeamento BOD** e clique no botão **Download** para salvá-lo.

    Compare o arquivo baixado com o guia · [Criar um ficheiro de mapeamento BOD](../../infor-integration-and-configuration/exporting-to-infor/creating-a-bod-mapping-file.md)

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

    ![](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/refs/heads/main/public_docs/.gitbook/assets/test_bod_connection_postman_4.png)

    ![](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/refs/heads/main/public_docs/.gitbook/assets/test_bod_connection_postman_5.png)
2.  **Defina a Chave de API**\
    Vá para a aba **Headers**, localize o cabeçalho `X-API-KEY` e cole sua chave de API na coluna **Value**.

    ![](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/refs/heads/main/public_docs/.gitbook/assets/test_bod_connection_postman_6.png)
3.  **Faça o Upload do Arquivo BOD**\
    Vá para a aba **Body**, localize a chave `file`, clique em **Select Files** na coluna **Value** e faça o upload do seu arquivo BOD XML.

    ![](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/refs/heads/main/public_docs/.gitbook/assets/test_bod_connection_postman_7.png)
4.  **Envie a Solicitação**\
    Clique em **Send** para fazer a chamada da API.

    ![](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/refs/heads/main/public_docs/.gitbook/assets/test_bod_connection_postman_8.png)
5.  **Verifique a Resposta**\
    Verifique a resposta para confirmar que seu BOD foi processado com sucesso.

    ![](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/refs/heads/main/public_docs/.gitbook/assets/test_bod_connection_postman_9.png)

**Guias relacionados** · [Postman para o DocBits](README.md)
