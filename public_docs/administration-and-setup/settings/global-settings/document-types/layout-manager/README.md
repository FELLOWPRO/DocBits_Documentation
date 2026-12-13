# Gestionnaire de mise en page

<figure><img src="../../../../../.gitbook/assets/layout-manager-overview-en.png" alt="Layouts and Selection Rules pour le type de document Facture : les onglets Layouts et Selection rules, la pastille du type de document, les onglets d’écran Validation des champs, Approbation, Rejeter et Revoir, les cartes de mise en page avec leur badge Sur mesure et les actions Edit, Cloner et Delete, ainsi que le bouton New layout"><figcaption><em>Illustration · anglais</em> — Le Gestionnaire de mise en page pour le type de document Facture.</figcaption></figure>

Le **Gestionnaire de mise en page** détermine l’aspect d’un type de document pour les personnes qui valident, approuvent, rejettent et révisent les documents : quels champs et quels groupes apparaissent à l’écran, dans quel ordre, et comment chaque champ se comporte. Chaque type de document possède ses propres mises en page.

Le lien **Layouts** de la carte du type de document ouvre toujours cette page, **Layouts & Selection Rules**. Les mises en page sont des agencements de champs réutilisables, indépendants de l’origine du document, et les [règles de sélection](layout-selection-rules.md) déterminent la mise en page attribuée à un document. Si **Manage Layouts** est désactivé pour le type de document, la page ne gère que les mises en page, qui s’ouvrent dans le générateur basé sur l’origine décrit dans [Mises en page par origine](../../../../setup/document-types/origin-layouts.md).

#### Écrans et types de mise en page

La validation, l’approbation, le rejet et la revue sont des écrans distincts, et chacun possède ses propres mises en page, ses propres règles et sa propre mise en page par défaut — une règle d’approbation ne modifie jamais l’écran de validation. Changez d’écran avec les onglets **Validation des champs**, **Approbation**, **Rejeter** et **Revoir**.

#### Cartes de mise en page

Dans l’onglet **Layouts**, chaque mise en page de l’écran sélectionné est une carte. Une carte indique le nom de la mise en page, si elle appartient à votre organisation (**Sur mesure**) ou s’il s’agit de la mise en page **System default**, la date de sa dernière modification et si une règle de sélection la cible (**Not targeted by rules** ou **Target of n rules**). **Edit** ouvre la mise en page dans le Layout Builder. **Cloner** la copie sous un nom de votre choix ; le nom proposé est le nom de la mise en page suivi de **(Clone)**, et un nom déjà pris reçoit un numéro, par exemple **(2)**. **Delete** supprime une mise en page personnalisée après confirmation ; une mise en page vers laquelle pointe encore une règle de sélection ne peut pas être supprimée tant que vous n’avez pas modifié ou supprimé la règle. La mise en page par défaut du système peut seulement être consultée (**View** au lieu de **Edit**) et clonée, ni modifiée ni supprimée. **New layout** demande un nom et ouvre le Layout Builder sur la nouvelle mise en page vide. Lorsqu’une seule mise en page par type est possible (le générateur basé sur l’origine), DocBits ouvre la mise en page existante et vous en informe au lieu d’en créer une seconde. Le filtre au-dessus des cartes bascule entre les mises en page **All**, **My layouts** et **System**.

#### Le Layout Builder

**Edit** ouvre le [Layout Builder](navigating-the-layout-manager.md) :

* **Structure**, **Fields** et **Elements** à gauche — la mise en page sous forme d’arborescence, chaque champ du type de document avec un compteur des champs déjà placés, et les groupes et éléments de formulaire que vous pouvez faire glisser sur le canevas.
* Le **canevas** au centre montre la mise en page telle que l’utilisateur la voit. **Main layout** et **Table** basculent entre la page et un tableau de lignes d’articles, **Document** ouvre le document d’exemple à côté.
* Le panneau **Properties** à droite suit l’élément sélectionné, avec ses paramètres regroupés en **Display**, **Behaviour**, **Values & lists** et **Automation**. Les groupes et les séparateurs horizontaux disposent aussi de **Borders & spacing**, et les éléments de tableau d’une section **Table**.

**Save** dans l’en-tête enregistre la mise en page ; auparavant, DocBits vérifie la mise en page à la recherche de problèmes tels qu’un nom manquant, un champ utilisé deux fois ou un groupe vide. Voir [Enregistrer et appliquer les modifications](save-and-apply-changes.md) pour la vérification, l’annulation et le rétablissement, les boutons JSON et les paramètres de mise en page.

#### Quelle mise en page reçoit un document

L’onglet **Règles de sélection** de chaque écran contient les règles qui choisissent la mise en page, et la ligne **FALLBACK** correspond à la mise en page par défaut utilisée lorsqu’aucune règle ne correspond. Les règles sont vérifiées chaque fois qu’un document est ouvert ; une modification enregistrée d’une mise en page s’applique donc aussi aux documents traités auparavant. Voir [Règles de sélection de mise en page](layout-selection-rules.md).

#### Bonnes pratiques

* Regroupez les champs apparentés et placez en haut de chaque groupe les champs dont les utilisateurs ont besoin en premier.
* Clonez la mise en page standard et ajustez la copie plutôt que de partir de zéro, afin que toutes les mises en page conservent la même structure de base. La mise en page par défaut du système ne peut être que consultée.
* Les paramètres d’obligation, de validation et d’OCR appartiennent au champ, pas à la mise en page ; une mise en page détermine seulement ce qui est affiché et où.
* Après une modification, ouvrez un document réel du type et vérifiez le résultat. Les mises en page des écrans de validation, d’approbation, de rejet et de revue sont distinctes.

#### Pages associées

* [Naviguer dans le Layout Builder](navigating-the-layout-manager.md)
* [Configuration des propriétés des champs](configuring-field-properties.md)
* [Utiliser l’aperçu du modèle](using-the-template-preview.md)
* [Enregistrer et appliquer les modifications](save-and-apply-changes.md)
* [Règles de sélection de mise en page](layout-selection-rules.md)
* [Dépannage](troubleshooting.md)
