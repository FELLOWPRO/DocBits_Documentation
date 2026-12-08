# Calcul de la date d'échéance

<figure><img src="../../../.gitbook/assets/core6846-due-date-calculation-fr.png" alt="Paramètres du calcul de la date d'échéance"><figcaption><p>Paramètres du calcul de la date d'échéance</p></figcaption></figure>

La page **Calcul de la date d'échéance** (**Paramètres → Traitement des documents → Calcul de la date d'échéance**) détermine comment DocBits calcule la date d'échéance d'une facture, la date d'échéance de son escompte pour paiement anticipé (*Skonto*, une réduction de prix en cas de paiement anticipé) et le code d'affectation comptable (AP).

**Fonctionnement du calcul**

* DocBits calcule la **date d'échéance de la facture** à partir de la date de la facture et des conditions de paiement enregistrées pour le fournisseur rapproché dans vos données de référence fournisseurs. Les conditions de paiement ne sont pas lues sur la facture elle-même. Par exemple, si le fournisseur a la condition `N30` (net 30 jours), l'échéance tombe 30 jours après la date de la facture.
* La **date d'échéance de l'escompte** est calculée à partir de la date de la facture et de la condition d'escompte figurant sur la facture. Si la facture n'en indique aucune, DocBits se rabat sur la condition du fournisseur.
* Le **code d'affectation comptable (AP)** est repris d'un champ personnalisé de la fiche fournisseur (voir ci-dessous).
* Le calcul ne s'exécute qu'une fois qu'un fournisseur a été rapproché et lorsque la facture comporte une date de facture. Sans fournisseur rapproché ni date de facture, rien n'est calculé.
* Si l'un de ces champs contient déjà une valeur, un (re)calcul l'écrase.
* Le paramètre de week-end ci-dessous est appliqué en dernier, à la date d'échéance de la facture comme à celle de l'escompte.

La page se compose de la carte **Invoice Due Date Calculation**, des deux cartes d'associations **Remplacements des conditions d'escompte** et **Remplacements des conditions de paiement**, ainsi que d'une référence des formats pris en charge. Cliquez sur l'en-tête d'une colonne d'un tableau pour le trier. Chaque carte peut être repliée avec sa flèche.

{% hint style="info" %}
Tout ce qui figure sur cette page n'est pas enregistré avec le bouton **Enregistrer**. **Enregistrer** mémorise la convention de week-end et le champ du code d'affectation comptable. **Afficher les champs calculés** et les tableaux d'associations sont enregistrés immédiatement lorsque vous les utilisez.
{% endhint %}

## Calcul de la date d'échéance de la facture

### Afficher les champs calculés

Activez **Afficher les champs calculés** pour que les champs de facture calculés (date d'échéance, date d'échéance de l'escompte, conditions de paiement et code d'affectation comptable) apparaissent dans les Paramètres des champs et comme variables dans la Recherche rapide et les modèles d'e-mail. Les types de documents personnalisés ne sont jamais affectés.

* **Par défaut :** désactivé.
* **Effet :** le commutateur est enregistré immédiatement, sans **Enregistrer**. Il ne contrôle que la visibilité. DocBits calcule les champs dans tous les cas ; le désactiver n'arrête donc pas le calcul.
* **Quand l'activer :** lorsque vous voulez afficher ces champs sur le document, les rechercher ou les utiliser dans des modèles d'e-mail.

### Gestion des week-ends

Choisissez la **Gestion des week-ends** pour déterminer comment une date d'échéance qui tombe un samedi ou un dimanche est ajustée. Cela s'applique **à la fois** à la date d'échéance de la facture et à celle de l'escompte. Par défaut : **Aucune**. Utilisez **Enregistrer** pour mémoriser le choix.

| Convention | Effet |
|------------|-------|
| **Aucune** (par défaut) | Conserver la date du calendrier (aucun ajustement). |
| **Suivante** | Déplacer samedi/dimanche au lundi suivant. |
| **Précédente** | Déplacer samedi/dimanche au vendredi précédent. |
| **La plus proche** | Samedi → vendredi, dimanche → lundi. |
| **Suivante modifiée** | Lundi suivant, sauf s'il passe au mois suivant ; dans ce cas, le vendredi précédent. |

