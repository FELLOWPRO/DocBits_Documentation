# Détection des doublons

## Détectez les doublons et prenez une décision éclairée

<figure><picture><source srcset="../../../../../.gitbook/assets/intro-process-02-dubletten-fr-dark-20261029.png" media="(prefers-color-scheme: dark)"><img src="../../../../../.gitbook/assets/intro-process-02-dubletten-fr-light-20261029.png" alt="Détectez les doublons et prenez une décision éclairée"></picture><figcaption><p>Détectez les doublons et prenez une décision éclairée</p></figcaption></figure>

La détection des doublons vous évite de payer ou de comptabiliser deux fois le même document, par exemple lorsqu'un fournisseur envoie une facture par e-mail puis par courrier. DocBits compare les champs que vous choisissez avec les autres documents du même type de document dans une période donnée et signale les correspondances. Un document signalé n'est ni archivé ni bloqué automatiquement : un utilisateur compare les documents et décide. Le blocage de l'exportation des doublons est un interrupteur distinct.

## Ouvrir les paramètres

1. Ouvrez **Paramètres → Traitement des documents → Types de documents**.
2. Sur la carte du type de document que vous voulez configurer, sélectionnez l'**icône d'engrenage** pour ouvrir **Plus De Paramètres**.
3. Déployez **Détection des doublons**.

<figure><img src="../../../../../.gitbook/assets/dbdc662-duplicate-settings-off-fr-20261011.png" alt="Plus De Paramètres pour Facture avec la section Détection des doublons ouverte et les options de détection désactivées"><figcaption><p>Les paramètres de Facture montrent quatre interrupteurs séparés. Les sélecteurs de champs et d'intervalle apparaissent lorsque la détection est activée.</p></figcaption></figure>

## Choisir ce qui compte comme doublon

1. Activez **Détection des documents en double**. Les sélecteurs **Champs de détection des doublons** et **Intervalle de détection des doublons** apparaissent.
2. Sélectionnez les champs qui doivent correspondre. Pour une facture, vous pouvez choisir par exemple le numéro de la facture et le nom du fournisseur. Choisissez des champs qui identifient le même document dans votre propre processus. Trop peu de champs (par exemple uniquement **ID fournisseur**) signalent à tort de nombreux documents légitimes comme doublons ; trop de champs (par exemple en incluant la date) laissent passer de vrais doublons lorsqu'une valeur est lue différemment.
3. Choisissez un intervalle : **1 mois**, **3 mois (recommandé)**, **6 mois** ou **1 an**. Un intervalle plus long vérifie une plage de dates plus large et peut allonger le temps de chargement.

DocBits enregistre chaque modification immédiatement. Pour les factures, les menus de sélection des champs et de l’intervalle restent visibles tant que la détection des documents en double ou la détection des factures en double est activée. Ils disparaissent lorsque les deux options sont désactivées.

<figure><img src="../../../../../.gitbook/assets/dbdc662-duplicate-settings-on-fr-20261011.png" alt="Détection des documents en double activée, avec les sélecteurs de champs et d'intervalle"><figcaption><p>Activez la détection avant de choisir les champs de comparaison et l'intervalle de temps.</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/duplicate-comparison-fields-0102-fr.png" alt="Liste des champs de comparaison avec le numéro de facture sélectionné et les dates de livraison et de commande proposées" width="350"><figcaption><p>Le numéro de facture est déjà sélectionné. Ajoutez un champ uniquement si sa valeur doit être identique sur les deux documents.</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/dbdc662-duplicate-interval-options-fr-20261011.png" alt="Menu Intervalle de détection des doublons avec un mois, trois mois, six mois et un an"><figcaption><p>Trois mois est marqué comme intervalle recommandé dans le menu.</p></figcaption></figure>

## Interrupteurs supplémentaires pour les factures

Pour **Facture**, la section propose en outre trois interrupteurs distincts, chacun marqué **Recommandé**. Ils ne sont pas affichés pour les autres types de documents. Activez uniquement le comportement dont votre processus de facturation a besoin.

| Interrupteur | Ce qui se passe | Quand l'utiliser |
| --- | --- | --- |
| **Détection des factures en double** | Pour les factures encore en cours de traitement (prêtes pour la validation, en attente d'approbation ou en attente d'exportation), les factures associées du même fournisseur sont recherchées et mises à disposition pour comparaison. | Lorsque les utilisateurs doivent voir les factures précédentes du même fournisseur pendant qu'ils contrôlent une nouvelle facture. |
| **Bloquer l'exportation de documents en double** | Un document marqué comme doublon ne peut pas être exporté. Seul le document le plus récent est bloqué, pas le plus ancien. L'exportation échoue avec le message indiquant que le document est marqué comme doublon et que les paramètres de l'organisation n'autorisent pas l'exportation des doublons. | Lorsqu'une double comptabilisation dans l'ERP serait coûteuse. Les utilisateurs doivent alors résoudre le doublon (par exemple l'archiver) avant l'exportation ; un document signalé à tort est donc retenu jusqu'à ce que quelqu'un décide. |
| **Ignorer la file d'attente hors taxes** (activé par défaut) | Les lignes de facture exonérées de taxes sont ignorées lors de la construction des lignes de taxe pour l'exportation. | Lorsque votre ERP attend des lignes de taxe uniquement pour les montants taxés. Vérifiez une exportation de test, car une ligne de taxe manquante modifie ce qui est comptabilisé. |

## Examiner un document signalé

Quand DocBits trouve une correspondance, la ligne du document sur le **Tableau de bord** affiche une icône de doublon. Sélectionnez l'icône pour comparer les enregistrements correspondants dans le panneau latéral. L'icône n'apparaît que lorsqu'une correspondance existe.

Lorsque vous ouvrez un document signalé, l'avertissement de doublon propose de consulter le doublon, de continuer malgré tout et, si le document n'a pas déjà été archivé, de l'archiver. Examinez les enregistrements correspondants avant de choisir une action. Voir [le guide du Tableau de bord](../../dashboard/README.md) pour la liste des documents.
