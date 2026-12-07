# Objectif et utilisation : entraînement du modèle

L’entraînement du modèle améliore la manière dont DocBits reconnaît vos documents. Vous fournissez des exemples de documents PDF d’un type de document, lancez l’entraînement, et DocBits s’en sert pour décider, pour les nouveaux documents, à quel type de document et à quelle origine ils appartiennent.

## Quand entraîner

* De nouveaux fournisseurs ou de nouvelles mises en page sont classés dans le mauvais type de document.
* Vous avez ajouté un type de document et vous voulez que DocBits le reconnaisse automatiquement.
* De nombreux documents d’un même type de document nécessitent une correction manuelle du type.

L’entraînement n’est pas nécessaire pour chaque modification. Les valeurs de champs manquantes ou erronées se traitent avec les [paramètres de champs](../fields/README.md), les [scripts](../script/README.md) ou la configuration des tableaux et de l’extraction, et non par l’entraînement du modèle.

## Ce que cela modifie et points d’attention

* DocBits se réentraîne aussi automatiquement toutes les heures, notamment à partir de documents exportés et corrigés manuellement. Le clic sur **Train model** ne fait que rendre une modification effective plus tôt.
* L’entraînement modifie le modèle de toute votre organisation, et pas seulement d’un type de document, et ne s’applique qu’aux nouveaux documents. Les documents déjà classés ne sont pas modifiés. Il n’y a ni retour en arrière ni historique des versions du modèle.
* Après l’entraînement, les nouveaux documents sont classés avec le modèle mis à jour. Vérifiez ensuite quelques documents de vos principaux types de documents, car un modèle modifié peut aussi changer la manière dont d’autres documents sont reconnus.
* Dans un environnement client, effectuez et testez les modifications dans une organisation de test avant d’entraîner en production.

Étapes suivantes : [Importer des exemples de documents](import-data-model-training.md), [Gérer les données d’entraînement](manage-training-data.md), [Tester le modèle](testing-the-model.md).
