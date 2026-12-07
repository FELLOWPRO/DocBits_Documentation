# Créer des champs avec des frais supplémentaires

Certains montants d’un document ne sont pas des lignes ordinaires : transport, supplément carburant, frais annexes. DocBits peut les saisir dans un **champ distinct** et associer ce champ à un **élément de coût**, afin que le montant parvienne à votre ERP comme les frais appropriés et non comme une ligne générique.

Cette page montre comment ajouter un tel champ à un type de document. Les champs en général sont décrits sous [Champs](README.md) et [Ajouter et modifier des champs](adding-and-editing-fields.md).

## Étape 1 : ouvrir les paramètres de champs du type de document

1. Allez dans **Paramètres → Traitement des documents → Types de documents**.
2. Sur la carte du type de document, cliquez sur **Champs**.

La page de **configuration de champ** de ce type de document s’ouvre. En haut se trouvent les curseurs **OCR** et **Score de correspondance** et **Restaurer les valeurs par défaut**, puis en dessous les champs, regroupés par zone du document : *Détails de la facture*, *Détails du paiement*, *Commande*, etc. Chaque groupe possède son propre bouton **Créer un champ**.

Chaque ligne correspond à un champ. À côté du nom du champ figurent les interrupteurs **Obligatoire**, **Lecture seule**, **Masqué** et **Validation forcée**, le choix **Utiliser l’IA** ainsi que les seuils **OCR** et **Score de correspondance**.

## Étape 2 : créer le champ et activer les frais

1. Cliquez sur **Créer un champ** dans le groupe auquel appartient le nouveau champ, par exemple *Détails de la facture*.
2. Dans la boîte de dialogue de détails du champ, saisissez le **Nom**, c’est-à-dire le nom technique du champ. Il doit commencer par une lettre, ne contenir que des lettres, des chiffres et des tirets bas (64 caractères au maximum), être unique et ne peut plus être modifié ensuite.
3. Saisissez le **Titre**, c’est-à-dire le nom que voient les utilisateurs dans l’interface.
4. Choisissez le type de données sous **Sélectionner le type de champ**. Il ne peut pas non plus être modifié une fois le champ créé.
5. Cochez **Activer l’élément de frais**. La liste déroulante de **sélection de la correspondance des coûts** apparaît.
6. Choisissez le type de frais auquel appartient le montant. La correspondance des coûts est obligatoire lorsque l’élément de frais est coché.

<figure><img src="../../../../../.gitbook/assets/s150-docbits_add_field_with_charges_2-fr.png" alt="Boîte de dialogue de détails du champ avec l’option de frais supplémentaires cochée"><figcaption><p>Cocher l’option de frais supplémentaires ouvre la liste déroulante de correspondance des coûts</p></figcaption></figure>

{% hint style="info" %}
La liste des éléments de coût ne fait pas partie des paramètres de champs : elle provient de vos données de référence et n’est renseignée que si l’extraction de tableaux pour les éléments de coût est activée pour votre organisation. Les frais que vous souhaitez associer doivent être configurés avant de créer le champ : voir [Extraction de tableaux pour l’élément de coût](../../../../../infor-integration-and-configuration/importing-customer-master-data/m3/table-extraction-for-costing-element.md).
{% endhint %}

## Étape 3 : enregistrer

1. Cliquez sur **Enregistrer** dans la boîte de dialogue. Le champ est créé immédiatement et apparaît dans son groupe ; **Retour** ferme la boîte de dialogue sans le créer.
2. **Enregistrer les paramètres** n’est nécessaire que pour les modifications ultérieures dans les lignes de champs.

Désormais, le champ est extrait avec le document et porte son type de frais.

## Effet et limites

* Le montant du champ est transmis avec le type de frais que vous avez sélectionné, et non comme ligne générique. Les éléments de coût proviennent de vos données de référence ; si la liste déroulante est vide, configurez-les d’abord (voir l’indication ci-dessus).
* Le nom et le type de données ne peuvent pas être modifiés par la suite. Choisissez soigneusement la correspondance des coûts lors de la création du champ.

La modification des champs, les groupes, la recherche, **OCR** et **Score de correspondance** par champ ainsi que **Paramètres des données maîtres** sont décrits dans [Champs](README.md) et [Ajouter et modifier des champs](adding-and-editing-fields.md).
