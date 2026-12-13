# Appearance

**Appearance** permet à un administrateur de donner à la copie de DocBits de l'organisation son propre aspect : la couleur principale de l'application, un thème de couleurs pour les modes clair et sombre, le rayon d'angle, la densité, les ombres et la police. Tous les membres de l'organisation voient le résultat après leur prochain chargement de page. Cela ne change jamais la mise en page ni ce que fait une fonction, seulement la manière dont elle est dessinée.

> **Accès :** Appearance est une page réservée aux administrateurs. Ouvrez **Paramètres → Organisation et accès → Apparence**.

## Qui peut le modifier

Seuls les administrateurs de l'organisation peuvent ouvrir la page et enregistrer ou réinitialiser un thème. Tous les autres membres de l'organisation ne voient que le résultat.

## Disposition de la page

La barre d'en-tête en haut à droite contient quatre boutons qui s'appliquent à l'ensemble de la page :

| Bouton | Ce qu'il fait |
|---|---|
| **Importer du JSON** | Charge un fichier de thème (`.json`) dans l'éditeur. Rien n'est enregistré tant que vous ne cliquez pas sur **Enregistrer**. |
| **Exporter** | Télécharge le thème actuellement affiché dans l'éditeur sous forme de fichier `.json`. Désactivé tant que le thème comporte une erreur (par exemple une ligne de surcharge invalide). |
| **Réinitialiser le thème** | Supprime le thème enregistré de l'organisation après confirmation. Désactivé tant qu'aucun thème n'a été enregistré pour l'organisation. |
| **Enregistrer** | Enregistre la page : l'App-Color et le thème en une seule étape. Désactivé tant que rien n'a changé. |

Sous l'en-tête, la page affiche les cartes suivantes, de haut en bas. Sur les grands écrans (1280 px et plus), elles forment une colonne à gauche et l'**Aperçu** reste visible à droite ; sur les écrans plus étroits, l'aperçu passe sous les cartes.

