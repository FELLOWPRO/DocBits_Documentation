# Importer et exporter des données avec l’API DocBits

Utilisez l’API DocBits pour importer des données de référence et récupérer les données de documents traités après une notification. Votre intégration envoie les requêtes API et transfère les résultats vers votre système destinataire. La documentation interactive Swagger de l’API décrit les opérations disponibles dans votre environnement DocBits.

## Liste de contrôle pour l’administrateur et l’intégrateur <a id="admin-and-integrator-checklist"></a>

**Administrateur DocBits**

- Identifiez l’environnement de production ou sandbox, l’organisation et les éventuelles sous-organisations, les types de document et les jeux de données de référence concernés. Fournissez une clé API dédiée avec les accès nécessaires aux documents et aux données de référence, par un canal sécurisé approuvé. Définissez les responsabilités, la rotation et la révocation.
- Convenez du contrat du webhook et du point de terminaison récepteur, notamment de l’authentification, du contenu, de l’événement déclencheur et du traitement des échecs. Testez d’abord avec des données hors production. Configurez uniquement l’intégration nécessaire au flux convenu.
- Identifiez le fichier original ou traité attendu et ses pièces jointes, le mapping du système destinataire, ainsi que les responsables de la surveillance et de la résolution des échecs.

**Intégrateur du client**

- Conservez la clé en lieu sûr, limitez son utilisation et évitez de journaliser les identifiants d’accès ou le contenu des documents. Confirmez la connectivité et l’accès à l’organisation et à la sous-organisation prévues.
- Implémentez le récepteur, les appels API, le mapping, le transfert en aval, la gestion des doublons, la surveillance des erreurs et la reprise. Enregistrez les IDs des documents et les résultats des transferts pour le rapprochement.
- Vérifiez le déclencheur et le contenu convenus dans un environnement de test, puis testez le chargement, le statut, la récupération, l’accès aux fichiers, l’import des données de référence, la relecture et le transfert au destinataire avec des enregistrements représentatifs.

![Responsabilités de préparation de l’intégration API DocBits](../../.gitbook/assets/api-integration-setup-fr.png)

## Avant de commencer <a id="before-you-start"></a>

