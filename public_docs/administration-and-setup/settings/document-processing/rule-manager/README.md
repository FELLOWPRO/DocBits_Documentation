# Gestion des règles

La gestion des règles (Rule Management) définit ce que fait DocBits lorsqu'une facture ne correspond pas à sa commande d'achat (PO), par exemple lorsque la quantité, le prix unitaire, les frais supplémentaires ou la taxe diffèrent. Un jeu de règles décrit, pour chaque type d'écart, si les valeurs de la facture sont acceptées, si les valeurs de la PO sont utilisées à la place, et comment un écart restant est transmis dans l'export (par exemple comme frais de ligne ou comme note de débit/crédit).

Utilisez-la lorsque vous exportez vers un ERP et que votre processus exige un traitement défini des écarts de PO. Les jeux de règles sont modifiés par les administrateurs, en général avec la personne responsable du mappage d'export vers l'ERP. Un jeu de règles est un fichier TOML : il peut être choisi comme fichier de mappage d'un export M3 (voir [Exportation](../export/README.md), option **Select TOML**) et pilote donc aussi ce qui est envoyé à l'ERP.

## Où la trouver

**Paramètres** → **Traitement des documents** → **Consultation des données de base** → **Gestion des Règles** (à côté de **Liste de valeurs**). Si l'entrée n'est pas visible, un administrateur peut vérifier que le module Gestion des règles est activé sous **Paramètres** → **Module**.

<figure><img src="../../../../.gitbook/assets/s150-rule_management-fr.png" alt="Liste Rule Management avec le bouton Nouveau ; les noms des jeux de règles sont masqués"><figcaption><p>Liste Rule Management. Les noms configurés sont masqués dans cet exemple.</p></figcaption></figure>

## La liste des jeux de règles

| Colonne | Signification |
| --- | --- |
| **Nom** | Nom du jeu de règles. Les entrées avec un badge orange **Par défaut** sont des modèles fournis avec DocBits. |
| **Description** | Bref résumé de ce que traite le jeu de règles. |
| **Dernière Modification Par** | Utilisateur qui a modifié le jeu de règles en dernier. |
| **Dernière Modification En Date Du** | Date de la dernière modification. |
| **Actions** | Le menu de la ligne (trois points) propose **Éditer**, **Duplicata** et **Supprimer**. **Supprimer** n'est pas proposé pour les lignes **Par défaut**. |

**Nom** et **Description** peuvent être triés et filtrés ; la liste affiche 25 lignes par page.

Cliquez sur **Nouveau** pour créer un jeu de règles. Un nouveau jeu de règles part du modèle par défaut lorsqu'il en existe un ; le **Nom** est obligatoire pour pouvoir enregistrer. Cliquez sur une ligne (ou choisissez **Éditer**) pour ouvrir l'éditeur.

<figure><img src="../../../../.gitbook/assets/rule-management-row-menu-20261207-fr.png" alt="La liste Gestion des Règles avec le menu de la ligne ouvert : Éditer, Duplicata et Supprimer"><figcaption><p>Le menu de la ligne d'un jeu de règles : Éditer, Duplicata et Supprimer.</p></figcaption></figure>

{% hint style="info" %}
Les modèles **Par défaut** sont en lecture seule : ils s'ouvrent comme « Voir le modèle », leurs cases de règles et **Enregistrer** sont désactivés, et ils ne peuvent pas être supprimés. Pour en adapter un, dupliquez-le. La copie reçoit le suffixe « (Copy) » et peut être modifiée librement.
{% endhint %}

## L'éditeur

<figure><img src="../../../../.gitbook/assets/rule-editor-default-20261207-fr.png" alt="Éditeur de règles avec les champs Nom et Description, une ligne Ajouter une règle avec une liste Section, le tableau des règles avec les colonnes Actif, Nom, Section et Actions, et le fichier TOML à droite"><figcaption><p>Éditeur de règles (modèle par défaut, en lecture seule) : les règles à gauche, le fichier TOML sous-jacent à droite.</p></figcaption></figure>

