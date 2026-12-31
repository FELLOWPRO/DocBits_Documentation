# Configurer une nouvelle version d’un formulaire

Quand un formulaire change d’une année à l’autre, certains champs peuvent apparaître ou changer de place. Pour traiter les deux versions dans DocBits, copiez le sous-type existant et configurez la copie comme un nouveau sous-type du même type de document. Conservez le sous-type précédent tant que vous recevez encore d’anciens formulaires. Cette configuration se fait dans chaque organisation, sans écrire de code.

## Marche à suivre

Effectuez les étapes 2 à 9 dans **l’organisation de test**. Attendez la réussite des tests pour modifier **l’organisation de production** à l’étape 10.

1. **Comparez les deux versions.** Vérifiez les champs, leur emplacement et le nombre de pages. Notez chaque différence à prendre en compte dans la configuration. Gardez un exemplaire de chaque version pour les tests de l’étape 9.
2. **Copiez le sous-type précédent.** Dans les sous-types de documents, ouvrez le menu **Actions** du sous-type précédent et choisissez **Copier**. Indiquez l’année de la nouvelle version dans le nom. Vous ne pourrez plus modifier ce nom. Ouvrez ensuite **Modifier** et renseignez le titre. Voir [Utiliser les actions](using-actions.md).
3. **Vérifiez les champs et la mise en page.** La copie reprend les mises en page et les champs des groupes propres au sous-type. Ajoutez de nouveau les champs ajoutés à un groupe du type de document. Certains réglages, comme la liste de valeurs ou le libellé du champ, peuvent aussi manquer. Comparez chaque champ avec celui du sous-type précédent. En plus de consulter les réglages, examinez un document de test traité avec le nouveau sous-type. Ajoutez, supprimez ou déplacez les champs selon la nouvelle version. Pour l’étape 8, notez tous les champs ajoutés, renommés ou supprimés. Voir [Configurer les sous-types](configure-subtypes.md).
4. **Rattachez les scripts.** Les scripts réservés au sous-type précédent ne sont pas copiés. Dans la [section consacrée aux scripts](configure-subtypes.md#scenarios), rattachez ceux dont la nouvelle version a besoin et activez-les.
5. **Définissez l’attribution du nouveau sous-type.** La copie ne change pas les règles existantes. Celles qui désignent le sous-type précédent continuent de l’attribuer, y compris aux nouveaux formulaires.
   * Vérifiez les [règles de classification](../../document-processing/classification-and-extraction/README.md#classification-rules) qui désignent le sous-type précédent. Créez une règle pour le nouveau sous-type avec un motif propre à la nouvelle version, par exemple son code-barres. La boîte de dialogue refuse les motifs déjà employés par une autre règle. Si vous modifiez la règle existante, les anciens formulaires qui remplissent ses conditions recevront eux aussi le nouveau sous-type.
   * Si vous utilisez des [modèles d’IA](../../document-processing/classification-and-extraction/README.md#ai-models), vérifiez le sous-type de document associé aux étiquettes. La fenêtre de modification d’une étiquette ne permet pas de choisir le sous-type. Demandez à votre conseiller DocBits de modifier cette attribution.
6. **Vérifiez les autres références au sous-type précédent.** Ces paramètres ne s’appliquent pas automatiquement à la copie. Ajoutez le nouveau sous-type partout où le traitement doit rester identique. Conservez le précédent tant que vous recevez d’anciens documents.
   * Examinez les [conditions](rule-conditions-applies-when.md) portant sur le sous-type dans les règles de validation, de transformation et de sélection de la mise en page.
   * Revoyez les [règles de sélection de la mise en page](layout-manager/layout-selection-rules.md) qui utilisent une mise en page du sous-type précédent. La copie a ses propres mises en page.
   * Vérifiez les [flux de travail](../../../workflow/README.md) dont une condition porte sur le sous-type.
   * Examinez les scripts communs à tout le type de document qui vérifient le sous-type dans leur code.
7. **Importez des exemples et entraînez le modèle.** [Importez des exemples PDF](model-training/import-data-model-training.md) de la nouvelle version et lancez l’entraînement. Celui-ci concerne toute l’organisation et s’applique uniquement aux nouveaux documents. [Testez la classification](model-training/testing-the-model.md) avant de vous fier au résultat. L’entraînement conserve le type et l’origine de chaque exemple, mais pas le sous-type. L’étape 5 reste donc indispensable.
8. **Mettez à jour l’export.** DocBits choisit la configuration d’export en fonction du type de document. Les deux versions partagent donc la même configuration.
   * Ajoutez au fichier de correspondance ou d’export, par exemple à la sortie XML, les nouveaux champs de l’étape 3 nécessaires au système cible. Vérifiez les entrées des champs renommés ou supprimés et conservez celles dont l’ancienne version a encore besoin. Voir [Export](../../document-processing/export/README.md).
   * Le paramètre d’export des lignes de commande d’achat sans correspondance est enregistré par sous-type et n’est pas copié. La page des paramètres de commande ne permet pas de choisir le sous-type. Si le sous-type précédent a une valeur spécifique, demandez à votre conseiller DocBits de la définir pour le nouveau.
9. **Testez avec des documents réels.** Dans l’organisation de test, traitez plusieurs exemplaires de la nouvelle version et au moins un de l’ancienne. Contrôlez le sous-type, les valeurs des champs, la mise en page, le flux de travail et le résultat de l’export. Si le sous-type est incorrect, revenez à l’étape 5.
10. **Reproduisez la configuration en production.** Répétez les étapes 2 à 8 et vérifiez les premiers documents traités. La clé interne du sous-type inclut l’organisation. Dans les règles, sélectionnez ou saisissez à nouveau le sous-type sans reprendre la valeur de test. Supprimez le sous-type précédent uniquement lorsque vous ne recevez plus d’anciens formulaires et qu’il ne reste aucun document de cette version.

Un déploiement logiciel est nécessaire uniquement si un script, un export ou une intégration nécessite du nouveau code.

## Responsabilités et justificatifs

| Étape | Prérequis | Responsable | Justificatif |
| --- | --- | --- | --- |
| 1. Comparer les formulaires | Nouveau formulaire et sous-type précédent | Conseiller | Notes de comparaison et exemples |
| 2. Copier le sous-type | Étape 1 | Administrateur | Nouveau sous-type dans la liste avec son nom et son titre |
| 3. Vérifier les champs et la mise en page | Étapes 1 et 2 | Administrateur | Comparaison des réglages, aperçu et liste des champs modifiés |
| 4. Rattacher les scripts | Étapes 2 et 3 | Administrateur | Liste des scripts actifs |
| 5. Définir l’attribution | Étape 2 | Administrateur | Règle de classification avec le nouveau sous-type |
| 6. Vérifier les références | Étapes 2 et 3 | Administrateur | Liste des règles et flux vérifiés |
| 7. Importer et entraîner | Étape 1 et exemples | Administrateur | Liste d’entraînement et résultat du test de classification |
| 8. Adapter l’export | Liste des champs de l’étape 3 | Responsable ERP | Fichier de correspondance avec les champs ajoutés |
| 9. Tester les documents | Étapes 3 à 8 | Conseiller | Documents traités des deux versions |
| 10. Configurer en production | Test de l’étape 9 réussi | Administrateur | Sous-type de production et premiers documents traités |

## Pages associées

* [Sous-types de document](document-sub-types.md)
* [Configurer les sous-types](configure-subtypes.md)
* [Utiliser les actions](using-actions.md)
* [Entraînement du modèle](model-training/README.md)
* [Classification et extraction](../../document-processing/classification-and-extraction/README.md)
* [Conditions de règle (S'applique quand)](rule-conditions-applies-when.md)
* [Exportation](../../document-processing/export/README.md)