| Carte | Ce qu'elle contient |
|---|---|
| **Modèles** | Trois thèmes de départ prêts à l'emploi (DocBits Default, Christmas, Purple Glossy). **Appliquer** en charge un dans l'éditeur (pas encore enregistré) ; **Télécharger** enregistre son fichier `.json`. |
| **Couleur de l'application** | La couleur principale de l'interface, utilisée par exemple pour distinguer les environnements de test, de sandbox et de production. Voir [Définir l'App-Color](global-settings/company-information/defining-app-color-in-company-settings.md). |
| **Général** | Nom du thème (64 caractères maximum), **police**, **Rayon de courbure**, **Densité** et **Ombre**. |
| **Couleurs** | Onglets **Lumière** et **Sombre** avec un champ par couleur, regroupés en Surfaces, Brand, Neutrals, Status, Charts et, le cas échéant, Other. Une liste **Couleurs dérivées** repliée, en lecture seule, montre les couleurs que DocBits calcule à partir des précédentes (états de survol, anneaux de focus et similaires). |
| **Options avancées** | Une ligne `--token: value` par entrée, pour le cas rare où les contrôles ci-dessus ne suffisent pas. |

Un seul **Enregistrer** couvre toutes les cartes. Il n'existe pas d'enregistrement séparé pour l'App-Color.

<figure><img src="../../.gitbook/assets/appearance-page-20261207-fr.png" alt="Page Apparence avec la barre d'en-tête, les cartes Modèles, Couleur de l'application, Général et Couleurs et le panneau Aperçu"><figcaption><p>La page Apparence : barre d'en-tête avec Importer du JSON, Exporter, Réinitialiser le thème et Enregistrer, les cartes à gauche et l'Aperçu à droite.</p></figcaption></figure>

{% hint style="warning" %}
**Les thèmes d'organisation ne sont pas disponibles pour cette organisation.** Si la page affiche cet avis, le service de thèmes ne répond pas pour votre organisation, ce qui se produit lorsque l'organisation n'est pas sur le [canal de publication](global-settings/company-information/README.md#release-channel) Nova. L'application de modèles, l'enregistrement et la réinitialisation du thème sont alors désactivés et le thème DocBits par défaut reste actif. La carte App-Color continue de fonctionner et peut toujours être enregistrée.
{% endhint %}

### Modifier les couleurs

Chaque couleur dispose d'un échantillon (cliquez dessus pour ouvrir le sélecteur de couleur du navigateur) et d'un champ hexadécimal à côté dans lequel vous pouvez saisir ou coller une valeur. Laissez une couleur vide pour conserver la valeur DocBits par défaut de cette couleur : le champ affiche la valeur par défaut comme texte indicatif et l'échantillon a une bordure pointillée tant qu'il est vide. Le bouton d'effacement à côté d'un champ le vide à nouveau. Basculez entre les onglets **Lumière** / **Sombre** pour régler l'autre mode ; une couleur que vous ne définissez pas en mode sombre conserve sa propre valeur DocBits par défaut pour le sombre et ne reprend pas la valeur claire.

<figure><img src="../../.gitbook/assets/appearance-colours-dark-20261207-fr.png" alt="Carte Couleurs sur l'onglet Sombre à côté de l'Aperçu"><figcaption><p>La carte Couleurs sur l'onglet Sombre. L'Aperçu montre le résultat en mode sombre.</p></figcaption></figure>

{% hint style="info" %}
Les couleurs sont saisies en hexadécimal : `#rrggbb` ou `#rrggbbaa` (avec alpha). Les noms de couleur et les valeurs `rgb()` ne sont pas acceptés, même si le message d'erreur du champ mentionne `rgb()`.
{% endhint %}

### Rayon d'angle, densité, ombre et police

* **Rayon de courbure** : `None`, `Small`, `Medium` (par défaut), `Large` ou `Extra large`. Contrôle l'arrondi des cartes, boutons, champs de saisie et boîtes de dialogue dans toute l'application.
* **Densité** : `Compact`, `Comfortable` (par défaut) ou `Spacious`. Contrôle la hauteur des boutons, des champs de saisie et des lignes de tableau, ainsi que la taille de base du texte.
* **Ombre** : `None`, `Subtle`, `Default` ou `Strong`. Contrôle l'intensité des ombres des éléments en relief.
* **Police** : une courte liste de polices intégrées (Geist est la police par défaut de DocBits ; également Inter, Roboto, IBM Plex Sans, Source Sans 3, Nunito Sans, Manrope, Kanit, ou **System**, la police système du visiteur). Toutes les polices sont déjà intégrées ; il n'y a rien à téléverser.

### Options avancées

Pour un jeton de conception que les contrôles ci-dessus n'exposent pas directement (par exemple une hauteur de ligne de tableau précise), ajoutez une ligne sous **Options avancées** :

```
--table-row-h: 30px
```

Une surcharge par ligne, `--token: value`, 100 lignes au maximum, chaque valeur étant limitée à 64 caractères. Une ligne invalide (syntaxe incorrecte, jeton en double, jeton inconnu, jeton non personnalisable, valeur interdite ou trop longue, ou valeur ne correspondant pas à ce qu'attend le jeton) est signalée comme erreur sous la zone de saisie. **Tant qu'une ligne est invalide, le thème ne peut être ni enregistré ni exporté** : corrigez ou supprimez d'abord la ligne. Une App-Color modifiée peut néanmoins être enregistrée entre-temps.

<figure><img src="../../.gitbook/assets/appearance-overrides-error-20261207-fr.png" alt="Champ Remplacements avancés avec une ligne invalide, le message d'erreur et le bouton Enregistrer désactivé"><figcaption><p>Une ligne de remplacement invalide affiche une erreur et laisse Enregistrer désactivé.</p></figcaption></figure>

## Aperçu

Les modifications du thème mettent immédiatement à jour le panneau **Aperçu**, sans affecter ce que voient les autres. L'aperçu comporte ses propres onglets (Aperçu, Boutons, Formulaires, Surfaces, Indicateurs) pour vérifier le contraste et la lisibilité dans les parties de l'interface les plus sensibles à la couleur. Si une modification rend le thème invalide, l'aperçu continue d'afficher la dernière version valide.

La seule exception est l'**App-Color** : pendant que vous saisissez ou choisissez une couleur, DocBits l'applique en direct à l'application réelle dans votre propre session de navigateur (en-tête, boutons, onglets), et pas seulement à l'aperçu. Les autres utilisateurs ne voient rien tant que vous ne cliquez pas sur **Enregistrer**. Si vous quittez la page sans enregistrer, la couleur précédente est rétablie.

## Enregistrer et réinitialiser

* **Enregistrer** écrit l'App-Color et le thème pour toute l'organisation. Il est grisé tant que rien n'a changé. La partie thème n'est enregistrée que si elle est valide et si les thèmes d'organisation sont disponibles. Après un enregistrement réussi, tout le monde voit la modification après son prochain chargement de page.
* **Réinitialiser le thème** demande une confirmation (« Supprimer le thème d'organisation et revenir à l'apparence par défaut ? »), puis supprime le thème d'organisation enregistré et ramène tout le monde au thème DocBits par défaut. Cela ne modifie **pas** l'App-Color ; utilisez pour cela le bouton **Réinitialiser** de la carte **Couleur de l'application**. Une réinitialisation ne peut pas être annulée depuis la page : les couleurs doivent être saisies à nouveau ou réimportées.
* Un enregistrement ou une réinitialisation qui échoue affiche le problème au-dessus de l'éditeur et laisse la page en l'état.

<figure><img src="../../.gitbook/assets/appearance-reset-dialog-20261207-fr.png" alt="Boîte de dialogue de confirmation pour supprimer le thème d'organisation"><figcaption><p>La boîte de dialogue de confirmation Réinitialiser le thème. Annuler laisse le thème enregistré intact.</p></figcaption></figure>

Aucun contrôle de contraste n'est effectué avant l'enregistrement ; voir [Conseils](#conseils).

## Exporter et importer

* **Exporter** télécharge le thème actuellement affiché dans l'éditeur (enregistré ou non) sous forme de fichier `.json` portant le nom du thème. Le fichier ne contient que les couleurs que vous avez définies, ainsi que le rayon, la densité, la police et, s'ils ont été modifiés, l'ombre et les surcharges. Ce n'est **pas** une palette complète. Pour obtenir un fichier ou un état d'éditeur avec la palette complète, appliquez d'abord le modèle **DocBits Default**.
* **Importer du JSON** lit un fichier de thème `.json` et le charge dans l'éditeur. Il doit encore être vérifié et enregistré pour prendre effet. Un fichier invalide ou de plus de 32 Ko est rejeté avec une erreur et rien ne change. L'App-Color ne fait pas partie du fichier de thème.

L'export est un moyen pratique de sauvegarder un thème avant d'expérimenter ou de copier l'aspect d'une organisation vers une autre.

## Ce que voient les utilisateurs

Une fois enregistré, le thème s'applique à toute l'application, chaque page en mode clair comme sombre, pour chaque membre de l'organisation après son prochain chargement de page (pas instantanément pour les sessions déjà ouvertes). Les sous-organisations et les comptes fournisseurs héritent du thème de leur organisation parente. Une réinitialisation ramène tout le monde à l'aspect DocBits par défaut au prochain chargement de page, comme si aucun thème d'organisation n'avait jamais été défini.

## Conseils

* **Vérifiez le contraste dans les deux modes.** L'éditeur n'avertit pas des combinaisons à faible contraste (par exemple une couleur de marque claire avec du texte clair). Utilisez les onglets Lumière et Sombre de l'aperçu pour vérifier que le texte reste lisible avant d'enregistrer.
* **Ne touchez pas aux couleurs d'état sans raison.** Les couleurs d'erreur, de succès, d'avertissement et d'information gardent leur signification dans toute l'application ; les modifier peut faire passer une erreur pour un succès au premier coup d'œil.
* **Partez d'une palette complète.** Appliquez le modèle **DocBits Default** pour disposer d'une valeur à modifier pour chaque couleur de base, au lieu de deviner quelles couleurs existent.
* **Un changement de thème affecte tous les utilisateurs de l'organisation à leur prochain chargement de page.** Il n'existe pas d'aperçu pour un sous-ensemble d'utilisateurs ; testez vous-même le résultat en mode clair et sombre avant d'annoncer à l'équipe qu'il est prêt.
