# Champs

La page **Configuration de champ** d’un type de document liste chaque champ que DocBits extrait ou enregistre pour ce type. Vous y décidez quels champs la validation exige et quel niveau de confiance de reconnaissance chacun requiert. Ouvrez la page depuis la carte du type de document : **Paramètres → Traitement des documents → Types de documents**, puis **Champs** sur la carte.

<figure><img src="../../../../../.gitbook/assets/fields-page-20261207-fr.png" alt="Page Paramètres des champs du type de document Facture : curseurs OCR et Score du match et bouton Restaurer les valeurs par défaut en haut, puis le groupe Détails de la facture avec une ligne par champ et les colonnes Requis, Lecture seule, Masqué, Validation forcée, Compte comme correction, Utiliser l'IA, OCR, Score du match et Formule"><figcaption><p>La page <strong>Paramètres des champs</strong> du type de document Facture. Les interrupteurs et seuils d’une ligne s’appliquent à ce seul champ.</p></figcaption></figure>

## Vue d’ensemble

Chaque champ peut être ajusté pour optimiser la précision et l’efficacité de la saisie et de la validation des données. Une modification sur cette page s’applique uniquement au type de document ; les autres types de documents conservent leurs propres paramètres de champs. Pour savoir quand et pourquoi modifier les paramètres de champs, voir [Objectif et utilisation](purpose-and-use.md).

## Ce que contrôle la page

* **Paramètres de reconnaissance** : les curseurs **OCR** et **Score de correspondance** en haut inscrivent leur valeur dans les cellules **OCR** et **Score de correspondance** de **toutes** les lignes de champs du type de document en une seule fois (les curseurs affichent la valeur la plus élevée trouvée dans les lignes). Vous pouvez ensuite modifier la valeur de chaque champ dans sa propre ligne.
* **Restaurer les valeurs par défaut** (bouton rouge) : réinitialise **tous** les paramètres de champs de ce type de document, et pas seulement les curseurs : Obligatoire, Lecture seule, Masqué, Validation forcée, les seuils, les noms d’affichage modifiés, Utiliser l’IA et Counts as correction. Les champs et groupes que vous avez créés sont conservés. L’action prend effet immédiatement, sans confirmation et sans **Enregistrer les paramètres** ; ne l’utilisez donc que si vous souhaitez abandonner toutes les modifications du type de document.
* **Groupes de champs** : les champs sont regroupés par zone du document, par exemple *Détails de la facture*, *Détails du paiement* et *Commande*. **Créer un champ** dans l’en-tête d’un groupe ajoute un champ à ce groupe. **Créer un nouveau groupe** demande un **Nom** (sans espaces) et un **Titre** et crée le groupe immédiatement. Un groupe que vous avez créé peut être supprimé avec l’icône de corbeille de son en-tête ; les groupes par défaut sont verrouillés.
* **Recherche par nom** : filtre la liste pendant la saisie ; elle porte sur le nom d’affichage, le nom technique et le titre du groupe.
* **Enregistrer les paramètres** : enregistre les modifications faites dans les lignes de champs (interrupteurs, seuils, noms d’affichage). La création d’un champ ou d’un groupe est enregistrée immédiatement et n’en a pas besoin ; **Restaurer les valeurs par défaut** s’applique lui aussi immédiatement.
* **Paramètres des données maîtres** : ouvre les données de référence de recherche du type de document.

## Les colonnes d’une ligne de champ

* **Champs** : un champ de saisie avec le nom que voient les utilisateurs (le nom d’affichage), accompagné du nom technique du champ en petits caractères. Vous pouvez modifier le nom d’affichage directement dans la ligne et l’enregistrer avec **Enregistrer les paramètres**. Le nom technique et le type de données ne peuvent pas être modifiés.
* **Obligatoire** : le document ne peut pas terminer la validation tant que le champ est vide.
* **Lecture seule** : la valeur est affichée mais ne peut pas être modifiée pendant la validation.
* **Masqué** : le champ n’est pas affiché dans l’interface. L’activer désactive aussi **Obligatoire** et **Validation forcée** pour la ligne et verrouille ces deux cases à cocher.
* **Validation forcée** : la valeur doit satisfaire les règles de validation du champ avant que le document puisse être validé.
* **Counts as correction** : lorsqu’il est désactivé, la modification de la valeur de ce champ n’est pas comptée comme correction manuelle dans le taux de traitement sans intervention (touchless). Laissez-le activé pour les champs normaux.
* **Utiliser l’IA** : indique si l’extraction par IA renseigne le champ. **Par défaut** conserve le comportement intégré du champ, **Oui** et **Non** imposent le comportement pour ce champ. La fin de chaque option (**demandé** / **non demandé**) indique ce que l’extraction fait actuellement du champ.
* **OCR** et **Score de correspondance** : seuils pour ce seul champ. Les lignes portent toujours une valeur (50 sauf modification) ; il n’existe pas de comportement « vide signifie utiliser le curseur ».
* Les icônes en fin de ligne : l’icône de corbeille supprime un champ que vous avez créé (les champs par défaut sont verrouillés ; vous confirmez **Êtes-vous sûr ?**), une autre icône ouvre **Clé de mise à jour de la traduction** pour le libellé du champ, et l’icône d’information affiche une infobulle.