* **Nom** et **Description** identifient le jeu de règles dans la liste.
* **Ajouter une règle** : saisissez un nom de règle, choisissez la **Section** concernée (**Lignes de coûts**, **Lignes fiscales**, **Position Lines**, **Frais de ligne** ou **Frais d'en-tête**) et cliquez sur **Ajouter une règle**. La section **Position Lines** s'affiche sous le nom **Lignes de réception** dans le tableau des règles.
* Le tableau des règles liste chaque règle avec sa case **Actif**, son **Nom** et sa **Section**, ainsi qu'un menu **Actions** (trois points) avec **Supprimer** pour la règle. Les règles qui ne sont pas actives ne sont pas appliquées.
* Cliquez sur une règle pour la sélectionner. Le bouton **Ajouter une règle** devient alors **Règle de mise à jour** (avec **Annuler**), et les panneaux **Critères** et **Actions** de cette règle s'ouvrent (voir ci-dessous).
* Le panneau **Fichier TOML** affiche la configuration complète du jeu de règles sous forme de texte. Les règles que vous ajoutez y sont écrites ; les utilisateurs avancés peuvent le modifier directement.
* **Enregistrer** enregistre le jeu de règles.
* **Test d'exportation Json** ouvre un panneau de test : saisissez un **Document id** et cliquez sur **Test**. Il affiche le JSON d'export que le document produit actuellement avec la configuration d'export enregistrée pour son type de document. Les modifications de règles n'y apparaissent qu'une fois le TOML enregistré et affecté dans les paramètres d'export (**Select TOML**) ; les modifications non enregistrées de l'éditeur ne sont pas utilisées. Le bouton fonctionne aussi pour les modèles **Par défaut**, ce qui vous permet de consulter leur JSON d'export avant d'en créer un duplicata.

<figure><img src="../../../../.gitbook/assets/rule-editor-test-20261207-fr.png" alt="Le panneau de test à côté du fichier TOML avec le champ Document id et le bouton Test"><figcaption><p>Le panneau de test s'ouvre à côté du fichier TOML : saisissez un identifiant de document et cliquez sur Test.</p></figcaption></figure>

Testez avec un document représentatif de l'écart que vous configurez avant de vous appuyer sur un jeu de règles modifié en production.

## Structure des règles

Chaque règle se compose de critères et d'actions, modifiés dans les panneaux **Critères** et **Actions** après la sélection d'une règle.

* Les **critères** déterminent quand la règle s'applique. Choisissez la valeur à comparer (par exemple la quantité, le prix unitaire ou les frais par unité), le **Type de comparaison** (**Différence** ou **Value**) et l'**Opérateur de comparaison** (**Égal**, **Greater than**, **Greater than or equal**, **Less than**, **Less than or equal**, **Dans les limites de la tolérance**, **Tolérance extérieure**), puis saisissez la **Valeur**. La sélection **Approuvé** / **Rejected** n'est proposée que pour **Tolérance extérieure**. Les critères peuvent être supprimés individuellement dans le tableau des critères.

<figure><img src="../../../../.gitbook/assets/rule-editor-criteria-20261207-fr.png" alt="Les panneaux Critères et Actions d'une règle sélectionnée sous le tableau des règles"><figcaption><p>Les panneaux Critères et Actions de la règle sélectionnée.</p></figcaption></figure>

* Les **actions** indiquent quoi faire lorsque les critères sont remplis : choisissez le **Type d'action** (utiliser la ligne de réception, la ligne de coût, les frais d'en-tête, les frais de ligne ou la ligne de taxe, ou créer l'entrée correspondante de note de débit ou de note de crédit ; pour la note de crédit aussi la ligne de taxe). Selon l'action, vous pouvez définir des valeurs telles que la quantité, le prix unitaire, le montant, l'élément de coût, la séquence, le compte de grand livre, le texte de pièce et **Dimension 1** à **Dimension 7**, et activer éventuellement **Ajouter une expression de condition** pour restreindre davantage l'action.

Le fichier TOML contient également un bloc de métadonnées (version, révision, auteur, description, date de création et de mise à jour) et une configuration d'export qui associe les champs DocBits aux champs de l'export (en-tête, lignes de taxe, frais d'en-tête de commande, lignes de réception, frais de ligne de commande, lignes de coût, note de débit et note de crédit). Ne modifiez la configuration d'export qu'avec les personnes responsables de l'export vers l'ERP.

## Exemples

Le [modèle TransactionConfig Pro](transactionconfig-pro-template/README.md) présente 18 cas illustratifs (quantité, prix unitaire, frais et taxe, chacun dans ou hors tolérance, approuvé ou rejeté) avec des chiffres détaillés.

## Risques

* Les jeux de règles influencent les résultats du rapprochement PO et ce qui est exporté vers l'ERP. Une règle erronée peut conduire à des montants ou des documents erronés dans le système cible.
* Le fait qu'un écart devienne une note de débit, une note de crédit, des frais de ligne ou rien dépend du jeu de règles et du mappage d'export. Confirmez le traitement comptable voulu avec votre équipe financière.
* La suppression d'un jeu de règles (ou d'une seule règle) prend effet immédiatement ; il n'y a pas de demande de confirmation. Dupliquez d'abord le jeu de règles si vous pouvez en avoir de nouveau besoin.