1. Demandez à votre administrateur DocBits l’URL de base de l’API, l’URL Swagger/OpenAPI, une [clé API](../../administration-and-setup/settings/global-settings/integration/api-key-management.md) et l’ID d’organisation de votre **environnement de test**. Utilisez le même environnement et la même organisation pour le webhook et les requêtes API.
2. Accordez au compte d’intégration l’accès aux documents et aux données de référence concernés. Conservez la clé dans un gestionnaire de secrets ; ne l’insérez pas dans le code source, les captures d’écran ou les journaux.
3. Ouvrez le [Swagger de production](https://api.docbits.com/docs), sélectionnez **Authorize**, saisissez uniquement la clé API sous `X-API-KEY`, sans préfixe `Bearer`, puis examinez les paramètres et les réponses de chaque opération. Les exemples de l’API DocBits utilisent l’en-tête `X-API-KEY`. Si une opération ou un champ diffère des exemples ci-dessous, le contrat Swagger de la version déployée fait foi.
4. Convenez avec votre interlocuteur DocBits de la destination du webhook et du contrat exact de notification. Avant d’implémenter le récepteur, confirmez le déclenchement au statut finished, l’authentification de la notification entrante, le champ d’ID du document, la réponse attendue et le traitement des échecs.

Les exemples ci-dessous utilisent les variables d’environnement `DOCBITS_API_BASE_URL`, `DOCBITS_API_KEY` et `DOCBITS_ORG_ID`, ainsi que `DOC_ID` pour l’ID reçu dans la notification. Définissez-les avec les valeurs de votre environnement. L’URL de base doit inclure tout préfixe de chemin propre à l’environnement ; n’ajoutez pas de barre oblique finale.

En production, l’URL de base de l’API est `https://api.docbits.com/prod-api` ; le [contrat OpenAPI de production](https://api.docbits.com/prod-api/openapi.json) décrit les opérations disponibles. Pour les autres environnements, utilisez l’URL fournie par votre administrateur. Swagger est interactif : **Try it out** active la modification et **Execute** envoie une véritable requête à l’environnement sélectionné.

Pour confirmer la connectivité et les autorisations avec un appel en lecture seule :

```bash
curl --fail-with-body --get "$DOCBITS_API_BASE_URL/document_type/get_document_types" \
  --data-urlencode "org_id=$DOCBITS_ORG_ID" \
  -H "X-API-KEY: $DOCBITS_API_KEY"
```

Une réponse réussie contient `success: true` et un tableau `data` de types de document ; examinez les types renvoyés et le corps de la réponse. Une connexion réussie ne prouve pas à elle seule l’accès à tous les jeux de données ou documents.

## Trouver l’opération

Les chemins ci-dessous sont relatifs à l’URL de base de l’API. L’accès aux jeux de données et aux documents dépend de votre organisation et de vos autorisations.

| Méthode et chemin | Entrées obligatoires | Utilisation |
| --- | --- | --- |
| `GET /document_type/get_document_types` | Clé authentifiée | [Tester la connexion](#before-you-start) et lister les types. |
| `POST /document/process_documents` | Formulaire : `org_id`, `files` | [Charger](#upload-a-document-and-check-its-status) un ou plusieurs fichiers. |
| `GET /document/status/by-id/{doc_id}` | Chemin `doc_id`, paramètre de requête `org_id` | [Vérifier le statut](#upload-a-document-and-check-its-status). |
| `GET /document/by-id/{doc_id}` | Chemin `doc_id`, paramètre de requête `org_id` | [Récupérer les données extraites](#export-receive-a-notification-and-retrieve-a-document). |
| `GET /master_data_lookup/get_dataset_types` | Clé authentifiée | [Lister les jeux de données](#import-send-supplier-and-purchase-order-data). |
| `GET /master_data_lookup/get_dataset_fields` | Paramètre de requête `dataset_name` | [Examiner les champs](#import-send-supplier-and-purchase-order-data). |
| `POST /master_data_lookup/import_data` | Formulaire `data_type` et CSV dans `file` ou `csv_data` | [Importer les données de référence](#import-send-supplier-and-purchase-order-data). |
| `GET /master_data_lookup/get_data` | Paramètre de requête `data_type` | [Lire une page](#read-back-and-reconcile). |
| `GET /master_data_lookup/download_csv` | Paramètre de requête `data_type`, définir `delimiter` | [Télécharger un CSV](#read-back-and-reconcile). |
| `GET /resource/document/{doc_id}/{filename}` | Chemin `doc_id`, `filename` ; paramètre de requête `token` pour l’authentification | [Récupérer un fichier](#export-receive-a-notification-and-retrieve-a-document). |

## Charger un document et vérifier son statut <a id="upload-a-document-and-check-its-status"></a>

Le chargement est un flux entrant distinct. Envoyez une requête multipart avec un PDF de test approuvé, `invoice.pdf`. Répétez `files` pour les fichiers supplémentaires. `org_id` et `files` sont obligatoires ; l’éventuel `sub_org_id` doit appartenir à l’organisation.

```bash
curl --fail-with-body --request POST \
  "$DOCBITS_API_BASE_URL/document/process_documents" \
  -H "X-API-KEY: $DOCBITS_API_KEY" \
  -F "org_id=$DOCBITS_ORG_ID" \
  -F "files=@invoice.pdf;type=application/pdf"
```

La réponse est une liste de résultats par fichier ; conservez chaque `doc_id` renvoyé et examinez chaque résultat pour détecter les erreurs. Un ID renvoyé identifie le document soumis ; il ne signifie pas que le traitement ou l’export est terminé. Pour les nouvelles tentatives, `X-Idempotency-Key` fournit une protection contre les doublons **dans la mesure du possible**, sans garantir une exécution unique : le contrat OpenAPI décrit une implémentation reposant sur Redis qui continue de traiter les requêtes si cette protection échoue. Suivez les soumissions et examinez les résultats incertains avant de renvoyer les fichiers.

Pour consulter un ID connu sans récupérer toute l’extraction :

```bash
curl --fail-with-body --get \
  "$DOCBITS_API_BASE_URL/document/status/by-id/$DOC_ID" \
  --data-urlencode "org_id=$DOCBITS_ORG_ID" \
  -H "X-API-KEY: $DOCBITS_API_KEY"
```

Une réponse réussie abrégée présente cette structure ; le statut et le nom du fichier réels dépendent du document :

```json
{"success": true, "status": "<status>", "name": "<filename>", "is_locked": false}
```

Un document absent peut renvoyer `{"success": false, "message": "No record found"}`. Examinez le corps de la réponse ainsi que le statut HTTP. Interrogez uniquement à la fréquence convenue et arrêtez ou faites remonter le problème en cas d’erreur ou de dépassement du délai. Ne passez pas le document au statut finished pour accuser réception.

## Export : recevoir une notification et récupérer un document <a id="export-receive-a-notification-and-retrieve-a-document"></a>

![Flux de notification webhook et de récupération du document](../../.gitbook/assets/api-integration-export-fr.png)

**Distinguez les deux flux de webhook.** Un webhook d’export DocBits configuré peut envoyer les données transformées du document au format JSON pendant l’export ; ce n’est pas automatiquement une notification de statut finished contenant uniquement un ID. Il peut s’exécuter avant le statut final finished. Recevez et acquittez rapidement cette requête, mettez le travail en file de façon asynchrone et n’attendez pas finished pendant la requête : l’export peut avoir besoin de votre réponse pour se terminer. Pour une notification de statut finished contenant un ID, convenez avec DocBits du déclencheur et du contenu spécifiques, puis configurez-les. Ne supposez pas que le webhook d’export standard possède ce contrat. L’opération administrative `POST /export-configurations/webhook` relève d’un contrat de configuration distinct ; examinez son schéma et ses autorisations dans Swagger avant de l’utiliser.

La notification indique à votre intégration qu’elle doit récupérer le document. Pour un flux de documents terminés, configurez le webhook convenu et utilisez l’ID du document fourni dans la notification. La structure JSON exacte et le comportement de livraison doivent être confirmés pour votre configuration ; ne supposez pas que la notification contient elle-même les données extraites ou le fichier du document.

1. Recevez et authentifiez la notification conformément au contrat convenu. Extrayez l’ID du document et enregistrez-le avec l’événement pour faciliter le diagnostic.
2. Récupérez le document à l’aide de son ID et de l’ID d’organisation. Encodez les valeurs des paramètres dans l’URL lorsque vous construisez les requêtes par programmation :

   ```bash
   curl --fail-with-body --get \
     "$DOCBITS_API_BASE_URL/document/by-id/$DOC_ID" \
     --data-urlencode "org_id=$DOCBITS_ORG_ID" \
     -H "X-API-KEY: $DOCBITS_API_KEY"
   ```

3. Examinez la réponse dans le Swagger de votre environnement et comparez les champs d’en-tête extraits, les tableaux, le type et le statut du document avec le document dans DocBits. Poursuivez l’export des documents terminés uniquement si le statut renvoyé est le statut finished attendu ; examinez tout statut inattendu. Mappez les champs nécessaires au système destinataire. Recherchez les erreurs dans le corps de la réponse, notamment `success: false` même lorsque le statut HTTP est 200. Une réponse HTTP réussie ne prouve pas à elle seule que le transfert en aval a réussi.
4. Pour obtenir un fichier de document, consultez `GET /resource/document/{doc_id}/{filename}` dans Swagger. Cette opération accepte les paramètres de requête `token`, `org_id` et le paramètre facultatif `download`, puis renvoie un flux de fichier. Cette route valide le jeton de requête à l’aide du même validateur que l’authentification par en-tête de clé API ; l’en-tête `X-API-KEY` seul n’est pas lu par cette route de fichier. Confirmez avec DocBits l’identifiant d’accès accepté et le nom exact du fichier pour votre environnement. Pour tester avec un jeton et un nom de fichier approuvés, définissez `DOCBITS_FILE_TOKEN` et exportez `DOCBITS_FILENAME` comme variable d’environnement, puis encodez le composant de chemin avant de construire l’URL :

   ```bash
   ENCODED_FILENAME=$(python3 -c 'import os, urllib.parse; print(urllib.parse.quote(os.environ["DOCBITS_FILENAME"], safe=""))')
   curl --fail-with-body --get \
     "$DOCBITS_API_BASE_URL/resource/document/$DOC_ID/$ENCODED_FILENAME" \
     --data-urlencode "org_id=$DOCBITS_ORG_ID" \
     --data-urlencode "token=$DOCBITS_FILE_TOKEN" \
     --data-urlencode "download=true" \
     --output downloaded-document
   ```

   Les identifiants d’accès dans les paramètres de requête peuvent apparaître dans les arguments des processus clients, les journaux de proxy, l’historique du navigateur et les outils de surveillance ; limitez leur accès et masquez-les. Confirmez quel fichier correspond au document original ou traité et si des pièces jointes sont nécessaires. L’implémentation peut essayer d’autres chemins de fichier ; vérifiez donc le contenu renvoyé au lieu de déduire sa provenance du nom demandé.
5. Transférez les données et le fichier vers votre destinataire et enregistrez le résultat avec l’ID du document DocBits. Concevez le récepteur et le transfert en aval pour gérer les notifications en double ; vérifiez si le destinataire possède déjà le document avant de répéter le transfert.

Testez de bout en bout un document connu au statut finished. Comparez son ID et ses valeurs extraites dans DocBits, le webhook, la réponse API et le système destinataire. Testez également un document absent ou non autorisé, une défaillance temporaire du destinataire et une notification répétée. Convenez de la manière de repérer et de reprendre les notifications manquées ou en échec ; ne supposez pas une politique particulière de nouvelles tentatives DocBits.

## Import : envoyer les données des fournisseurs et des commandes d’achat <a id="import-send-supplier-and-purchase-order-data"></a>

![Flux d’import et de vérification des données de référence](../../.gitbook/assets/api-integration-import-fr.png)

L’import des données de référence accepte un CSV sous forme de données de formulaire multipart. Le système appelant fournit les données ; dans ce flux, DocBits ne les récupère pas directement dans le système source. L’import utilise l’organisation associée à la clé API authentifiée ; un `sub_org_id` facultatif sélectionne une sous-organisation lorsque les autorisations le permettent. Dans Swagger, recherchez `POST /master_data_lookup/import_data` et vérifiez son schéma et les types pris en charge dans votre environnement.

| Champ du formulaire | Rôle |
| --- | --- |
| `data_type` | Sélectionnez `supplier` ou `purchase_order`. |
| `file` | Fichier CSV à importer. Laissez `csv_data` vide si vous utilisez un fichier : un `csv_data` non vide est prioritaire. |
| `delimiter` | Séparateur CSV : `,` ou `;`. Faites-le correspondre à celui du fichier. |
| `replace_all` | Valeur par défaut : `false`. `true` supprime les données existantes du type sélectionné avant l’import ; pour les fournisseurs et les commandes d’achat, cela peut affecter les enregistrements existants de l’organisation. Ne l’utilisez pas pour un import incrémental. |
| `on_conflict` | Valeur par défaut : `REPLACE` ; `IGNORE` ignore les enregistrements existants lorsque cette option est prise en charge. Cela n’empêche pas leur suppression si `replace_all=true`. Confirmez le comportement de votre version déployée. |
| `sub_org_id` | Périmètre facultatif de sous-organisation. Confirmez le périmètre et les accès prévus avec votre administrateur. |

Commencez par découvrir les jeux de données et les champs disponibles. Par exemple, listez les jeux de données, puis examinez celui des fournisseurs :

```bash
curl --fail-with-body --get "$DOCBITS_API_BASE_URL/master_data_lookup/get_dataset_types" \
  -H "X-API-KEY: $DOCBITS_API_KEY"
curl --fail-with-body --get "$DOCBITS_API_BASE_URL/master_data_lookup/get_dataset_fields" \
  --data-urlencode "dataset_name=supplier" \
  -H "X-API-KEY: $DOCBITS_API_KEY"
```

Si une sous-organisation est concernée, ajoutez `--data-urlencode "sub_org_id=$DOCBITS_SUB_ORG_ID"` aux requêtes GET applicables et incluez `-F "sub_org_id=$DOCBITS_SUB_ORG_ID"` dans l’import. Confirmez les noms des jeux de données, le mapping des champs et les autorisations dans votre environnement.

### Concevoir le flux fournisseurs et commandes <a id="design-the-supplier-and-order-feed"></a>

Commencez par définir des identifiants stables et le mapping de chaque champ source vers DocBits. Importez les fournisseurs avant les commandes et vérifiez que le fournisseur correspondant est présent. Convenez avec votre administrateur DocBits de la manière dont le `supplier_id` de la commande référence le fournisseur dans votre configuration ; ne supposez pas qu’un identifiant de l’ERP source correspond automatiquement. Voici un plan de mapping type :

| Valeur source | CSV fournisseurs | CSV commandes d’achat | Vérification de l’intégration |
| --- | --- | --- | --- |
| Identifiant fournisseur | `supplier_number` | `supplier_id` | Confirmez la relation entre les identifiants dans DocBits avant d’importer les commandes. |
| Nom du fournisseur | `supplier_name` | `supplier_name` | Conservez des noms cohérents avec le fournisseur identifié. |
| Identifiant société/client | `customer_number` | Selon le mapping convenu | Conservez un périmètre cohérent pour l’organisation et la société. |
| Identifiant de commande | — | `purchase_order_number` | Utilisez une valeur stable et répétez-la pour chaque ligne. |
| Identifiant de ligne | — | `line_number` | Utilisez une valeur stable et distincte pour chaque ligne de commande. |
| Article, quantité, unité et prix | — | `item_id`, `quantity`, `unit_of_measure`, `unit_price` | Mappez les unités et les décimales sources, puis vérifiez la correspondance dans DocBits. |

Pour le chargement initial, testez un petit lot, validez les enregistrements et augmentez le volume par lots contrôlés. Pour les mises à jour régulières, envoyez les enregistrements modifiés avec `replace_all=false` et choisissez délibérément le comportement en cas de conflit. `REPLACE` n’est pas un PATCH partiel : l’importateur affecte les valeurs mappées de la ligne fournie ; les champs omis peuvent donc remplacer des valeurs existantes par des valeurs vides. Envoyez un enregistrement complet convenu pour les mises à jour et testez avec votre version déployée. Les lignes de commande existantes omises dans un CSV ultérieur ne sont pas automatiquement supprimées par cet importateur ; convenez d’une stratégie de cycle de vie distincte pour les lignes supprimées ou clôturées, puis testez-la. Évitez `replace_all=true` pour une mise à jour incrémentale : le jeu de données existant sélectionné est supprimé avant le chargement, même avec `IGNORE`.

Commencez par un petit fichier de test approuvé. Par exemple, enregistrez le contenu suivant dans `suppliers.csv`, en remplaçant les valeurs fictives par des données de test adaptées :

```csv
customer_number,supplier_number,supplier_name,country_code
TEST-CUSTOMER,SUP-001,Example Supplier,DE
```

Envoyez-le avec un import incrémental :

```bash
curl --fail-with-body --request POST \
  "$DOCBITS_API_BASE_URL/master_data_lookup/import_data" \
  -H "X-API-KEY: $DOCBITS_API_KEY" \
  -F "data_type=supplier" \
  -F "file=@suppliers.csv;type=text/csv" \
  -F "delimiter=," \
  -F "replace_all=false" \
  -F "on_conflict=REPLACE"
```

Pour une commande d’achat, créez un CSV distinct, par exemple `purchase-orders.csv`. Chaque ligne représente une ligne de commande. La première ligne d’une commande fournit les valeurs de son en-tête ; répétez le même numéro de commande et des valeurs d’en-tête cohérentes pour chaque ligne. Ces champs sont illustratifs et ne constituent pas un mapping de production complet :

```csv
purchase_order_number,supplier_id,supplier_name,line_number,item_id,description,quantity,unit_of_measure,unit_price,currency
PO-001,SUP-001,Example Supplier,10,ITEM-001,Example item,2,EA,12.50,EUR
PO-001,SUP-001,Example Supplier,20,ITEM-002,Second item,1,EA,5.00,EUR
```

Envoyez cette commande d’achat avec :

```bash
curl --fail-with-body --request POST \
  "$DOCBITS_API_BASE_URL/master_data_lookup/import_data" \
  -H "X-API-KEY: $DOCBITS_API_KEY" \
  -F "data_type=purchase_order" \
  -F "file=@purchase-orders.csv;type=text/csv" \
  -F "delimiter=," \
  -F "replace_all=false" \
  -F "on_conflict=REPLACE"
```

Consultez la [référence des champs CSV](../importing-supplier-and-purchase-order-data-into-docbits-from-csv-files.md) et obtenez le mapping complet pour votre organisation, notamment les identifiants fournisseurs, les unités, les statuts et les identifiants de ligne. Vérifiez l’en-tête créé et chaque ligne dans DocBits avant d’automatiser d’autres imports.

Pour une nouvelle commande d’achat à deux lignes, l’implémentation compte l’en-tête et les deux lignes comme trois enregistrements insérés. L’import renvoie un indicateur de succès JSON et un message, par exemple pour un seul nouveau fournisseur : `{"success": true, "message": "Record(s) inserted: 1,  updated: 0 successfully"}` ; les compteurs figurent dans le message. Examinez le corps de la réponse ainsi que le statut HTTP, notamment les indicateurs de succès, les erreurs et les nombres d’enregistrements insérés ou mis à jour. Vérifiez le fournisseur ou la commande d’achat et ses lignes dans DocBits, puis répétez un import contrôlé pour vérifier le comportement choisi en cas de conflit. Conservez les identifiants sources et comparez les compteurs afin de pouvoir examiner les lots incomplets ou en échec. Planifiez les imports suivants dans l’intégration du client uniquement après avoir vérifié le mapping et le comportement des mises à jour.

### Relire et rapprocher les données <a id="read-back-and-reconcile"></a>

Récupérez la première page d’enregistrements fournisseurs ; utilisez `purchase_order` pour consulter les commandes. Augmentez `skip` de la taille de la page jusqu’à avoir vérifié toutes les pages pertinentes. Utilisez la même organisation et, le cas échéant, la même sous-organisation que pour l’import. Comparez les IDs stables et les champs réels, pas uniquement les nombres de lignes. Confirmez les filtres et la structure de réponse dans le Swagger de votre environnement ; les lectures de données de référence peuvent utiliser un cache.

```bash
curl --fail-with-body --get "$DOCBITS_API_BASE_URL/master_data_lookup/get_data" \
  --data-urlencode "data_type=supplier" \
  --data-urlencode "skip=0" \
  --data-urlencode "limit=10" \
  -H "X-API-KEY: $DOCBITS_API_KEY"
```

Pour obtenir un instantané CSV, l’opération suivante écrit la réponse dans un fichier local ; sélectionnez le jeu de données et le séparateur appropriés. L’implémentation vérifiée limite cet export à 100 000 enregistrements. Utilisez `get_data` avec pagination pour les rapprochements plus volumineux. Vérifiez le contenu et le périmètre avant d’utiliser ce fichier comme preuve de rapprochement :

```bash
curl --fail-with-body --get "$DOCBITS_API_BASE_URL/master_data_lookup/download_csv" \
  --data-urlencode "data_type=supplier" \
  --data-urlencode "delimiter=," \
  -H "X-API-KEY: $DOCBITS_API_KEY" \
  --output suppliers-export.csv
```

## Dépannage <a id="troubleshooting"></a>

| Symptôme | Points à vérifier |
| --- | --- |
| Erreur d’authentification ou d’accès | URL de base, environnement, clé, organisation et autorisations ; confirmez l’authentification de l’opération dans Swagger. |
| Document introuvable | ID de la notification, organisation, environnement et accès au document. |
| CSV rejeté ou une seule colonne détectée | Encodage du fichier, noms des en-têtes et séparateur sélectionné. Laissez `csv_data` vide lors de l’envoi d’un fichier. |
| Import accepté, mais données absentes ou inattendues | Corps de la réponse et compteurs, organisation/sous-organisation, mapping des champs et réglage des conflits ; examinez les enregistrements dans DocBits. |
| Notification reçue, mais destination vide | Établissez la correspondance par ID de document ; vérifiez séparément la récupération, le mapping et le transfert au destinataire. |

Pour obtenir de l’aide, fournissez l’environnement, l’opération, l’horodatage, l’identifiant du document ou du lot et une réponse d’erreur expurgée des informations sensibles. Ne partagez pas de clés API ni de données sensibles de documents non masquées. La mise en œuvre de l’intégration et l’assistance relèvent du périmètre de services convenu.

## Périmètre de vérification

Les chemins et paramètres des opérations ont été vérifiés dans le contrat OpenAPI de production publié et dans l’implémentation. Les exemples n’ont pas été exécutés dans une organisation cliente avec de véritables identifiants d’accès ; validez les identifiants, les autorisations, le comportement des webhooks et la sélection des fichiers dans votre environnement de test.
