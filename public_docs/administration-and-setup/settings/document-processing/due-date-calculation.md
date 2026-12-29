# Calcul de la date d'échéance

<figure><img src="../../../.gitbook/assets/due-date-calculation-overview-20261207-fr.png" alt="Page de paramètres Calcul de la date d'échéance avec la carte Calcul de la date d'échéance des factures, la convention du week-end, le champ de code d'affectation AP et les deux cartes de remplacement"><figcaption><p>La page de paramètres Calcul de la date d'échéance</p></figcaption></figure>

La page **Calcul de la date d'échéance** (**Paramètres → Traitement des documents → Calcul de la date d'échéance**) détermine comment DocBits calcule la date d'échéance d'une facture, la date d'échéance de son escompte pour paiement anticipé (*Skonto*, une réduction de prix en cas de paiement anticipé) et le code d'affectation comptable (AP).

**Fonctionnement du calcul**

* DocBits calcule la **date d'échéance de la facture** à partir de la date de la facture et des conditions de paiement enregistrées pour le fournisseur rapproché dans vos données de référence fournisseurs. Les conditions de paiement ne sont pas lues sur la facture elle-même. Par exemple, si le fournisseur a la condition `N30` (net 30 jours), l'échéance tombe 30 jours après la date de la facture.
* La **date d'échéance de l'escompte** est calculée à partir de la date de la facture et de la condition d'escompte figurant sur la facture. Si la facture n'en indique aucune, DocBits se rabat sur la condition du fournisseur.
* Le **code d'affectation comptable (AP)** est repris d'un champ personnalisé de la fiche fournisseur (voir ci-dessous).
* Le calcul ne s'exécute qu'une fois qu'un fournisseur a été rapproché et lorsque la facture comporte une date de facture. Sans fournisseur rapproché ni date de facture, rien n'est calculé.
* Si l'un de ces champs contient déjà une valeur, un (re)calcul l'écrase.
* Le paramètre de week-end ci-dessous est appliqué en dernier, à la date d'échéance de la facture comme à celle de l'escompte.

La page se compose de la carte **Calcul de la date d'échéance des factures**, des deux cartes d'associations **Remise sur les remplacements de terme** et **Remplacement des conditions de paiement**, ainsi que d'une référence des formats pris en charge. Cliquez sur l'en-tête d'une colonne d'un tableau pour le trier. Chaque carte peut être repliée avec sa flèche.

{% hint style="info" %}
Tout ce qui figure sur cette page n'est pas enregistré avec le bouton **Enregistrer**. **Enregistrer** mémorise la convention de week-end et le champ du code d'affectation comptable. **Afficher les champs calculés** et les tableaux d'associations sont enregistrés immédiatement lorsque vous les utilisez.
{% endhint %}

## Calcul de la date d'échéance des factures

### Afficher les champs calculés

Activez **Afficher les champs calculés** pour que les champs de facture calculés (date d'échéance, date d'échéance de l'escompte, conditions de paiement et code d'affectation comptable) apparaissent dans les Paramètres des champs et comme variables dans la Recherche rapide et les modèles d'e-mail. Les types de documents personnalisés ne sont jamais affectés.

* **Par défaut :** désactivé.
* **Effet :** le commutateur est enregistré immédiatement, sans **Enregistrer**. Il ne contrôle que la visibilité. DocBits calcule les champs dans tous les cas ; le désactiver n'arrête donc pas le calcul.
* **Quand l'activer :** lorsque vous voulez afficher ces champs sur le document, les rechercher ou les utiliser dans des modèles d'e-mail.

### Gestion du week-end

Choisissez la **Convention du week-end** (section **Gestion du week-end**) pour déterminer comment une date d'échéance qui tombe un samedi ou un dimanche est ajustée. Cela s'applique **à la fois** à la date d'échéance de la facture et à celle de l'escompte. Par défaut : **Aucun**. Utilisez **Enregistrer** pour mémoriser le choix.

