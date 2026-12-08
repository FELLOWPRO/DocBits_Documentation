# Enregistrer et appliquer les modifications

Les modifications effectuées dans le Layout Builder ne prennent effet qu'une fois enregistrées. L'enregistrement associe la mise en page au type de document, afin que les nouveaux documents l'utilisent.

## Enregistrer vos modifications

Après avoir modifié la mise en page, sélectionnez **Enregistrer** en haut à droite de l'en-tête, ou appuyez sur **Ctrl+S** (**Cmd+S** sur Mac).

<figure><img src="../../../../../.gitbook/assets/layout-builder-header-saved-20261207-fr.png" alt="Layout Builder avec le nom de la mise en page, le type de document et le type de mise en page à gauche et, à droite, les boutons-icônes Générer automatiquement un modèle, Défaire, Refaire, Modifier JSON, Copier JSON, Paramètres de mise en page et le bouton Enregistrer grisé"><figcaption><p>L'en-tête du Layout Builder sans modification : <strong>Enregistrer</strong> est grisé.</p></figcaption></figure>

Pendant que vous travaillez, l'en-tête indique l'état de vos modifications :

- **Enregistrer** est grisé tant que la mise en page n'a pas changé : il n'y a rien à enregistrer.
- **Modifications non enregistrées** apparaît dès que vous modifiez la mise en page, y compris en la renommant. **Enregistrer** est alors disponible.

<figure><img src="../../../../../.gitbook/assets/layout-builder-header-unsaved-20261207-fr.png" alt="En-tête du Layout Builder avec l'indication Modifications non enregistrées à côté des boutons-icônes, Défaire disponible et Enregistrer actif"><figcaption><p>L'indication <strong>Modifications non enregistrées</strong> s'affiche tant que la mise en page n'a pas été enregistrée.</p></figcaption></figure>

Après un enregistrement réussi, l'indication est remplacée par l'heure du dernier enregistrement.

Une mise en page **System default** ne peut pas être modifiée. Son en-tête affiche « This is a system default layout and cannot be edited. » et n'a pas de bouton **Enregistrer**. [Clonez](README.md) la mise en page dans l'onglet **Layouts** et modifiez la copie.

### La vérification avant l'enregistrement

Avant qu'une mise en page soit enregistrée, DocBits la vérifie. En cas de problème, une boîte de dialogue liste chaque problème, et la sélection d'une entrée mène à l'élément sur le canevas :

- la mise en page n'a **pas de nom** (chaque mise en page en a besoin d'un — renommez-la avec le crayon à côté du nom),
- un **champ est utilisé deux fois** dans la mise en page,
- un **groupe est vide**,
- un champ de la mise en page **n'existe plus** dans les [paramètres de champs](../fields/configuring-field-properties-1.md) du type de document, par exemple parce qu'il a été renommé.

Dans ce dernier cas, la boîte de dialogue propose **Remove missing fields** et **Remove missing fields (and save)**. Les deux retirent les éléments concernés de la mise en page ; vous pouvez ensuite replacer le champ sous son nouveau nom. Corrigez les autres problèmes sur le canevas et sélectionnez de nouveau **Enregistrer**. Les mises en page où un nom de champ est utilisé deux fois sont également refusées, avec un message qui nomme le champ.

### Quitter avec des modifications non enregistrées

Si vous tentez de quitter le Layout Builder avec des modifications non enregistrées, DocBits affiche la question **Faut-il rejeter les modifications ?**. Sélectionnez **Annuler** pour rester et enregistrer, ou **OK** pour partir sans enregistrer. La même question apparaît lorsque vous changez de type de document, de type de mise en page ou, dans le générateur basé sur l'origine, d'origine. Si vous fermez l'onglet du navigateur, c'est le navigateur lui-même qui vous avertit.

<figure><img src="../../../../../.gitbook/assets/layout-builder-save-leave-prompt-fr.png" alt="Boîte de dialogue demandant de confirmer la sortie du Layout Builder avec des modifications non enregistrées"><figcaption>Confirmation affichée lorsque vous quittez avec des modifications non enregistrées.</figcaption></figure>

