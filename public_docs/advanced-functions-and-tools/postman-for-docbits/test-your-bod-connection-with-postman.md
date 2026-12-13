# Testez votre connexion BOD avec Postman

## Aperçu

Cette page explique comment vérifier le traitement réussi de votre BOD (Business Object Document) en utilisant Postman. Vous allez tester le point de terminaison API pertinent en envoyant une requête avec votre fichier de mappage BOD. Suivez les étapes ci-dessous pour compléter le processus.

## Accéder à votre Clé API et Fichier de mappage BOD

### Récupérer votre Clé API

1.  Allez dans **Settings → Système et Administration → Intégration et SSO**.

    Ouvrez les paramètres d’intégration · [Intégration et SSO](../../administration-and-setup/settings/global-settings/integration/README.md)
2.  Vous pouvez soit copier manuellement votre **clé API**, soit cliquer sur le bouton de copie pour la copier dans votre presse-papiers.

    Copiez uniquement la clé du système visé. Ne la faites pas figurer dans les exemples ou les captures. · [Gestion des clés API](../../administration-and-setup/settings/global-settings/integration/api-key-management.md)

### **Télécharger le Fichier de mappage BOD**

1.  Allez dans **Settings → Document Processing → Exporter**.

    Vérifiez la configuration de l’export dans le guide · [Exportation](../../administration-and-setup/settings/document-processing/export.md)
2.  Dans la colonne **Actions** de l'entrée d'exportation pertinente, cliquez sur le menu à trois points et sélectionnez **Éditer**.

    Vérifiez que la ligne correspond au type de document et au système cible.
3.  Localisez le **Fichier de mappage BOD** et cliquez sur le bouton **Télécharger** pour l'enregistrer.

    Comparez le fichier téléchargé avec le guide · [Créer un fichier de mappage BOD](../../infor-integration-and-configuration/exporting-to-infor/creating-a-bod-mapping-file.md)

## Testez le Point de Terminaison dans Postman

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

    ![](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/refs/heads/main/public_docs/.gitbook/assets/test_bod_connection_postman_4.png)

    ![](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/refs/heads/main/public_docs/.gitbook/assets/test_bod_connection_postman_5.png)
2.  **Définissez la Clé API**\
    Allez dans l'onglet **Headers**, localisez l'en-tête `X-API-KEY` et collez votre clé API dans la colonne **Value**.

    ![](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/refs/heads/main/public_docs/.gitbook/assets/test_bod_connection_postman_6.png)
3.  **Téléchargez le Fichier BOD**\
    Allez dans l'onglet **Body**, localisez la clé `file`, puis cliquez sur **Select Files** dans la colonne **Value** et téléchargez votre fichier BOD XML.

    ![](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/refs/heads/main/public_docs/.gitbook/assets/test_bod_connection_postman_7.png)
4.  **Envoyez la Requête**\
    Cliquez sur **Send** pour effectuer l'appel API.

    ![](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/refs/heads/main/public_docs/.gitbook/assets/test_bod_connection_postman_8.png)
5.  **Vérifiez la Réponse**\
    Vérifiez la réponse pour confirmer que votre BOD a été traité avec succès.

    ![](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/refs/heads/main/public_docs/.gitbook/assets/test_bod_connection_postman_9.png)

**Guides associés** · [Postman pour DocBits](README.md)
