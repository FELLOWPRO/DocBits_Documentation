# Gestionnaire de mise en page

<figure><img src="../../../../../.gitbook/assets/layout-manager-overview-en.png" alt="Layouts and Selection Rules for the Invoice document type: the Layouts and Selection rules tabs with their counts, the Document Type chip, the Field Validation, Approval, Reject and Review screen tabs, the layout cards with their Custom badge and Edit, Clone and Delete actions, and the New layout button"><figcaption>Le Gestionnaire de mise en page pour le type de document Invoice.</figcaption></figure>

Le **Gestionnaire de mise en page** détermine l’aspect d’un type de document pour les personnes qui valident, approuvent, rejettent et révisent les documents : quels champs et quels groupes apparaissent à l’écran, dans quel ordre, et comment chaque champ se comporte. Chaque type de document possède ses propres mises en page.

La page s’ouvre sur **Layouts & Selection Rules** : les mises en page sont des agencements de champs réutilisables, indépendants de l’origine du document, et les règles déterminent la mise en page attribuée à un document.

#### Écrans et types de mise en page

La validation, l’approbation, le rejet et la revue sont des écrans distincts, et chacun possède ses propres mises en page, ses propres règles et sa propre mise en page par défaut — une règle d’approbation ne modifie jamais l’écran de validation. Changez d’écran avec les onglets **Field Validation**, **Approval**, **Reject** et **Review**.

#### Cartes de mise en page

Dans l’onglet **Layouts**, chaque mise en page de l’écran sélectionné est une carte. Une carte indique le nom de la mise en page, si elle appartient à votre organisation (**Custom**) ou s’il s’agit de la mise en page **System default**, la date de sa dernière modification et si une règle de sélection la cible. **Edit** ouvre la mise en page dans le Layout Builder, **Clone** la copie sous un nom de votre choix et **Delete** la supprime — la mise en page System default peut seulement être consultée, ni modifiée ni supprimée. **New layout** demande un nom et ouvre le Layout Builder sur la nouvelle mise en page vide. Le filtre au-dessus des cartes bascule entre **All**, **My layouts** et **System**.

#### Le Layout Builder

**Edit** ouvre le [Layout Builder](navigating-the-layout-manager.md) :

* **Structure**, **Fields** et **Elements** à gauche — la mise en page sous forme d’arborescence, chaque champ du type de document avec un compteur des champs déjà placés, et les groupes et éléments de formulaire que vous pouvez faire glisser sur le canevas.
* Le **canevas** au centre montre la mise en page telle que l’utilisateur la voit. **Main layout** et **Table** basculent entre la page et un tableau de lignes d’articles, **Document** ouvre le document d’exemple à côté.
* Le panneau **Properties** à droite suit l’élément sélectionné, avec ses paramètres regroupés en **Display**, **Behaviour**, **Values & lists** et **Automation**. Les groupes et les séparateurs horizontaux disposent aussi de **Borders & spacing**.

**Save** dans l’en-tête enregistre la mise en page. Voir [Enregistrer et appliquer les modifications](save-and-apply-changes.md) pour les autres actions de l’en-tête.

#### Quelle mise en page reçoit un document

L’onglet **Selection rules** de chaque écran contient les règles qui choisissent la mise en page, et la ligne **FALLBACK** correspond à la mise en page par défaut utilisée lorsqu’aucune règle ne correspond. Voir [Règles de sélection de mise en page](layout-selection-rules.md).

#### Pages associées

* [Objectif et utilisation](purpose-and-use.md)
* [Naviguer dans le Layout Builder](navigating-the-layout-manager.md)
* [Configuration des propriétés des champs](configuring-field-properties.md)
* [Utiliser l’aperçu du modèle](using-the-template-preview.md)
* [Enregistrer et appliquer les modifications](save-and-apply-changes.md)
* [Règles de sélection de mise en page](layout-selection-rules.md)
* [Bonnes pratiques](best-practices.md)
* [Dépannage](troubleshooting.md)
