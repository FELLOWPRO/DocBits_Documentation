# Gestion des règles

La gestion des règles (Rule Management) définit ce que fait DocBits lorsqu'une facture ne correspond pas à sa commande d'achat (PO), par exemple lorsque la quantité, le prix unitaire, les frais supplémentaires ou la taxe diffèrent. Un jeu de règles décrit, pour chaque type d'écart, si les valeurs de la facture sont acceptées, si les valeurs de la PO sont utilisées à la place, et comment un écart restant est transmis dans l'export (par exemple comme frais de ligne ou comme note de débit/crédit).

Utilisez-la lorsque vous exportez vers un ERP et que votre processus exige un traitement défini des écarts de PO. Les jeux de règles sont modifiés par les administrateurs, en général avec la personne responsable du mappage d'export vers l'ERP. Un jeu de règles est un fichier TOML : il peut être choisi comme fichier de mappage d'un export M3 (voir [Exportation](../export.md), option **Select TOML**) et pilote donc aussi ce qui est envoyé à l'ERP.

## Où la trouver

**Paramètres** → **Traitement des documents** → **Lookup Master Data** → **Rule Management** (à côté de **List of Values**). Si l'entrée n'est pas visible, un administrateur peut vérifier que le module Rule Management est activé sous **Paramètres** → **Module**.

<figure><img src="../../../../.gitbook/assets/s150-rule_management-fr.png" alt="Liste Rule Management avec le bouton Nouveau ; les noms des jeux de règles sont masqués"><figcaption><p>Liste Rule Management. Les noms configurés sont masqués dans cet exemple.</p></figcaption></figure>

## La liste des jeux de règles

| Colonne | Signification |
| --- | --- |
| **Name** | Nom du jeu de règles. Les entrées avec un badge orange **Default** sont des modèles fournis avec DocBits. |
| **Description** | Bref résumé de ce que traite le jeu de règles. |
| **Last Modified By** | Utilisateur qui a modifié le jeu de règles en dernier. |
| **Last Modified At** | Date de la dernière modification. |
| **Actions** | Le menu de la ligne (trois points) propose **Edit**, **Duplicate** et **Delete**. **Delete** n'est pas proposé pour les lignes **Default**. |

**Name** et **Description** peuvent être triés et filtrés ; la liste affiche 25 lignes par page.

Cliquez sur **Nouveau** pour créer un jeu de règles. Un nouveau jeu de règles part du modèle par défaut lorsqu'il en existe un ; le **Name** est obligatoire pour pouvoir enregistrer. Cliquez sur une ligne (ou choisissez **Edit**) pour ouvrir l'éditeur.

{% hint style="info" %}
Les modèles **Default** sont en lecture seule : ils s'ouvrent comme « View Template », leurs cases de règles, **Save** et **Test Export Json** sont désactivés, et ils ne peuvent pas être supprimés. Pour en adapter un, dupliquez-le. La copie reçoit le suffixe « (Copy) » et peut être modifiée librement.
{% endhint %}

## L'éditeur

<figure><img src="../../../../.gitbook/assets/s150-rule_detailed_editing-fr.png" alt="Éditeur de règles avec les champs Nom et Description, une ligne Add Rule avec une liste Section, le tableau des règles avec les colonnes Active, Name et Section, et le fichier TOML à droite"><figcaption><p>Éditeur de règles : les règles à gauche, le fichier TOML sous-jacent à droite.</p></figcaption></figure>

