---
description: >-
  Transférez des types de document, des paramètres de champs et des règles d’une
  organisation de test vers une autre, avec comparaison, simulation et rapport.
---

# Transférer les paramètres vers une autre organisation

Vous avez tout configuré et testé dans une organisation de test. L’Assistant de configuration emporte ces paramètres dans un fichier, les compare avec l’organisation cible et ne transfère que ce que vous sélectionnez.

## Avant de commencer

* Vous êtes administrateur dans les deux organisations.

## Ce qui est transféré

| Transféré | Non transféré |
|---|---|
| Types de document | Identifiants et cibles d’exportation |
| Paramètres des champs et colonnes de tableau existants | Nouveaux champs et nouvelles colonnes de tableau |
| Règles, et leur activation ou désactivation | Utilisateurs, groupes et authentification unique |
| | Documents et modèles de mise en page |
| | Paramètres de recherche (lookup) et paramètres propres à un fournisseur |
| | Suppressions : ce qui manque dans la source reste dans la cible |

## Exemple : de l’organisation de test à l’organisation de production

### 1. Télécharger le fichier

Dans l’organisation de test, ouvrez l’Assistant de configuration, saisissez `/transport` et cliquez sur **Télécharger le fichier**. La première ligne indique où vous êtes.

<figure><img src="../../../.gitbook/assets/flow-transport-source-20261224-fr.png" alt="Transfert dans Muster GmbH Test avec le bouton Télécharger le fichier"><figcaption><p>L’organisation source.</p></figcaption></figure>

### 2. Vérifier la direction

Passez à l’organisation cible, ouvrez la même page et cliquez sur **Choisir le fichier de transport**. L’assistant affiche la source et la cible. Cliquez sur **Oui, comparer** si la direction est correcte.

<figure><img src="../../../.gitbook/assets/flow-transport-direction-20261224-fr.png" alt="Question sur la bonne direction, de Muster GmbH Test vers Muster GmbH Live"><figcaption><p>Rien ne change avant votre confirmation.</p></figcaption></figure>

### 3. Sélectionner les différences

La liste n’affiche que ce qui diffère. **Nouveau** n’existe pas encore dans la cible, **Modifié** a d’autres valeurs et **Plus récent ici** a été modifié dans la cible plus tard que dans la source. **Plus récent ici** n’est pas coché, afin que rien de plus récent ne soit écrasé par erreur. Ouvrez une entrée pour comparer les valeurs.

Cochez ce que vous voulez transférer, jusqu’à 200 entrées à la fois. Si une entrée ne sert qu’aux tests, choisissez **Données de test uniquement** et elle sera ignorée. Une entrée qui ne peut pas être transférée en indique la raison, par exemple qu’un champ n’existe pas dans la cible.

<figure><img src="../../../.gitbook/assets/flow-transport-differences-20261224-fr.png" alt="Différences entre les deux organisations avec l’état de chaque paramètre"><figcaption><p>Les différences entre les deux organisations.</p></figcaption></figure>

### 4. Lancer la simulation

Cliquez sur **Lancer la simulation**. L’assistant énumère ce qui sera créé et modifié. Il vous avertit si quelque chose de plus récent est écrasé, si des règles déjà présentes dans la cible démarrent ou si une règle transférée reste sans effet parce que les règles y sont désactivées.

<figure><img src="../../../.gitbook/assets/flow-transport-dry-run-20261224-fr.png" alt="Résultat de la simulation avec les paramètres qui seront créés et modifiés"><figcaption><p>La simulation ne change rien.</p></figcaption></figure>

### 5. Transférer

Cliquez sur **Transférer maintenant**. En production, vous confirmez d’abord l’organisation cible. L’assistant relit chaque paramètre et indique combien sont corrects.

<figure><img src="../../../.gitbook/assets/flow-transport-result-20261224-fr.png" alt="Transfert terminé avec le nombre de paramètres relus et les boutons Annuler le transfert et Rapport (PDF)"><figcaption><p>Le transfert avec son rapport.</p></figcaption></figure>

**Rapport (PDF)** contient la source, la cible, la date, les décisions et les résultats, par exemple pour votre documentation des modifications.

## Annuler un transfert

Cliquez sur **Annuler le transfert**. Un paramètre que quelqu’un a modifié depuis est conservé, et l’assistant le nomme.

## Pages associées

* [Assistant de configuration : ce que peut faire le chat](settings-assistant-chat.md)
