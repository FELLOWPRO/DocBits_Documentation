# Testez votre connexion BOD avec Postman

## Aperçu

Cette page explique comment vérifier le traitement réussi de votre BOD (Business Object Document) avec Postman. Vous allez tester le point de terminaison API concerné en envoyant une requête avec votre fichier de mappage BOD. Suivez les étapes ci-dessous pour terminer le processus.

## Accéder à votre clé API et à votre fichier de mappage BOD

### Récupérer votre clé API

1.  Allez dans **Settings → System & Administration → Integration & SSO**.

    <figure><img src="../../.gitbook/assets/test-bod-connection-integration-sso-20261014.png" alt="The API Keys table on the Integration &amp; SSO settings page, showing each key's masked prefix, name, expiry, last use, status, copy icon and three-dot Actions menu."><figcaption><p>Le tableau <strong>API Keys</strong> de la page <strong>Integration &amp; SSO</strong>. Chaque ligne affiche le préfixe masqué de la clé, son nom, son expiration, sa dernière utilisation et son statut.</p></figcaption></figure>
2.  Vous pouvez copier manuellement votre **API key** ou cliquer sur le bouton de copie pour la copier dans votre presse-papiers.

    <figure><img src="../../.gitbook/assets/test-bod-connection-api-key-copy-20261014.png" alt="Close-up of an API key row in the API Keys table: the masked key prefix, its copy icon, the key name and the three-dot Actions menu."><figcaption><p>Cliquez sur l'icône de copie à côté d'une clé pour copier sa valeur. Pour des raisons de sécurité, le tableau n'affiche que le préfixe de la clé suivi de `****` ; la clé complète n'est affichée qu'une fois, lors de sa création. Si vous n'avez plus la clé complète, créez-en une nouvelle comme décrit dans <a href="../../administration-and-setup/settings/global-settings/integration/api-key-management.md">Gestion des clés API</a>.</p></figcaption></figure>

    La liste des clés, l'icône de copie et le menu à trois points **Actions** sont décrits en détail sur la page [Gestion des clés API](../../administration-and-setup/settings/global-settings/integration/api-key-management.md).

### **Télécharger le fichier de mappage BOD**

1.  Allez dans **Settings → Document Processing → Export**.

    <figure><img src="../../.gitbook/assets/test-bod-connection-export-list-20261014.png" alt="The Export settings list with one Infor ION export configuration and its row action menu open, showing Deactivate, Edit and Delete."><figcaption><p>La liste <strong>Export</strong>. Chaque ligne correspond à une configuration d'export ; la colonne <strong>Export Method</strong> indique comment les documents sont envoyés.</p></figcaption></figure>
2.  Dans la colonne **Actions** de l'entrée d'export concernée, cliquez sur le menu à trois points et sélectionnez **Edit**.

    <figure><img src="../../.gitbook/assets/test-bod-connection-export-list-20261014.png" alt="The Export list with the three-dot Actions menu open on the first row, showing Deactivate, Edit and Delete."><figcaption><p>Le menu <strong>Actions</strong> de la ligne est ouvert et <strong>Edit</strong> est disponible. <strong>Edit</strong> ouvre la configuration de l'export ; <a href="../../administration-and-setup/settings/document-processing/export/README.md">Exportation</a> explique chaque colonne et chaque action.</p></figcaption></figure>
3.  Repérez le **BOD Mapping File** et cliquez sur le bouton **Download** pour l'enregistrer.

    <figure><img src="../../.gitbook/assets/test-bod-connection-bod-mapping-20261014.png" alt="The Infor IDM + ION BOD export configuration form in edit mode, showing the ION API File, IDM Mapping File and BOD Mapping File fields, each with a Download button."><figcaption><p>La configuration d'export en mode édition. Sous <strong>Export Configuration</strong>, le champ <strong>BOD Mapping File</strong> dispose d'un bouton <strong>Download</strong> qui enregistre le fichier de mappage (BOD-Mapping.properties) sur votre ordinateur. Pour modifier ce fichier, consultez <a href="../../infor-integration-and-configuration/exporting-to-infor/creating-a-bod-mapping-file.md">Créer un fichier de mappage BOD</a>.</p></figcaption></figure>

## Tester le point de terminaison dans Postman

1.  **Collez la commande cURL dans Postman**

    Ouvrez Postman et collez la commande cURL suivante dans la section **Import**. Postman configurera automatiquement la requête.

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

    <figure><img src="../../.gitbook/assets/test_bod_connection_postman_4.png" alt="Postman's start screen with the Import and New buttons in the top bar."><figcaption><p>Dans Postman, le bouton <strong>Import</strong> se trouve dans la barre supérieure de la fenêtre.</p></figcaption></figure>

    <figure><img src="../../.gitbook/assets/test_bod_connection_postman_5.png" alt="Postman's Import dialog with the 'Paste cURL to import' field."><figcaption><p>Dans la boîte de dialogue <strong>Import</strong>, collez la commande cURL ci-dessus dans le champ <strong>Paste cURL to import</strong>. Postman la transforme en requête prête à l'emploi.</p></figcaption></figure>
2.  **Définissez la clé API**\
    Allez dans l'onglet **Headers**, repérez l'en-tête `X-API-KEY` et collez votre clé API dans la colonne **Value**.

    <figure><img src="../../.gitbook/assets/test_bod_connection_postman_6.png" alt="The imported Postman request with the Headers tab open and the X-API-KEY header row."><figcaption><p>L'onglet <strong>Headers</strong> de la requête importée. Collez la clé API que vous avez copiée dans DocBits dans la colonne <strong>Value</strong> de la ligne <code>X-API-KEY</code>.</p></figcaption></figure>
3.  **Téléversez le fichier BOD**\
    Allez dans l'onglet **Body**, repérez la clé `file`, puis cliquez sur **Select Files** dans la colonne **Value** et téléversez votre fichier BOD XML.

    <figure><img src="../../.gitbook/assets/test_bod_connection_postman_7.png" alt="The Postman request with the Body tab open in form-data mode and the Select Files button on the file row."><figcaption><p>L'onglet <strong>Body</strong> en mode <strong>form-data</strong>. Sur la ligne <code>file</code>, cliquez sur <strong>Select Files</strong> et choisissez le fichier XML BOD que vous souhaitez tester.</p></figcaption></figure>
4.  **Envoyez la requête**\
    Cliquez sur **Send** pour effectuer l'appel API.

    <figure><img src="../../.gitbook/assets/test_bod_connection_postman_8.png" alt="The completed Postman request with the Send button in the request bar."><figcaption><p>Une fois la clé et le fichier configurés, cliquez sur <strong>Send</strong> pour exécuter la requête auprès de l'API DocBits.</p></figcaption></figure>
5.  **Vérifiez la réponse**\
    Vérifiez la réponse pour confirmer que votre BOD a été traité avec succès.

    <figure><img src="../../.gitbook/assets/test_bod_connection_postman_9.png" alt="The Postman response pane showing Status 200 OK and a JSON body with success true."><figcaption><p>Un appel réussi renvoie <strong>200 OK</strong> et un corps JSON avec <code>"success": true</code> — le BOD a été traité.</p></figcaption></figure>
