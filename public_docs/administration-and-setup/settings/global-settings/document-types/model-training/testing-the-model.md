# Tester le modèle

<figure><picture><source srcset="../../../../../.gitbook/assets/intro-process-05-modelltest-fr-dark-20261029.png" media="(prefers-color-scheme: dark)"><img src="../../../../../.gitbook/assets/intro-process-05-modelltest-fr-light-20261029.png" alt="Schéma du test : importer un document de test indépendant et lire le résultat"></picture><figcaption><p>Évaluez avec des documents de test indépendants</p></figcaption></figure>

Le **Test de classification** vérifie quel type de document et quelle origine DocBits attribue à un document. Utilisez-le après chaque entraînement pour voir si le modèle reconnaît correctement vos documents.

Testez avec des documents qui n’ont **pas** servi à l’entraînement ; sinon, le résultat dit peu de chose sur les nouveaux documents.

## Lancer un test

1. Ouvrez **Paramètres → Traitement des documents → Types de documents** et sélectionnez **Model Training** sur la carte du type de document à tester.
2. Cliquez sur **Test de classification**.
3. Faites glisser un PDF dans la boîte de dialogue ou sélectionnez-le avec le champ d’import.
4. Attendez le résultat.

<figure><img src="../../../../../.gitbook/assets/model-training-test-success-20261207-fr.png" alt="Boîte de dialogue Test de classification avec le fichier invoice-demo.pdf et le résultat Status Success, Doc Type INVOICE avec un score de 87 pour cent, Doc Locale de_DE avec un score de 94 pour cent"><figcaption><p>Un test réussi affiche le statut, le type de document et l’origine avec leurs scores.</p></figcaption></figure>

## Lire le résultat

| Résultat | Signification |
| --- | --- |
| **Status** | **Success** si le type de document trouvé est égal au type de document testé, sinon **Failed**. |
| **Doc Type** et **Doc Type Score** | Le type de document trouvé par DocBits et son degré de confiance, en pourcentage. Affichés uniquement pour **Success**. |
| **Doc Locale** et **Doc Locale Score** | L’origine (pays ou langue) trouvée par DocBits et son degré de confiance, en pourcentage. Affichés uniquement pour **Success**. |

Pour **Failed**, DocBits n’affiche que le badge. Il n’indique ni quel type de document a été trouvé ni aucun score. Le test utilise la classification actuelle de votre organisation, y compris ses règles de classification, et pas seulement le modèle entraîné.

<figure><img src="../../../../../.gitbook/assets/model-training-test-failed-20261207-fr.png" alt="Boîte de dialogue Test de classification avec le fichier recipe-demo.pdf et uniquement le badge rouge Failed à côté de Status, sans type de document ni scores"><figcaption><p>Un test échoué n’affiche que le badge <strong>Failed</strong>.</p></figcaption></figure>

Un seul test réussi ne garantit pas le même résultat pour chaque futur document. Testez plusieurs documents, y compris de fournisseurs et de mises en page différents, et notez ceux qui échouent.

## En cas d’échec des tests

Importez davantage d’exemples plus variés du type de document en échec, entraînez de nouveau et répétez le test avec les mêmes documents. Voir [Bonnes pratiques](best-practices.md).