| Convention | Effet |
|------------|-------|
| **Aucun** (par défaut) | Conserver la date du calendrier (aucun ajustement). |
| **Suite** | Déplacer samedi/dimanche au lundi suivant. |
| **Précédant** | Déplacer samedi/dimanche au vendredi précédent. |
| **Plus proche** | Samedi → vendredi, dimanche → lundi. |
| **Modification : à suivre** | Lundi suivant, sauf s'il passe au mois suivant ; dans ce cas, le vendredi précédent. |

<figure><img src="../../../.gitbook/assets/due-date-weekend-convention-20261207-fr.png" alt="Liste de la convention du week-end avec les cinq options Aucun, Suite, Précédant, Plus proche et Modification : à suivre"><figcaption><p>Les options de la Convention du week-end</p></figcaption></figure>

Choisissez la convention qui correspond à votre cycle de paiement ou à vos contrats. Avancer une date (**Précédant**) revient à payer avant la date contractuelle, tandis que la reculer (**Suite**) peut revenir à payer après celle-ci et à manquer un délai d'escompte.

### Code d'affectation AP

Sélectionnez le **Champ de code d'affectation AP** (Custom Field 1 à 10, par défaut **Custom Field 2**). DocBits copie la valeur de ce champ personnalisé depuis la fiche du fournisseur rapproché, sans la modifier, dans le code d'affectation comptable de la facture. Le code peut ensuite servir à acheminer automatiquement les factures, par exemple vers différents approbateurs ou groupes de comptabilité fournisseurs. Utilisez **Enregistrer** pour mémoriser le choix.

Si vous modifiez le champ, assurez-vous que les données de référence fournisseurs contiennent la valeur d'acheminement dans ce champ ; sinon, le code reste vide ou reprend une mauvaise valeur.

## Remise sur les remplacements de terme

Utilisez **Remise sur les remplacements de terme** pour définir votre propre signification d'un code d'escompte. Saisissez le code d'escompte tel qu'il apparaît sur la facture, ou un préfixe de celui-ci (par exemple `143`). L'association définit le pourcentage et le nombre de jours pour l'entrée correspondante la plus longue, de sorte qu'une entrée pour le code complet l'emporte sur une entrée pour un préfixe plus court. Laissez **Pourcentage** ou **JOURS** vide pour conserver la lecture standard de cette partie (voir Formats pris en charge).

<figure><img src="../../../.gitbook/assets/due-date-discount-overwrites-20261207-fr.png" alt="Carte Remise sur les remplacements de terme avec un tableau de préfixes, pourcentages et jours"><figcaption><p>La carte Remise sur les remplacements de terme</p></figcaption></figure>

Cliquez sur **Ajouter une cartographie** pour ajouter une ligne avec ces champs :

| Champ | Règle |
|-------|-------|
| **Préfixe** | Obligatoire, 10 caractères au maximum. |
| **Pourcentage** | 0 à 100. |
| **JOURS** | 0 à 365. |

<figure><img src="../../../.gitbook/assets/due-date-add-discount-dialog-20261207-fr.png" alt="Boîte de dialogue Ajouter une remise Remplacer avec les champs Préfixe, Pourcentage et JOURS"><figcaption><p>La boîte de dialogue Ajouter une remise Remplacer</p></figcaption></figure>

Le tableau affiche les colonnes **Préfixe**, **Pourcentage**, **JOURS** et **Actions**. Un pourcentage ou un nombre de jours égal ou inférieur à 0 signifie qu'il n'y a pas d'escompte.

* **Ajouter :** l'ajout d'une association prend effet immédiatement.
* **Modifier :** il n'existe pas d'action de modification. Cliquez sur **Ajouter une cartographie** et saisissez de nouveau le même préfixe : la ligne existante est écrasée.
* **Supprimer :** ouvrez le menu de la ligne (⋮), choisissez **Supprimer**, puis confirmez.

<figure><img src="../../../.gitbook/assets/due-date-row-menu-delete-20261207-fr.png" alt="Menu de ligne d'une association d'escompte ne contenant que l'entrée Supprimer"><figcaption><p>Le menu de ligne ne contient que Supprimer</p></figcaption></figure>

Les associations s'appliquent uniquement à votre organisation.

