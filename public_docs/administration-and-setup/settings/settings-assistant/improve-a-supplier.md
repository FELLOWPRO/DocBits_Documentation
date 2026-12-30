---
description: >-
  Trouvez le fournisseur dont les documents sont le plus souvent corrigés et
  transformez une correction répétée en règle testée.
---

# Améliorer un fournisseur

Si le même champ est sans cesse corrigé pour le même fournisseur, une règle peut s’en charger. L’Assistant de configuration trouve ces corrections, propose une règle et la teste sur des documents antérieurs avant que vous ne l’activiez.

## Avant de commencer

* Vous êtes administrateur de votre organisation.
* Il existe au moins 10 documents terminés du fournisseur au cours des 60 derniers jours, dont au moins 5 ont été corrigés.

## Ouvrir l’optimisation des fournisseurs

Ouvrez l’Assistant de configuration et saisissez `/suppliers`, ou demandez par exemple « Quel fournisseur cause le plus de corrections ? » et cliquez sur **Trouver le fournisseur avec le plus de corrections**.

## Exemple : la condition de paiement manque toujours

### 1. Choisir le fournisseur

La liste affiche les fournisseurs avec le plus de corrections des 60 derniers jours. Dans l’exemple, les 12 corrections concernent _Musterlieferant GmbH_. Cliquez sur **Afficher les causes**.

<figure><img src="../../../.gitbook/assets/flow-supplier-list-20261224-fr.png" alt="Corrections par fournisseur avec Musterlieferant GmbH, 12 corrections dans 12 documents"><figcaption><p>Le fournisseur avec le plus de corrections figure en haut.</p></figcaption></figure>

### 2. Lire la règle proposée

L’assistant affiche les champs corrigés le plus souvent. Ici, quelqu’un a saisi _30 days net_ comme **Payment Terms** dans chaque facture. Les corrections suivent un schéma fixe, l’assistant propose donc une règle. Elle ne s’applique qu’à ce fournisseur.

<figure><img src="../../../.gitbook/assets/flow-supplier-rule-20261224-fr.png" alt="Règle proposée : définir Payment Terms sur 30 days net, uniquement pour ce fournisseur, avec le test sur des documents antérieurs"><figcaption><p>La règle proposée et son test.</p></figcaption></figure>

S’il n’y a pas de schéma fixe, l’assistant le dit et ne propose rien.

### 3. Vérifier le test

L’assistant applique la règle à des documents antérieurs sans les modifier et compte combien seraient mieux, inchangés ou moins bien.

**Moins bien** signifie que la règle remplacerait une valeur correcte. Consultez chacun de ces documents et cochez **J’ai consulté ce document**. Ce n’est qu’ensuite que vous pouvez activer la règle.

### 4. Activer la règle

Cliquez sur **Créer la règle et l’activer**. Si les règles étaient désactivées pour ce type de document, elles sont activées en même temps. L’assistant vous indique quelles autres règles démarrent de ce fait.

<figure><img src="../../../.gitbook/assets/flow-supplier-active-20261224-fr.png" alt="Règles créées ici, avec la nouvelle règle et le bouton Annuler"><figcaption><p>La règle est active.</p></figcaption></figure>

Sous **Règles créées ici**, vous voyez plus tard combien de fois le champ a été corrigé avant et depuis. Il faut pour cela au moins 10 documents terminés après l’activation.

## Retirer la règle

Cliquez sur **Annuler** à côté de la règle. La règle est désactivée. Les documents déjà traités restent tels quels.

## S’il n’y a pas de proposition

| Message | Ce que cela signifie |
|---|---|
| Documents terminés : … | Une règle nécessite au moins 10 documents terminés du fournisseur. Les documents terminés récemment sont comptés un peu plus tard. |
| DocBits ne lit pas ce fournisseur de façon fiable | Une règle ne pourrait pas être limitée à ce fournisseur. Vérifiez d’abord le numéro et le nom du fournisseur. |
| Les corrections ne suivent aucun schéma fixe | Vous pouvez tout de même créer une règle vous-même avec **Ouvrir les règles**. |

## Pages associées

* [Assistant de configuration : ce que peut faire le chat](settings-assistant-chat.md)