La case à cocher de l’en-tête des colonnes **Obligatoire**, **Lecture seule**, **Masqué** et **Validation forcée** active ou désactive cette colonne pour tous les champs du type de document en une seule fois. Si quelques paramètres ne peuvent pas être appliqués, un message vous invite à vérifier les lignes.

## Modifier un champ

Il n’existe pas de boîte de dialogue de modification pour un champ existant. Modifiez le nom d’affichage dans la cellule **Champs** de la ligne, modifiez les interrupteurs et seuils dans la même ligne, puis cliquez sur **Enregistrer les paramètres**. Le nom et le type de données d’un champ existant ne peuvent pas être modifiés ; pour obtenir un autre nom ou un autre type, créez un nouveau champ.

Pour déplacer des champs vers un autre groupe, cochez-les dans la première colonne, choisissez **Réaffecter le groupe de champ** dans le menu de l’en-tête du tableau, puis sélectionnez le groupe cible.

<figure><img src="../../../../../.gitbook/assets/fields-use-ai-dropdown-20261207-fr.png" alt="Paramètres des champs avec la liste déroulante Utiliser l'IA de la ligne Numéro de facture ouverte : Par défaut · demandé, Oui · demandé et Non · non demandé"><figcaption><p>La liste déroulante <strong>Utiliser l’IA</strong> d’une ligne propose <strong>Par défaut</strong>, <strong>Oui</strong> et <strong>Non</strong>.</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/field-translation-key-20261207-fr.png" alt="Boîte de dialogue Clé de mise à jour de la traduction pour le champ invoice_id avec Nom du champ, Titre et Clé de traduction et les boutons Retour et Mettre à jour"><figcaption><p>L’icône de traduction en fin de ligne ouvre <strong>Clé de mise à jour de la traduction</strong>.</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/field-create-group-20261207-fr.png" alt="Boîte de dialogue Détails du type de document pour un nouveau groupe de champs avec Nom, Titre, Annuler et Enregistrer"><figcaption><p><strong>Créer un nouveau groupe</strong> demande un nom sans espaces et un titre.</p></figcaption></figure>

## Types de documents avec sous-types

Ouverte pour un sous-type, la page affiche un second onglet portant le nom du type de document parent et se terminant par **Fields (ReadOnly)**, qui liste à titre de référence les champs hérités du type de document parent ; ils se modifient sur le type de document parent.

{% hint style="info" %}
L’ajout d’un champ, y compris d’un champ qui porte des frais, est décrit pas à pas sur [Créer des champs avec des frais supplémentaires](new-fields-with-charges.md). La boîte de dialogue elle-même est décrite sur [Ajouter et modifier des champs](adding-and-editing-fields.md).
{% endhint %}

## Recommandations

* Ne marquez comme **Obligatoire** que les champs dont vous avez réellement besoin en aval, par exemple pour l’export. Chaque champ obligatoire bloque la validation tant qu’il est vide.
* Utilisez la **Validation forcée** uniquement pour les valeurs critiques, comme les montants. Chaque champ forcé ajoute un contrôle manuel pour chaque document.
* Laissez les valeurs OCR et Score de correspondance à 50 tant que vous ne constatez pas de schéma d’avertissements inutiles ou manqués, puis modifiez les seuils uniquement dans les lignes des champs concernés. Déplacer un curseur écrase la valeur de chaque ligne de champ.
* Testez chaque modification avec quelques documents réels du type de document avant de vous y fier. Dans un environnement client, effectuez d’abord la modification dans une organisation de test.
* Si quelque chose ne se comporte pas comme prévu, voir [Dépannage](troubleshooting-2.md).