## Remplacement des conditions de paiement

<figure><img src="../../../.gitbook/assets/due-date-payment-overwrites-20261207-fr.png" alt="Carte Remplacement des conditions de paiement avec un tableau de codes, types de terme, jours et descriptions"><figcaption><p>La carte Remplacement des conditions de paiement</p></figcaption></figure>

Utilisez **Remplacement des conditions de paiement** pour définir votre propre signification d'un code de conditions de paiement, par exemple un code propre à un fournisseur ou à votre ERP. DocBits contrôle d'abord ces associations, avant la lecture standard d'un code. Cliquez sur **Ajouter une cartographie** pour ajouter une ligne avec ces champs :

| Champ | Règle |
|-------|-------|
| **Code ERP** (colonne **Code**) | Obligatoire, 20 caractères au maximum, enregistré en majuscules. |
| **Type de terme** | Voir le tableau ci-dessous. Par défaut : Net (Standard). |
| **JOURS** | 0 à 365 (pour Day of Month : 1 à 31). |
| **Description** | 100 caractères au maximum. |

<figure><img src="../../../.gitbook/assets/due-date-add-payment-dialog-20261207-fr.png" alt="Boîte de dialogue Ajouter un mappage des conditions de paiement avec la liste Type de terme ouverte (Net, Receipt, DOM et EOM)"><figcaption><p>La boîte de dialogue Ajouter un mappage des conditions de paiement avec la liste Type de terme</p></figcaption></figure>

| Type de terme | Signification |
|---------------|---------------|
| **Net (Standard)** | Payable après le nombre de jours indiqué à compter de la date de la facture. |
| **Receipt (Immediate)** | Payable à la date de la facture. |
| **DOM (Day of Month)** | Payable à un jour fixe du mois (1 à 31). |
| **EOM (End of Month)** | Payable à la fin du mois plus le nombre de jours indiqué. |

* **Ajouter :** l'ajout d'une association prend effet immédiatement.
* **Modifier :** il n'existe pas d'action de modification. Cliquez sur **Ajouter une cartographie** et saisissez de nouveau le même code : la ligne existante est écrasée.
* **Supprimer :** ouvrez le menu de la ligne (⋮), choisissez **Supprimer**, puis confirmez.

## Formats pris en charge

DocBits reconnaît les codes de conditions de paiement et d'escompte suivants.

**Formats de conditions de paiement pris en charge**

| Format | Exemple | Signification |
|--------|---------|---------------|
| Infor M3 | `N90`, `N30`, `B28` | Net 90 / 30 / 28 jours |
| Infor M3 | `NET` | Payable à réception |
| Infor M3 | `M20` | Le 20 du mois (ce mois-ci si la date de la facture est antérieure au 20, sinon le mois suivant) |
| Infor M3 | `E15`, `EOM` | Fin de mois + 15 jours ; fin de mois |
| Infor ERP / SAP | `030`, `30` | Net 30 jours |
| Reversed | `14N`, `30N`, `15E` | Net 14 / 30 jours ; fin de mois + 15 jours |
| Codes texte | `REC`, `DUE`, `COD`, `CIA`, `ZRO`, `PRO`, `CIP`, `IC1`, `IRC` | Payable à réception |

Les valeurs de remplacement telles que `-`, `XXX`, `ZZZ`, `TBD` et `PND` sont ignorées.

**Format des conditions d'escompte**

Les chiffres qui précèdent les deux derniers constituent le pourcentage d'escompte ; les deux derniers chiffres sont le nombre de jours pour payer. Les préfixes spéciaux intégrés sont `5` = 0,5 %, `8` = 10 % et `9` = aucun escompte.

| Code | Signification |
|------|---------------|
| `210` | 2 % d'escompte si payé sous 10 jours |
| `314` | 3 % d'escompte si payé sous 14 jours |
| `510` | 0,5 % d'escompte si payé sous 10 jours |
| `545` | 0,5 % d'escompte si payé sous 45 jours |
| `0` | Aucun escompte |

**Guides associés** · [Traitement des documents](README.md)
