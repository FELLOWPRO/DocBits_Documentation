# Configurer les propriétés d’un champ

Le **Layout Builder** contrôle l’apparence d’un champ dans une mise en page de document : son libellé, sa largeur et son comportement pendant la modification d’un document. Il est distinct des [paramètres de champs](../fields/configuring-field-properties-1.md) du type de document, où vous configurez les valeurs obligatoires, la validation, l’OCR et la correspondance.

Le panneau **Properties** à droite du générateur est toujours ouvert et suit ce que vous sélectionnez ; vous pouvez ainsi parcourir la mise en page et ajuster les champs l’un après l’autre sans quitter l’écran.

## Sélectionner le champ à modifier

1. Allez dans **Paramètres → Types de documents** et sélectionnez **Layouts** sur la carte d’un type de document.
2. Sélectionnez **Edit** sur la mise en page à modifier. Le Layout Builder s’ouvre sur l’onglet **Fields**.
3. Sélectionnez le champ sur le canevas, ou une ligne dans l’onglet **Structure** ou **Fields**. Le champ est mis en évidence sur le canevas et le panneau **Properties** l’affiche : le libellé et, juste sous le titre, le nom technique du champ avec une icône de copie.

<figure><img src="../../../../../.gitbook/assets/layout-builder-field-properties-en-20261102.png" alt="Layout Builder avec le champ Invoice number sélectionné sur le canevas de la facture ; le panneau Properties à droite affiche le libellé Invoice number, le nom technique invoice_id avec une icône de copie et la section Display avec Element Width in Percentage à 50 et les préréglages 25, 33, 50, 66, 75 et 100"><figcaption><p><em>Illustration · anglais</em> — Le panneau Properties affiche le champ sélectionné, ici <strong>Invoice number</strong> avec le nom technique <code>invoice_id</code>.</p></figcaption></figure>

Lisez le nom technique du champ avant de modifier une option. Deux champs peuvent porter le même libellé, par exemple deux champs nommés **Delivery date**, et seul le nom technique permet de les distinguer.

## Les sections du panneau Properties

Le panneau regroupe ses options en sections repliables. Seules les sections qui s’appliquent à l’élément sélectionné sont affichées — un élément de texte, par exemple, n’a pas de section **Behaviour**. Sélectionnez le titre d’une section pour l’ouvrir ou la fermer.

<figure><img src="../../../../../.gitbook/assets/layout-builder-properties-display-en-20261102.png" alt="Panneau Properties du champ Invoice number avec la section Display ouverte (Label, Field Name, Display Label On Left, Element Width in Percentage avec les préréglages 25 à 100 et Is Textarea) et la section Behaviour ouverte (Readonly, Hidden et Tab index)"><figcaption><p><em>Illustration · anglais</em> — <strong>Display</strong> et <strong>Behaviour</strong> du champ sélectionné.</p></figcaption></figure>

| Section | Options | Ce qu’elle modifie |
| --- | --- | --- |
| **Display** | **Label**, **Field Name**, **Display Label On Left**, **Element Width in Percentage**, **Is Textarea** | Le texte affiché pour le champ, le nom sous lequel l’application l’enregistre, la position du libellé, la largeur dans sa ligne et si la saisie occupe plusieurs lignes. |
| **Behaviour** | **Readonly**, **Hidden**, **Tab index** | Si le champ peut être modifié, s’il est masqué dans cette mise en page, et sa position lorsqu’on parcourt le formulaire avec la touche Tab. |
| **Values & lists** | **Select AI modeltype**, **Select list of values**, **Field length**, **Banned keywords** | Quel modèle d’IA et quelle liste de valeurs le champ peut utiliser, le nombre maximal de caractères et les mots que le champ ne doit pas accepter. |
| **Automation** | **Run workflow on change**, **Run script on Change** | Lance un workflow ou un script dès que la valeur du champ change. Configurez d’abord le workflow ou le script. |

**Element Width in Percentage** accepte un nombre ; les préréglages **25**, **33**, **50**, **66**, **75** et **100** à côté le définissent en un clic. Un champ à **50** occupe la moitié de sa ligne ; deux champs à **50** tiennent côte à côte.

<figure><img src="../../../../../.gitbook/assets/layout-builder-properties-values-automation-en-20261102.png" alt="Panneau Properties défilé jusqu’aux sections Behaviour, Values & lists et Automation : Readonly, Hidden et Tab index, puis Select AI modeltype, Select list of values, Field length et Banned keywords, puis Run workflow on change et Run script on Change"><figcaption><p><em>Illustration · anglais</em> — <strong>Values & lists</strong> et <strong>Automation</strong> pour le même champ.</p></figcaption></figure>