* **Name** et **Description** identifient le jeu de règles dans la liste.
* **Add Rule** : saisissez un nom de règle, choisissez la **Section** concernée (**Cost Lines**, **Tax Lines**, **Position Lines**, **Line Charges** ou **Header Charges**) et cliquez sur **Add Rule**. La section **Position Lines** s'affiche sous le nom **Receipt Lines** dans le tableau des règles.
* Le tableau des règles liste chaque règle avec sa case **Active**, son **Name** et sa **Section**, ainsi qu'un menu **Actions** (trois points) avec **Delete** pour la règle. Les règles qui ne sont pas actives ne sont pas appliquées.
* Cliquez sur une règle pour la sélectionner. Le bouton **Add Rule** devient alors **Update Rule** (avec **Cancel**), et les panneaux **Criteria** et **Actions** de cette règle s'ouvrent (voir ci-dessous).
* Le panneau **TOML-File** affiche la configuration complète du jeu de règles sous forme de texte. Les règles que vous ajoutez y sont écrites ; les utilisateurs avancés peuvent le modifier directement.
* **Save** enregistre le jeu de règles.
* **Test Export Json** ouvre un panneau de test : saisissez un **Document id** et cliquez sur **Test**. Il affiche le JSON d'export que le document produit actuellement avec la configuration d'export enregistrée pour son type de document. Les modifications de règles n'y apparaissent qu'une fois le TOML enregistré et affecté dans les paramètres d'export (**Select TOML**) ; les modifications non enregistrées de l'éditeur ne sont pas utilisées. Le bouton est désactivé pour les modèles **Default**.

Testez avec un document représentatif de l'écart que vous configurez avant de vous appuyer sur un jeu de règles modifié en production.

## Structure des règles

Chaque règle se compose de critères et d'actions, modifiés dans les panneaux **Criteria** et **Actions** après la sélection d'une règle.

* Les **critères** déterminent quand la règle s'applique. Choisissez la valeur à comparer (par exemple la quantité, le prix unitaire ou les frais par unité), le **Comparison Type** (**Difference** ou **Value**) et le **Comparison Operator** (**Equal**, **Greater than**, **Greater than or equal**, **Less than**, **Less than or equal**, **Within tolerance**, **Outside tolerance**), puis saisissez la **Value**. La sélection **Approved** / **Rejected** n'est proposée que pour **Outside tolerance**. Les critères peuvent être supprimés individuellement dans le tableau des critères.
* Les **actions** indiquent quoi faire lorsque les critères sont remplis : choisissez l'**Action Type** (utiliser la ligne de réception, la ligne de coût, les frais d'en-tête, les frais de ligne ou la ligne de taxe, ou créer l'entrée correspondante de note de débit ou de note de crédit ; pour la note de crédit aussi la ligne de taxe). Selon l'action, vous pouvez définir des valeurs telles que la quantité, le prix unitaire, le montant, l'élément de coût, la séquence, le compte de grand livre, le texte de pièce et **Dimension 1** à **Dimension 7**, et activer éventuellement **Add condition expression** pour restreindre davantage l'action.

Le fichier TOML contient également un bloc de métadonnées (version, révision, auteur, description, date de création et de mise à jour) et une configuration d'export qui associe les champs DocBits aux champs de l'export (en-tête, lignes de taxe, frais d'en-tête de commande, lignes de réception, frais de ligne de commande, lignes de coût, note de débit et note de crédit). Ne modifiez la configuration d'export qu'avec les personnes responsables de l'export vers l'ERP.

## Exemples

Le [modèle TransactionConfig Pro](transactionconfig-pro-template/README.md) présente 18 cas illustratifs (quantité, prix unitaire, frais et taxe, chacun dans ou hors tolérance, approuvé ou rejeté) avec des chiffres détaillés.

## Risques

* Les jeux de règles influencent les résultats du rapprochement PO et ce qui est exporté vers l'ERP. Une règle erronée peut conduire à des montants ou des documents erronés dans le système cible.
* Le fait qu'un écart devienne une note de débit, une note de crédit, des frais de ligne ou rien dépend du jeu de règles et du mappage d'export. Confirmez le traitement comptable voulu avec votre équipe financière.
* La suppression d'un jeu de règles (ou d'une seule règle) prend effet immédiatement ; il n'y a pas de demande de confirmation. Dupliquez d'abord le jeu de règles si vous pouvez en avoir de nouveau besoin.
