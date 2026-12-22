# Traitement des documents

Les paramètres de **Traitement des documents** déterminent comment DocBits lit, classe, enrichit, valide et exporte les documents, et combien de temps il les conserve. Vous les trouvez dans les **Paramètres**, sous le groupe **Traitement des documents**.

La plupart des domaines modifient le comportement pour **chaque nouveau document** de l'organisation. Vérifiez d'abord une modification avec un document de test et ne modifiez qu'un domaine à la fois afin de savoir quelle modification a eu quel effet.

| Domaine | À quoi il sert | Quand le modifier |
| --- | --- | --- |
| [Types de documents](../global-settings/document-types/README.md) | Champs, tableaux et options par type de document. | Lorsqu'un type de document nécessite d'autres champs ou un autre comportement. |
| [Importation](import/README.md) | Importation automatique par FTP/SFTP et e-mail. | Lorsque les documents doivent arriver automatiquement. |
| [Paramètres OCR](ocr-settings.md) | Comment le texte des documents est lu. | Lorsque du texte est manquant ou mal lu. |
| [Classification et extraction](classification-and-extraction/README.md) | Comment le type de document est reconnu et les valeurs extraites. | Lorsque des documents sont attribués au mauvais type ou que des valeurs manquent. |
| [Recherche de données de référence](master-data-lookup.md) | Compare les valeurs extraites avec vos données de référence. | Lorsque des valeurs doivent être complétées ou contrôlées par rapport à des données de référence. |
| [Listes de valeurs](list-of-values.md) | Listes de valeurs autorisées pour les champs. | Lorsqu'un champ ne doit accepter que des valeurs définies. |
| [Gestion des règles](rule-manager/README.md) | Règles de résolution des écarts entre les données de la facture et celles de la commande. | Lorsque le rapprochement de commandes ou l'exportation nécessite vos propres règles de résolution. |
| [Arbres de décision](decision-trees/README.md) | Routage et décisions basés sur des règles. | Lorsque des documents doivent être routés ou valorisés selon des conditions. |
| [Documents électroniques](e-documents/README.md) | Validation des factures électroniques (par exemple XRechnung, ZUGFeRD). | Lorsque les factures électroniques entrantes doivent être contrôlées par rapport aux normes. |
| [Calcul de la date d'échéance](due-date-calculation.md) | Comment les dates d'échéance et d'escompte sont déduites des conditions de paiement. | Lorsque les dates d'échéance diffèrent de vos conditions de paiement. |
| [Exportation](export/README.md) | Où et comment les documents traités sont exportés. | Lorsque les documents doivent quitter DocBits d'une autre manière. |
| [Module](module/README.md) | Commutateurs des modules optionnels, par exemple commandes et finances. | Lorsqu'un module doit être activé ou désactivé. |
| [Expiration des documents](documents-expiry.md) | Durée de conservation des documents avant leur suppression. | Lorsque les règles de conservation changent. |

## Par où commencer lorsque quelque chose ne va pas

| Ce que vous voulez vérifier | Guide |
| --- | --- |
| Du texte est manquant ou mal lu | [Paramètres OCR](ocr-settings.md) |
| Une valeur doit être comparée à des données de référence | [Recherche de données de référence](master-data-lookup.md) ou [Listes de valeurs](list-of-values.md) |
| Une date d'échéance est inattendue | [Calcul de la date d'échéance](due-date-calculation.md) |
| Un document doit quitter DocBits | [Exportation](export/README.md) |
| Une règle doit router ou modifier un document | [Arbres de décision](decision-trees/README.md) |