**Banned keywords** accepte une liste séparée par des virgules, par exemple `_, *`. **Field length** limite le nombre de caractères que le champ accepte.

### Options qui dépendent de l’élément

Certaines options n’apparaissent que pour certains éléments :

| Élément | Option | Ce qu’elle fait |
| --- | --- | --- |
| Champ avec **Display Label On Left** activé | **Label Width in Percentage** | Part de la ligne occupée par le libellé, de 3 à 100. |
| Champ de texte | **Enforce list of values** (après avoir sélectionné une liste de valeurs) | Seules les valeurs de la liste sélectionnée sont acceptées. |
| Check Box | **Field group**, **Field threshold** | Groupe et seuil auxquels appartient la case à cocher. |
| Button | **Select Button Type** | Ce que fait le bouton. Les boutons des mises en page d’approbation ont aussi **Select Button Appearance**. |
| Bouton Save and go back to Dashboard | **Enforce validation** | Valide le document avant que le bouton ne l’enregistre. |
| Horizontal Separator | **Color**, **Size** | Couleur et épaisseur (1 à 10) du trait. |
| Extracted Tables | **Column Header Prefix** | Texte placé devant les en-têtes de colonnes. |
| Group | **Is Sticky Group**, **Is Hidden Group**, raccourci du groupe | Un groupe fixe est marqué comme zone fixe de l’écran de validation. Un groupe masqué est omis, voir ci-dessous. Avec le raccourci, vous définissez une combinaison de touches pour le groupe ; si elle est déjà utilisée, le générateur l’indique et **Shift+K** affiche les raccourcis existants. |
| Group | **Borders & spacing** : **Active Right Border**, **Active Bottom Border** | Quelles bordures du groupe sont tracées. |
| Horizontal Separator | **Borders & spacing** : **Space From Top**, **Space From Bottom** | L’espace au-dessus et en dessous du trait. |
| Table Of Checkboxes, Extracted Table | Section **Table** | Paramètres du tableau, de la ligne ou de la colonne sélectionné(e). |
| Button | **Translation Key** | Traduction du libellé, voir [Layout Builder](../../../../setup/document-types/layout-builder.md). |

Si un champ est marqué comme masqué dans les [paramètres de champs](../fields/configuring-field-properties-1.md), les utilisateurs ne le voient pas même s’il fait partie de la mise en page ; le panneau **Properties** l’indique et propose un bouton **Make visible**.

## Masquer un groupe

Un groupe entier, par exemple **Invoice Details**, peut être masqué sur l’écran de validation. Sélectionnez le groupe sur le canevas ou dans l’onglet **Structure** et activez **Is Hidden Group** dans le panneau **Properties**. Les nouveaux groupes sont visibles au départ.

Un groupe masqué n’est omis que de l’écran de validation. Ses champs conservent leurs valeurs et sont toujours validés et exportés.

Pour masquer ou afficher un groupe document par document, utilisez la fonction de script [`set_group_is_hidden()`](../script/scripting-in-docbits/field-functions.md#set_group_is_hidden). Un paramètre de script l’emporte sur l’interrupteur pour ce document : un script peut afficher un groupe que la mise en page masque, ou masquer un groupe que la mise en page affiche.

## Enregistrer la modification

Chaque modification apparaît immédiatement sur le canevas et reste non enregistrée jusqu’à ce que vous sélectionniez **Save** dans l’en-tête du générateur. Voir [Enregistrer et appliquer les modifications](save-and-apply-changes.md) pour les autres actions de l’en-tête, y compris la génération de modèles et les modèles par défaut.

La validation, l’OCR, la correspondance et les valeurs obligatoires ne font pas partie de ce panneau. Configurez-les dans les paramètres de champs du type de document, décrits dans [Configuration des propriétés de champ](../fields/configuring-field-properties-1.md). Pour une visite de l’ensemble de l’écran, voir [Naviguer dans le Layout Builder](navigating-the-layout-manager.md).

Les noms techniques des champs et les noms d’origine configurés ne sont pas traduits automatiquement. N’enregistrez que les modifications prévues et testez l’écran de validation obtenu avec des documents représentatifs. Pour les seuils de validation et de reconnaissance du type de document, voir [Paramétrage de la validation et du score de correspondance](../fields/setting-validation-and-match-score.md).
