# Planifier votre intégration API DocBits

Ce plan aide un intégrateur système à connecter le système d’un client à DocBits. Il couvre l’entrée des données fournisseurs et des commandes d’achat dans DocBits, ainsi que la sortie des documents traités et de leurs données. Consultez le [guide API pas à pas](import-and-export.md) pour les opérations, les exemples et les précautions.

![Plan d’intégration DocBits, de la préparation à la surveillance](../../.gitbook/assets/api-integration-overview-fr.png)

| Étape | Responsable | Livrable |
| --- | --- | --- |
| 1. Convenir du périmètre | Client, administrateur DocBits et intégrateur | Environnements, organisation, jeux de données, types de document, mapping et responsabilités approuvés. |
| 2. Établir la connexion | Administrateur et intégrateur | Identifiants de test fonctionnels et contrôle de connexion en lecture seule réussi. |
| 3. Charger les fournisseurs | Intégrateur et responsable du système source | Fichier fournisseurs mappé, import réussi et enregistrements fournisseurs vérifiés. |
| 4. Charger les commandes d’achat | Intégrateur et responsable du système source | En-têtes et lignes mappés, fournisseurs associés et enregistrements vérifiés. |
| 5. Charger des documents si nécessaire | Intégrateur | IDs de documents de test et statut de traitement vérifié. |
| 6. Livrer les données et fichiers des documents terminés | Administrateur et intégrateur | Notification, récupération et transfert au destinataire convenus, avec résultats enregistrés. |
| 7. Tester et exploiter | Client et intégrateur | Preuves de test acceptées, calendrier, surveillance et responsabilité de la reprise. |

## 1. Convenir du périmètre et de la transmission

Le client est responsable des systèmes source et destinataire et de leurs mappings. L’intégrateur implémente les requêtes, les transformations, les nouvelles tentatives et la surveillance. Convenez de l’assistance et des responsabilités de DocBits avant la mise en œuvre.

L’administrateur DocBits fournit :

- Les URL de base de l’API et les URL Swagger pour les tests et la production, ainsi que les IDs de l’organisation prévue et de l’éventuelle sous-organisation.
- Une clé API dédiée avec les autorisations nécessaires, transmise par un canal sécurisé approuvé, ainsi que le nom du responsable de sa rotation et de sa révocation.
- Les types de document, les jeux de données fournisseurs et commandes d’achat, les définitions de champs et la relation entre les identifiants fournisseurs dans les deux jeux de données.
- Le déclencheur de notification, le contenu, l’authentification du récepteur et le contrat de réponse convenus ; pour la récupération des fichiers, le jeton accepté et le choix du nom de fichier.
- Le contact d’assistance, les restrictions de l’environnement et le traitement attendu des échecs.

L’intégrateur enregistre le mapping et valide les hypothèses avec des données de test représentatives. Suivez la [liste de préparation](import-and-export.md#admin-and-integrator-checklist).

## 2. Établir la connexion et consulter Swagger

Ouvrez l’URL Swagger de l’environnement sélectionné, autorisez l’accès avec `X-API-KEY` et effectuez une requête en lecture seule pour lister les types de document. Confirmez le périmètre de l’organisation et les autorisations avant toute écriture. Consultez les [exemples de connexion et d’opérations](import-and-export.md#before-you-start).

## 3. Mapper et charger les fournisseurs

Convenez d’identifiants fournisseurs et clients stables, puis mappez les champs sources vers les colonnes CSV DocBits. Importez un petit lot de fournisseurs, examinez la réponse et relisez les enregistrements. Confirmez quelles modifications sources nécessitent une mise à jour et comment traiter les fournisseurs supprimés. Consultez le [mapping et l’import des fournisseurs](import-and-export.md#import-send-supplier-and-purchase-order-data).

## 4. Mapper et charger les commandes d’achat

Après avoir vérifié les fournisseurs, mappez chaque en-tête et ligne de commande, notamment les IDs stables de commande et de ligne, la référence fournisseur, les quantités, les unités et les prix. Répétez les valeurs d’en-tête pour les commandes à plusieurs lignes. Testez une commande à deux lignes et vérifiez les deux lignes ainsi que la relation fournisseur dans DocBits. Convenez du chargement initial, des mises à jour incrémentales et du traitement des lignes supprimées ou clôturées. Consultez [l’exemple détaillé et le rapprochement](import-and-export.md#design-the-supplier-and-order-feed).

## 5. Charger des documents si nécessaire

Si l’intégration du client fournit des documents à DocBits, soumettez un fichier de test et conservez l’ID de document renvoyé. Vérifiez séparément le statut du traitement et les erreurs. Consultez le [chargement et le statut](import-and-export.md#upload-a-document-and-check-its-status).

## 6. Récupérer et livrer les données et fichiers des documents

Convenez si l’intégration reçoit un webhook d’export configuré contenant les données du document ou une notification de statut finished configurée séparément avec un ID. Les contrats et les moments d’exécution diffèrent. Construisez un récepteur, récupérez les données et fichiers nécessaires le cas échéant, mappez-les vers le destinataire et enregistrez chaque résultat par ID de document. Consultez le [webhook et la récupération](import-and-export.md#export-receive-a-notification-and-retrieve-a-document).

## 7. Tester, planifier et surveiller

Testez les notifications normales et répétées, l’absence d’accès, un CSV invalide, les mises à jour et les défaillances en aval. Comparez les enregistrements sources, les résultats DocBits et les enregistrements destinataires ; consignez les IDs, les erreurs et les actions de reprise sans journaliser de secrets. Avant la production, convenez du calendrier des imports, des responsables des alertes, du rapprochement, des nouvelles tentatives sûres et de la reprise du travail manqué. Consultez la [relecture](import-and-export.md#read-back-and-reconcile) et le [dépannage](import-and-export.md#troubleshooting).
