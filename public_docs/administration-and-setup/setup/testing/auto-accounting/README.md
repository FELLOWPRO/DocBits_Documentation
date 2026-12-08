# Tester la comptabilité automatique

Auto Accounting nécessite un module activé, des données comptables maîtresses et une facture avec des montants ou des lignes utilisables. Ce guide sépare les paramètres que vous pouvez vérifier avant d'ouvrir une facture des contrôles qui nécessitent une connexion LN ou M3 configurée.

## Vérifier les paramètres du module

1. Ouvrez **Paramètres → Module → Commande et financement** (*Order & Finance*) (groupe **Traitement des documents** de la barre latérale) et développez la carte **Comptabilité automatique**. Chaque modification de cette page est enregistrée immédiatement.
2. Choisissez le **Type** correspondant à votre système connecté (**LN** ou **M3**). Activez **Comptabilité automatique** uniquement lorsque les données maîtresses requises et la connexion sont prêtes.
3. Une fois activé, sélectionnez la liste **Comptes** et les listes de dimensions appropriées à votre système. Pour LN, les champs visibles sont **Dimension Range Dropdown** et **Dimension List Name**. Pour M3, ce sont **Dimension Range Dropdown**, **Dimension General Dropdown** et **Nom de la liste de comptes**. N'utilisez **Éliminer les lignes comptables lors de la modification des données fiscales** que si les utilisateurs doivent être invités à supprimer les lignes comptables existantes chaque fois que le montant net, le code de taxe ou le pays de taxe d'une ligne de taxe change.

<figure><img src="../../../../.gitbook/assets/dbdc-620-auto-accounting-off-fr.png" alt="Paramètres du module Commande et financement en français avec la comptabilité automatique désactivée et le Type réglé sur LN"><figcaption><p>La comptabilité automatique est désactivée dans l'organisation de test Sandbox.</p></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/modules-auto-accounting-m3-20261207-fr.png" alt="La carte Comptabilité automatique avec l'interrupteur activé et le type M3, qui affiche les listes Comptes, Dimension Range Dropdown, Dimension General Dropdown et Nom de la liste de comptes et l'interrupteur Éliminer les lignes comptables lors de la modification des données fiscales."><figcaption><p>Les champs affichés lorsque Comptabilité automatique est activée et que le type est M3.</p></figcaption></figure>

## Tester avec une facture configurée

Utilisez une facture dont les lignes et les données comptables maîtresses sont disponibles. Ouvrez-la dans l'[Écran de validation](../../../../end-user-and-partner-section/end-user-section/validation-screen/README.md) et sélectionnez **Auto Accounting**. Si l'action est absente, vérifiez le paramètre du module et si cette facture est éligible. Validez la facture avant de naviguer ; l'application enregistre et valide lorsque l'action est sélectionnée.

Sur l'écran de comptabilisation, vérifiez les points suivants avec vos propres données LN ou M3 :

1. Exécutez **Validate Setup** lorsque disponible et corrigez toute configuration de compte ou de dimension manquante avant de continuer. Un résultat vert décrit uniquement les contrôles de votre environnement.
2. Vérifiez si la facture doit être attribuée par son **montant total** ou par **chaque ligne individuelle**. Comparez les montants comptabilisés avec la facture d'origine.
3. Si vous répartissez un montant, sélectionnez le compte prévu pour chaque ligne de répartition. Saisissez des montants ou des pourcentages et vérifiez que les valeurs allouées totalisent le montant parent. Ajoutez ou supprimez une ligne uniquement lorsque cela est nécessaire.
4. Vérifiez tout **Unsettled amount** ou avertissement de validation et corrigez-le avant d'enregistrer ou d'exporter. Confirmez le résultat dans le système connecté séparément.

L'organisation de test Sandbox utilisée pour les captures d'écran ci-dessus n'a aucun compte configuré, aucune liste de dimensions ni aucune ligne de facture pour ce flux. L'écran de comptabilisation, la répartition et l'export n'ont donc **pas été testés ni illustrés ici**. N'utilisez pas les captures d'écran des paramètres comme preuve que la comptabilisation ou l'export a réussi.

Pour la configuration propre à chaque système, continuez avec le [guide LN](ln.md) ou le [guide M3](m3.md).