Choisissez la convention qui correspond à votre cycle de paiement ou à vos contrats. Avancer une date (**Précédente**) revient à payer avant la date contractuelle, tandis que la reculer (**Suivante**) peut revenir à payer après celle-ci et à manquer un délai d'escompte.

### Code d'affectation comptable (AP)

Sélectionnez le **champ du code d'affectation comptable** (Custom Field 1 à 10, par défaut **Custom Field 2**). DocBits copie la valeur de ce champ personnalisé depuis la fiche du fournisseur rapproché, sans la modifier, dans le code d'affectation comptable de la facture. Le code peut ensuite servir à acheminer automatiquement les factures, par exemple vers différents approbateurs ou groupes de comptabilité fournisseurs. Utilisez **Enregistrer** pour mémoriser le choix.

Si vous modifiez le champ, assurez-vous que les données de référence fournisseurs contiennent la valeur d'acheminement dans ce champ ; sinon, le code reste vide ou reprend une mauvaise valeur.

## Remplacements des conditions d'escompte

Utilisez les **Remplacements des conditions d'escompte** pour définir votre propre signification d'un code d'escompte. Saisissez le code d'escompte complet tel qu'il apparaît sur la facture (par exemple `143`). L'association définit le pourcentage et le nombre de jours pour ce code précis. Laissez **Pourcentage** ou **Jours** vide pour conserver la lecture standard de cette partie (voir Formats pris en charge).

Cliquez sur **Ajouter une association** pour ajouter une ligne avec ces champs :

| Champ | Règle |
|-------|-------|
| **Préfixe** | Obligatoire, 10 caractères au maximum. |
| **Pourcentage** | 0 à 100. |
| **Jours** | 0 à 365. |

Le tableau affiche les colonnes **Préfixe**, **Pourcentage**, **Jours** et **Actions**. Un pourcentage ou un nombre de jours égal ou inférieur à 0 signifie qu'il n'y a pas d'escompte.

* **Ajouter :** l'ajout d'une association prend effet immédiatement.
* **Modifier :** il n'existe pas d'action de modification. Cliquez sur **Ajouter une association** et saisissez de nouveau le même préfixe : la ligne existante est écrasée.
* **Supprimer :** ouvrez le menu de la ligne (⋮), choisissez **Supprimer**, puis confirmez.

Les associations s'appliquent uniquement à votre organisation.

## Remplacements des conditions de paiement

<figure><img src="../../../.gitbook/assets/core6846-payment-term-overwrites-fr.png" alt="Remplacements des conditions de paiement"><figcaption><p>Remplacements des conditions de paiement</p></figcaption></figure>

Utilisez les **Remplacements des conditions de paiement** pour définir votre propre signification d'un code de conditions de paiement, par exemple un code propre à un fournisseur ou à votre ERP. DocBits contrôle d'abord ces associations, avant la lecture standard d'un code. Cliquez sur **Ajouter une association** pour ajouter une ligne avec ces champs :

| Champ | Règle |
|-------|-------|
| **ERP Code** (colonne **Code**) | Obligatoire, 20 caractères au maximum, enregistré en majuscules. |
| **Type de délai** | Voir le tableau ci-dessous. Par défaut : Net (Standard). |
| **Jours** | 0 à 365 (pour Day of Month : 1 à 31). |
| **Description** | 100 caractères au maximum. |

| Type de délai | Signification |
|---------------|---------------|
| **Net (Standard)** | Payable le nombre de jours indiqué après la date de la facture. |
| **Receipt (Immediate)** | Payable à la date de la facture. |
| **DOM (Day of Month)** | Payable à un jour fixe du mois (1 à 31). |
| **EOM (End of Month)** | Payable à la fin du mois plus le nombre de jours indiqué. |

* **Ajouter :** l'ajout d'une association prend effet immédiatement.
* **Modifier :** il n'existe pas d'action de modification. Cliquez sur **Ajouter une association** et saisissez de nouveau le même code : la ligne existante est écrasée.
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