## Autres actions de l'en-tête

Les autres actions de mise en page sont des boutons-icônes distincts à côté d'**Enregistrer** ; survolez une icône pour voir son nom :

- **Défaire** et **Refaire** (Undo et Redo) — reculent et avancent dans vos modifications dans le générateur. **Ctrl+Z** annule, **Ctrl+Shift+Z** (ou **Ctrl+Y**) rétablit ; sur Mac, utilisez **Cmd** au lieu de **Ctrl**. Dans un champ de texte, c'est l'annulation propre au navigateur qui s'applique.
- **Modifier JSON** (sur une mise en page en lecture seule : **View JSON**) — affiche ou modifie la définition brute de la mise en page au format JSON. Ne l'utilisez que si vous connaissez le format de la mise en page.
- **Copier JSON** — copie la définition de la mise en page dans le presse-papiers.
- **Paramètres de mise en page** — ouvre les paramètres généraux de la mise en page, voir ci-dessous.
- **Générer automatiquement un modèle** — construit automatiquement une mise en page à partir des champs du type de document. Disponible uniquement sur les mises en page Field Validation.
- **Apply Default layout to Origins** et **Use default template** — affichés uniquement lorsque **Manage Layouts** est désactivé pour le type de document (le générateur basé sur l'origine, voir [Mises en page par origine](../../../../setup/document-types/origin-layouts.md)). **Apply Default layout to Origins** copie la mise en page par défaut dans les mises en page des origines que vous sélectionnez ; **Use default template** réinitialise la mise en page actuelle à la valeur par défaut après confirmation. Les deux remplacent l'agencement affiché ; vérifiez donc d'abord le type de document et la mise en page, ou clonez d'abord la mise en page.

{% hint style="warning" %}
**Générer automatiquement un modèle** et **Use default template** remplacent l'agencement dans le générateur. Vérifiez le résultat avant de sélectionner **Enregistrer**.
{% endhint %}

### Paramètres de mise en page

**Paramètres de mise en page** ouvre une petite boîte de dialogue avec des cases à cocher pour l'ensemble de la mise en page :

- **Show Tab Index** — affiche le numéro d'ordre de tabulation sur les champs dans le générateur, afin que vous puissiez vérifier l'ordre de tabulation. C'est une aide à l'affichage pour la modification.
- **Générer automatiquement l'index des onglets** — les ordres de tabulation sont attribués automatiquement aux champs de saisie, dans l'ordre séquentiel.
- **Disable Extraction** — masque la case grise de confirmation de l'extraction sur l'écran de validation des champs.
- **Compteur de temps passé en validation** — affiche un compteur de temps passé dans la vue de validation.

<figure><img src="../../../../../.gitbook/assets/layout-builder-settings-dialog-20261207-fr.png" alt="Boîte de dialogue Paramètres de mise en page avec les quatre cases à cocher Show Tab Index, Générer automatiquement l'index des onglets, Disable Extraction et Compteur de temps passé en validation"><figcaption><p>La boîte de dialogue <strong>Paramètres de mise en page</strong>.</p></figcaption></figure>

N'oubliez pas de sélectionner **Enregistrer** après avoir modifié un paramètre.

## Appliquer les modifications

Une mise en page n'est pas copiée sur un document. DocBits choisit la mise en page d'un document chaque fois que le document est ouvert, puis de nouveau après son enregistrement, en confrontant les [règles de sélection](layout-selection-rules.md) aux valeurs actuelles du document :

- Une fois enregistrée, la mise en page mise à jour est utilisée par tous les documents que les règles lui attribuent, nouveaux comme déjà traités.
- Pour changer la mise en page qu'un document reçoit, modifiez les règles de sélection, pas la mise en page.

## Tester les modifications

Après l'enregistrement, ouvrez un document de ce type de document et vérifiez que les champs et les groupes apparaissent comme prévu. S'il manque quelque chose, revenez dans le Layout Builder, ajustez la mise en page et enregistrez de nouveau.
