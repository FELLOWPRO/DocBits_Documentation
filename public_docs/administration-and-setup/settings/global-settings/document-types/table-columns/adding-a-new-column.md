# Ajouter une nouvelle colonne

Ajoutez une colonne lorsqu'une valeur doit être saisie pour chaque ligne et que les colonnes par défaut ne la couvrent pas : comme un centre de coûts, un numéro de projet ou un numéro d'article interne.

## Avant de commencer

* Décidez à quelle **table** appartient la colonne. La plupart des types de document ont une seule table (par exemple `INVOICE_TABLE`). Si la liste est vide, cliquez d'abord sur **Créer une nouvelle table** ; la boîte de dialogue demande uniquement un nom de table.
* Décidez du **type** : **Amount** pour les montants, **Number** pour les quantités, **Date**, **BOOLEAN** pour oui/non, **STRING** pour tout le reste. La liste déroulante affiche exactement ces libellés. Le type ne peut plus être modifié après l'enregistrement.
* Vérifiez si une **colonne par défaut** de même signification existe déjà mais est masquée. Les colonnes masquées apparaissent dans la liste avec l'indicateur *Hidden* activé ; réaffichez-les au lieu de créer un doublon.

## Étapes

1. Ouvrez **Settings → Document Processing → Document Types**, puis cliquez sur le lien **Tables** dans le pied de la carte du type de document. La page s'intitule *Table columns* et n'est accessible qu'aux administrateurs.
2. Cliquez sur **Ajouter une nouvelle colonne de tableau**.

<figure><img src="../../../../../.gitbook/assets/table-columns-add-dialog-20261207-fr.png" alt="Boîte de dialogue Ajouter une nouvelle colonne de tableau avec Titre, Est-ce obligatoire ?, Sélectionner le type de colonne et Sélectionner la table, et les boutons Annuler et Continuer"><figcaption><p>Ajouter une nouvelle colonne de tableau</p></figcaption></figure>

3. Remplissez la boîte de dialogue :

| Champ | Ce qu'il faut saisir |
|---|---|
| **Titre** | Libellé que l'utilisateur voit sur l'écran de validation, par exemple `Cost Centre`. Utilisez uniquement des lettres et des chiffres (l'indication de la boîte de dialogue dit *Utiliser uniquement des lettres et des chiffres*). Les espaces deviennent des tirets bas ; les trémas et les tirets sont refusés. DocBits en déduit le *Column name* technique en majuscules (`COST_CENTRE`). |
| **Est-ce obligatoire ?** | Cochez si le document ne doit pas être approuvé tant que la colonne est vide dans une ligne quelconque. |
| **Sélectionner le type de colonne** | Voir la liste des types ci-dessus. |
| **Sélectionner la table** | La table qui reçoit la colonne. Présélectionnée lorsque le type de document a une ou deux tables. |

4. Cliquez sur **Continuer**. Une boîte de confirmation rappelle que la nouvelle colonne s'applique à **toutes les futures factures de chaque fournisseur**, et pas seulement au document ouvert.

<figure><img src="../../../../../.gitbook/assets/mef178-column-create-confirm-fr.png" alt="Boîte de confirmation « Créer une nouvelle colonne de tableau ? » avec les boutons Annuler et Créer une colonne"><figcaption><p>Confirmez avant que la colonne ne soit créée pour tous les fournisseurs.</p></figcaption></figure>

5. Après la création, vérifiez les paramètres dans la liste. Read Only et Hidden sont initialement désactivés. Use AI commence à Par défaut ; une colonne personnalisée n'est normalement pas demandée ainsi. Choisissez Oui pour la demander à l'extraction structurée.

## Après l'ajout

* La colonne est **vide sur les documents existants**. Elle est remplie sur les documents téléversés ou redémarrés après la modification.
* Pour les fournisseurs avec des **règles entraînées**, ouvrez l'un de leurs documents dans l'entraînement de tableau et associez la nouvelle colonne, sinon la colonne reste vide pour ce fournisseur. Voir [Defining tables and columns](../../../../setup/document-training/training-line-fields-table-training/defining-tables-and-columns.md).
* Pour l'extraction structurée par IA, réglez Use AI sur Oui pour la colonne personnalisée et vérifiez l'aperçu. Sa création seule ne la demande pas. Vérifiez les mappages et instructions du fournisseur, retraitez un document de test et contrôlez le résultat.
* Ajoutez la colonne au **mapping d'export** si l'ERP doit la recevoir, voir [Export](../../../document-processing/export/README.md).

## Messages

| Message | Signification |
|---|---|
| *Column name already exists* | Une colonne portant ce nom technique existe déjà dans la table, éventuellement une colonne par défaut masquée. Choisissez un autre titre, ou désactivez *Hidden* sur la colonne existante. |
| *Another column with this name already exists.* | Le serveur a trouvé une colonne portant ce nom lors de l'enregistrement. Choisissez un autre titre. |
| *Column name already exists – Please activate it in Table Column settings* | Message général affiché lorsque la création de la colonne échoue. Si le nom n'est pas pris, vérifiez le titre et le type et réessayez ; si l'échec persiste, contactez le support. |
| *No table exists. Please create table before creating columns.* | Le type de document n'a pas encore de table : cliquez d'abord sur **Create new table**. |

Pour savoir comment l'IA utilise les colonnes, voir [Structured Output pour les tableaux](../../../../../end-user-and-partner-section/end-user-section/ai-table/structured-output.md).
