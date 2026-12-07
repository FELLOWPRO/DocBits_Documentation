# Scripts d'Exemple

Ces exemples montrent des tâches de script typiques pour le traitement des documents. Chacun comporte une courte description, le déclenchement auquel il est destiné, le script complet, une explication et les fonctions utilisées.

{% hint style="warning" %}
**À adapter avant utilisation.** Les exemples sont des points de départ, pas des solutions toutes faites. Les noms de champs (par exemple `supplier_id`, `purchase_order`, `net_amount`), les noms de tableaux et de colonnes, les tables de recherche, les groupes d'utilisateurs, les seuils, les devises et les codes de taxe sont des paramètres fictifs que vous devez faire correspondre à votre propre type de document et à votre organisation. Testez chaque script dans une organisation de test avec des documents représentatifs avant de l'activer pour des documents réels.
{% endhint %}

## Où les scripts sont créés

Les scripts appartiennent à un type de document. Ouvrez **Paramètres → Types de documents** (groupe **Traitement des documents**), sélectionnez **Scénarios** sur le type de document et utilisez **Nouveau**. Le **déclenchement** (**Trigger**) que vous choisissez ici détermine quand le script s'exécute. Voir [Activation et gestion des scripts](../../script-activation-and-management.md) et [Tester les scripts](../../testing-scripts.md).

## Triggers

Les noms de déclenchement ci-dessous sont ceux que propose l'éditeur de scripts, à une exception près : `ON_AUTO_LOOKUP_POPULATION` est lancé par le système lorsqu'une recherche remplit des champs et **ne peut pas être sélectionné** dans l'éditeur. Les exemples utilisent surtout `AFTER_FORMATTING` et `ON_FIELD_CHANGE`.

| Déclenchement | Quand le script s'exécute |
| --- | --- |
| `AFTER_EXTRACTION` | Après l'extraction des valeurs du document. |
| `BEFORE_TRANSFORMATION`, `AFTER_TRANSFORMATION` | Avant ou après l'étape de transformation. |
| `BEFORE_PO_MATCHING` | Avant le rapprochement des commandes. |
| `BEFORE_VALIDATION`, `AFTER_VALIDATION` | Avant ou après l'étape de validation. |
| `BEFORE_FORMATTING`, `AFTER_FORMATTING` | Avant ou après la mise en forme des valeurs (dates, montants). `AFTER_FORMATTING` est le choix habituel pour les contrôles et les calculs sur des documents fraîchement traités ; il s'exécute une fois par traitement. |
| `ON_FIELD_CHANGE` | Chaque fois qu'un utilisateur modifie un champ dans l'écran de validation, de sorte que des règles comme « obligatoire si » restent à jour pendant que les personnes travaillent. |
| `ON_TABLE_CHANGE` | Chaque fois qu'un utilisateur modifie un tableau. |
| `ON_AUTO_LOOKUP_POPULATION` | Lorsqu'une recherche remplit automatiquement des champs. Non sélectionnable dans l'éditeur. |
| `ON_SAVE` | Lorsqu'un utilisateur enregistre le document. |
| `APPROVAL` | À l'étape d'approbation. |
| `ALL` | À la plupart des points de déclenchement, et toujours après les scripts du déclenchement spécifique. À utiliser avec précaution, car le script s'exécute alors très souvent. |

## Exemples par cas d'utilisation

### Validation de données
- [Validation Fournisseur par Lookup](lookup-supplier-validation.md) — Valider le fournisseur par rapport aux données maîtres
- [Validation de Somme de Table](table-sum-validation.md) — Vérifier que les totaux des lignes correspondent au montant net

### Automatisation
- [Correspondance Automatique de BC](auto-po-matching.md) — Lancer le rapprochement automatique des commandes
- [Auto-Export par Conditions](status-auto-export.md) — Sauter la validation pour les factures à faible risque (à utiliser avec précaution)
- [Calcul de Date d'Échéance](due-date-calculation.md) — Calculer les conditions de paiement et sauter les week-ends

### Règles métier
- [Détection de Code Fiscal](tax-code-detection.md) — Déduire un code fiscal du texte du document et des montants
- [Tâche pour Montant Élevé](task-high-amount.md) — Créer une tâche d'approbation pour les factures importantes
- [Champs Obligatoires Dynamiques](dynamic-required-fields.md) — Modifier les champs obligatoires selon la devise

### Recherche plein texte et vectorielle
Ces exemples exigent que la recherche plein texte soit activée pour votre organisation (voir [Fonctions de recherche Fulltext et vectorielle](../fulltext-search-functions.md)).
- [Détection de Factures en Double](duplicate-invoice-detection.md) — Trouver d'éventuelles factures en double
- [Détection de Documents Similaires](similar-document-detection.md) — Afficher une indication pour des documents très similaires
- [Recherche de Texte de Conformité](compliance-text-search.md) — Utiliser les archives pour trouver les fournisseurs qui ont déjà utilisé une formule de conformité
- [Validation Fournisseur ERP](erp-vendor-validation.md) — Valider le fournisseur par rapport aux données maîtres ERP
- [Remplir les Champs depuis l'Historique](fill-missing-fields-from-history.md) — Proposer un nom de fournisseur à partir de documents antérieurs

### Autres exemples
- [Calcul des Frais Totaux](calculating-total-charges-script-for-docbits-1.md) — Additionner les montants de fret et d'emballage
- [Supprimer les Lignes Vides](delete-lines-with-empty-quantity-and-amount.md) — Supprimer les lignes vides et contrôler le montant net
- [Mettre en forme et combiner des champs](more-examples.md) — Compléter les numéros de référence, construire des numéros de facture étendus
- [USD comme Devise par Défaut](usd-as-default-currency.md) — Définir et contrôler une devise par défaut
