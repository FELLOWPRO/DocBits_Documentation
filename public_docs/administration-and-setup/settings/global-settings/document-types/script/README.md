# Script

<figure><img src="../../../../../.gitbook/assets/scripts-list-20261207-fr.png" alt="Liste des scripts d'un type de document avec les cartes de scripts (ordre d'exécution, déclencheur, version, interrupteur Actif/Inactif) ainsi que les commandes de recherche, de filtrage et de tri et le bouton Nouveau"><figcaption><p>La liste des scripts d'un type de document.</p></figcaption></figure>

{% embed url="https://youtu.be/n8NpWWIjmlA" %}
DocBits Explication des scripts de document : automatisez la logique personnalisée dans votre flux de travail de documents
{% endembed %}

## À quoi servent les scripts

Les scripts automatisent des règles propres à votre organisation, afin que personne n'ait à les appliquer à la main dans l'écran de validation. Usages typiques dans DocBits :

* **Nettoyer et normaliser des valeurs**, par exemple convertir des symboles monétaires en codes ISO ou compléter des numéros de référence (voir [Mettre en forme et combiner des champs](scripting-in-docbits/sample-scripts/more-examples.md)).
* **Appliquer des règles métier**, par exemple exiger un numéro de commande uniquement pour les factures d'achat ou créer une tâche d'approbation pour les montants élevés (voir [Tâche pour montant élevé](scripting-in-docbits/sample-scripts/task-high-amount.md) et [Champs obligatoires dynamiques](scripting-in-docbits/sample-scripts/dynamic-required-fields.md)).
* **Contrôler des données par rapport à d'autres données**, par exemple un fournisseur par rapport aux données de base ou les totaux de lignes par rapport au montant net (voir [Validation du fournisseur par recherche](scripting-in-docbits/sample-scripts/lookup-supplier-validation.md) et [Validation de la somme du tableau](scripting-in-docbits/sample-scripts/table-sum-validation.md)).
* **Automatiser des étapes répétitives**, par exemple lancer le rapprochement des commandes ou calculer une date d'échéance (voir [Rapprochement automatique des commandes](scripting-in-docbits/sample-scripts/auto-po-matching.md) et [Calcul de la date d'échéance](scripting-in-docbits/sample-scripts/due-date-calculation.md)).

Les scripts se gèrent sous **Paramètres → Types de documents** (groupe **Traitement des documents**) : sélectionnez **Scénarios** sur un type de document. Commencez par [Activation et gestion des scripts](script-activation-and-management.md).

## Aperçu

Les scripts ajoutent votre propre logique métier au traitement des documents : remplir ou corriger des champs, calculer des dates et des totaux, rendre des champs obligatoires ou masqués, marquer des valeurs comme invalides ou créer des tâches. Les scripts sont écrits en Python et s'exécutent automatiquement à l'étape de traitement que vous choisissez, pour chaque document du type de document sélectionné.

Utilisez un script lorsqu'une règle ne peut pas s'exprimer avec les paramètres de champ standard ou les règles de validation, par exemple « convertir le symbole monétaire en code ISO » ou « fixer l'échéance à 30 jours après la date de facture ».

Ouvrez les scripts sous **Paramètres → Traitement des documents → Types de documents** et sélectionnez **Scénarios** sur la carte du type de document.

## Prérequis

* Le module **Document Script** doit être activé pour votre organisation. Sans lui, le lien **Scénarios** n'apparaît pas sur la carte du type de document.
* L'ouverture de l'éditeur exige un administrateur. Sans accès, l'éditeur affiche une carte **No access** à la place du script.
* L'éditeur n'accepte que **Python** ; il n'y a pas de choix de langage.

## Fonctionnalités clés et options

1. **Gestion des scripts** :
   * **Nom** : nom unique du script.
   * **Type de document** et **Sous-type de document** : les documents auxquels le script s'applique.
   * **Déclenchement sur** (**Trigger On**) : quand le script s'exécute. Options disponibles : **After Extraction**, **Before Transformation**, **After Transformation**, **Before Validation**, **After Validation**, **Before Formatting**, **After Formatting**, **On Field Change**, **On Table Change**, **Before PO Matching**, **On Save**, **Approval** et **All**.
   * **Ordre d'exécution** (**Execution order**) : détermine l'ordre des scripts qui s'exécutent au **même déclenchement** (les numéros les plus bas d'abord). Les scripts à déclenchements différents s'exécutent dans l'ordre des étapes de traitement (par exemple **After Extraction** avant **Before Validation**), quel que soit leur numéro ; les scripts avec le déclenchement **All** s'exécutent en dernier.
   * **Actif/Inactif** : activez ou désactivez un script sans le supprimer. Un script inactif ne s'exécute pas.
2. **Éditeur de script** : écrivez et modifiez le code Python, avec un assistant IA et un historique des versions. Voir [Créer et modifier des scripts](creating-and-editing-scripts.md) et [Assistant IA dans l'éditeur de scripts](script-ai-assistant.md).
3. **Fonctions et exemples** : [Scripts dans DocBits](scripting-in-docbits/README.md) liste les fonctions, les [variables de contexte](scripting-in-docbits/context-variables.md) et des [exemples de scripts](scripting-in-docbits/sample-scripts/README.md) prêts à l'emploi.

## Comment les scripts s'exécutent

* Les scripts s'exécutent dans un environnement Python restreint. Vous pouvez utiliser les fonctions DocBits et les opérations Python standard, mais pas `import`, `open`, `eval` ou des fonctions similaires ; le script est contrôlé à l'enregistrement et de nouveau à l'exécution.
* Si un script échoue, le document n'est **pas** arrêté : DocBits enregistre l'échec pour ce script (succès ou échec, durée d'exécution et message d'erreur) et poursuit le traitement avec le script suivant. Le journal des scripts sur l'écran de validation du document l'affiche.
* Seuls les scripts **actifs** s'exécutent. L'ordre d'exécution ne trie que les scripts qui partagent un déclenchement (voir ci-dessus).

## Avant d'utiliser des scripts

Un script qui s'exécute automatiquement peut modifier des valeurs sur chaque document. L'éditeur n'a pas de bouton **Test**. Testez-le d'abord en traitant des documents représentatifs, de préférence dans une organisation de test, et n'activez-le que lorsque le résultat est correct. Voir [Tester des scripts](testing-scripts.md) et [Activation et gestion des scripts](script-activation-and-management.md).
