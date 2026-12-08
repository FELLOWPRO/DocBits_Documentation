# Entraînement du modèle

La page elle-même s’intitule **Entraîner le modèle**. Seuls les administrateurs peuvent l’ouvrir.

<figure><img src="../../../../../.gitbook/assets/dbdc-235-model-training-fr-20261031.png" alt="Page Train Model du type de document Facture avec les indicateurs d’échantillons, Import, Train model, Test de classification et la liste des documents d’entraînement"><figcaption><p>La page Train Model affiche les indicateurs d’échantillons, les actions Import, Train model et Test de classification, ainsi que la liste des documents d’entraînement.</p></figcaption></figure>

## Vue d’ensemble

L’entraînement du modèle apprend à DocBits à reconnaître vos documents. Les administrateurs importent des exemples de documents PDF, lancent l’entraînement, puis vérifient avec de nouveaux documents si DocBits attribue le bon type de document et la bonne origine. Voir [Objectif et utilisation](purpose-and-use-model-training.md) pour savoir quand un entraînement vaut la peine.

La page est une page unique : elle n’a ni onglets, ni historique d’entraînement, ni panneau d’état.

Ouvrez la page sous **Paramètres → Traitement des documents → Types de documents** et sélectionnez **Model Training** sur la carte du type de document.

## Fonctions et options principales

1. **Aperçu des indicateurs** (au-dessus de la liste) :
   * **Échantillon entraîné** : nombre d’exemples de documents importés dans la liste ci-dessous.
   * **Exporté** : nombre de documents traités par votre organisation que DocBits a collectés automatiquement comme exemples d’entraînement (par exemple des documents exportés ou corrigés manuellement de ce type). Affiché uniquement lorsque la valeur est supérieure à zéro.
   * **Société Σ** : tous les exemples d’entraînement de ce type de document dans votre organisation : les exemples importés plus ceux collectés automatiquement. Affiché uniquement lorsque la valeur est supérieure à zéro.
   * **Global Σ** : le même décompte pour ce type de document dans toutes les organisations de la plateforme. C’est un compteur à l’échelle de la plateforme, et non un décompte de vos propres documents. Affiché uniquement lorsque la valeur est supérieure à zéro.
2. **Options d’entraînement et de test** :
   * **Importer** : ajoute des exemples de documents à la liste d’entraînement. Seuls les fichiers PDF sont acceptés. Voir [Importer des exemples de documents pour l’entraînement du modèle](import-data-model-training.md).
   * **Entraîner le modèle** : lance l’entraînement du modèle de classification de toute votre organisation, et pas seulement de ce type de document. Il utilise vos exemples importés et les exemples d’entraînement que DocBits a collectés automatiquement. L’entraînement s’exécute en arrière-plan et peut durer plusieurs minutes. DocBits affiche un message lorsqu’il a démarré et vérifie la progression environ toutes les 10 secondes ; au bout de 30 minutes, la page indique que l’entraînement est toujours en cours, mais il se poursuit sur le serveur. Un message d’erreur apparaît si l’entraînement échoue.
   * **Test de classification** : vérifie quel type de document et quelle origine DocBits attribue à un document PDF que vous importez. Voir [Tester le modèle](testing-the-model.md).
3. **Liste des documents d’entraînement** :
   * **Nom** : nom de fichier de chaque document d’entraînement importé.
   * **Actions** (le menu à trois points de chaque ligne) : **Delete** supprime ce document de la liste immédiatement, sans confirmation, et ne peut pas être annulé. Voir [Gérer les données d’entraînement](manage-training-data.md).

<figure><img src="../../../../../.gitbook/assets/model-training-train-started-20261207-fr.png" alt="Page Entraîner le modèle avec le message d'information L'entraînement du modèle a commencé. Cela peut prendre plusieurs minutes. et le bouton Entraîner le modèle en état de chargement"><figcaption><p>Après un clic sur <strong>Entraîner le modèle</strong>, DocBits affiche un message et le bouton reste occupé pendant l’entraînement.</p></figcaption></figure>

## Exigences et limites

* Seuls les administrateurs peuvent ouvrir la page.
* **Entraîner le modèle** et **Test de classification** sont toujours disponibles ; il n’y a pas de nombre minimal de documents importés. Les résultats ne sont significatifs qu’avec suffisamment d’exemples variés.
* Un document déjà présent dans la liste ne peut pas être importé de nouveau.
* L’entraînement concerne toute l’organisation et ne s’applique qu’aux **nouveaux** documents. Les documents déjà classés ne sont pas reclassés.
* Il n’y a pas de retour en arrière : un nouvel entraînement remplace le modèle précédent, et il n’existe pas de versions de modèle auxquelles revenir. Si les résultats se dégradent, corrigez la liste d’entraînement et entraînez de nouveau.
* DocBits se réentraîne aussi automatiquement toutes les heures, notamment à partir de documents exportés et corrigés manuellement ; le modèle évolue donc même si vous ne cliquez pas sur **Entraîner le modèle**. Le clic sur le bouton ne fait que rendre la modification effective plus tôt.
* L’import et l’entraînement modifient la manière dont DocBits reconnaît les nouveaux documents. Vérifiez l’effet avec **Test de classification** et quelques documents réels après chaque entraînement.

## Problèmes courants

| Problème | Que faire |
| --- | --- |
| L’import est rejeté avec « invalid file type » | Seuls les fichiers PDF peuvent être importés. Convertissez d’abord les autres formats. |
| L’import est rejeté avec « already uploaded » | Le document figure déjà dans la liste d’entraînement. Choisissez d’autres documents. |
| Le message indique que l’entraînement est toujours en cours | L’entraînement se poursuit en arrière-plan. Patientez quelques minutes, puis lancez **Test de classification**. |
| Le test de classification affiche **Failed** | Le type de document trouvé ne correspond pas à ce type de document. Le résultat n’affiche que le badge **Failed**, sans le type trouvé ni les scores. Importez davantage d’exemples plus variés de ce type, entraînez de nouveau et testez à nouveau. Voir [Bonnes pratiques](best-practices.md). |
