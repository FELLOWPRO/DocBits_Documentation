# Ajouter et modifier des champs

Ajoutez un champ lorsqu’un type de document a besoin d’une valeur que DocBits n’extrait pas par défaut, par exemple une référence propre au client ou des frais. Un nouveau champ apparaît dans la liste des champs du type de document, où vous définissez ses propriétés. Le champ est créé dès que vous enregistrez la boîte de dialogue.

## Ajouter un champ

1. Ouvrez **Paramètres → Traitement des documents → Types de documents** et sélectionnez **Champs** sur la carte du type de document.
2. Dans le groupe auquel appartient le champ (par exemple *Détails de la facture*), cliquez sur **Créer un champ**. La boîte de dialogue **Détails du champ de document** s’ouvre.
3. Remplissez la boîte de dialogue :

<figure><img src="../../../../../.gitbook/assets/s150-docbits_add_field_with_charges_1-fr.png" alt="Boîte de dialogue de détails du champ avec le nom, le titre et le type de champ" width="375"><figcaption><p>La boîte de dialogue de détails du champ.</p></figcaption></figure>

| Entrée | Signification |
| --- | --- |
| **Nom** | Nom technique du champ. Il doit commencer par une lettre et ne contenir que des lettres, des chiffres et des tirets bas (ni espaces ni autres caractères spéciaux), 64 caractères au maximum, et il doit être unique. **Il ne peut plus être modifié une fois le champ créé.** |
| **Titre** | Le nom que voient les utilisateurs dans l’interface. |
| **Sélectionner le type de champ** | Le type de données, par exemple Montant, String, Date de facture (date), Nombre, Boolean, Devise, Dropdown, LOV, Barcode, Liste déroulante de l’utilisateur ou Liste déroulante des groupes. **Il ne peut plus être modifié une fois le champ créé.** |
| **Sélectionner la liste de valeurs** | Obligatoire pour le type **Dropdown** : la liste qui fournit les choix. |
| **Code-barres** et **Motif du code-barres** | Pour le type **Barcode** : le type de code-barres et le motif à lire. Le motif est obligatoire. |
| **Activer l’élément de frais** | Facultatif. Associe le champ à un élément de coût afin que le montant soit transmis comme frais. Lorsque l’option est cochée, la **sélection de la correspondance des coûts** est obligatoire. Voir [Créer des champs avec des frais supplémentaires](new-fields-with-charges.md). |

<figure><img src="../../../../../.gitbook/assets/field-create-type-list-20261207-fr.png" alt="Boîte de dialogue Détails du champ de documents avec la liste Sélectionner le type de champ ouverte : Montant, String, Date de facture, Nombre, Boolean, Devise, Dropdown, LOV, Barcode, Liste déroulante de l'utilisateur et Liste déroulante des groupes"><figcaption><p>La liste des types de champ.</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/field-create-dropdown-20261207-fr.png" alt="Boîte de dialogue Détails du champ de documents avec le type Dropdown et le champ supplémentaire Select List of Values"><figcaption><p>Le type <strong>Dropdown</strong> ajoute <strong>Select List of Values</strong>.</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/field-create-barcode-20261207-fr.png" alt="Boîte de dialogue Détails du champ de documents avec le type Barcode et les champs supplémentaires Code-barres et Motif du code-barres"><figcaption><p>Le type <strong>Barcode</strong> ajoute <strong>Code-barres</strong> et <strong>Motif du code-barres</strong>.</p></figcaption></figure>

Les types **User dropdown** et **Group dropdown** sont enregistrés comme champs de texte qui proposent à la sélection des utilisateurs ou des groupes d’utilisateurs.

4. Cliquez sur **Enregistrer**. Le champ est créé immédiatement et apparaît dans son groupe ; vous n’avez pas besoin de **Enregistrer les paramètres** pour la création elle-même. **Retour** ferme la boîte de dialogue sans créer le champ. Si le champ ne peut pas être créé, la boîte de dialogue indique que le nom du champ existe déjà ; vérifiez les règles de nommage ci-dessus.

## Définir les propriétés d’un champ

Les propriétés d’un champ, telles que **Obligatoire**, **Lecture seule**, **Masqué**, **Validation forcée**, **Utiliser l’IA** et les seuils **OCR** et **Score de correspondance**, ne font pas partie de la boîte de dialogue. Vous les définissez dans la ligne du champ, dans la liste des champs. Voir [Configuration des propriétés de champ](configuring-field-properties-1.md) et [Validation et Match Score](setting-validation-and-match-score.md).

## Modifier un champ

Il n’existe pas de boîte de dialogue de modification pour un champ existant. Le nom que voient les utilisateurs est un champ de saisie dans la cellule **Champs** de la ligne ; modifiez-le là et cliquez sur **Enregistrer les paramètres**. Le nom technique et le type de données ne peuvent pas être modifiés. Si un champ a un mauvais nom ou un mauvais type, créez un nouveau champ et cessez d’utiliser l’ancien ; les champs que vous avez créés peuvent être supprimés avec l’icône de corbeille de la ligne après confirmation de **Êtes-vous sûr ?** (les champs par défaut sont verrouillés). Vérifiez les mises en page et les règles qui utilisent un champ avant de le supprimer.

## Groupes

**Créer un nouveau groupe** dans l’en-tête de la page demande un **Nom** (sans espaces) et un **Titre** et crée le groupe immédiatement. Un groupe que vous avez créé peut être supprimé avec l’icône de corbeille de son en-tête ; les groupes par défaut ne le peuvent pas. Pour déplacer des champs entre des groupes, cochez-les dans la première colonne et choisissez **Réaffecter le groupe de champ**.

Pour en savoir plus sur la liste des champs et la recherche, voir [Champs](README.md).

**Où ajouter un champ ?** · [Champs et règles](../../../../../practice/50-cases.md#set-3) · [Consultant junior · configurer les avoirs](../../../../../practice/50-cases.md#chat-2)
