# Calcul de la date d'échéance

<figure><img src="../../../.gitbook/assets/core6846-due-date-calculation-fr.png" alt="Paramètres du calcul de la date d'échéance"><figcaption><p>Paramètres du calcul de la date d'échéance</p></figcaption></figure>

La page **Calcul de la date d'échéance** (**Paramètres → Traitement des documents → Calcul de la date d'échéance**) contrôle la manière dont DocBits calcule les dates d'échéance des factures, les dates d'échéance d'escompte (Skonto) et les conditions de paiement à partir des codes de conditions de paiement trouvés sur les factures. Par exemple, le code `N30` signifie net 30 jours ; le paramètre de week-end ci-dessous détermine alors ce qui se passe si la date obtenue tombe un samedi ou un dimanche. La date d'échéance d'escompte suit la même logique à partir des conditions d'escompte (un escompte, ou *Skonto*, est une réduction de prix pour paiement anticipé).

La carte **Invoice Due Date Calculation** regroupe les paramètres généraux. Utilisez **Enregistrer** dans son en-tête pour enregistrer vos modifications. Plus bas se trouvent les tableaux des conditions d’escompte et de paiement ainsi qu’une référence des formats pris en charge.

## Afficher les champs calculés

Activez **Afficher les champs calculés** pour que les champs de facture calculés automatiquement — date d'échéance, date d'échéance d'escompte, conditions de paiement et code d'affectation comptable (AP) — apparaissent dans les Paramètres des champs et comme variables dans la Recherche rapide et les modèles d'e-mail. Les types de documents personnalisés ne sont jamais affectés.

## Calcul de la date d'échéance de la facture

### Gestion des week-ends

Choisissez la **Gestion des week-ends** pour contrôler comment une date d’échéance qui tombe un samedi ou un dimanche est ajustée. Cela s’applique **à la fois** à la date d’échéance de la facture et à celle de l’escompte (Skonto).

| Convention | Effet |
|------------|-------|
| **Aucune** | Conserver la date du calendrier (aucun ajustement). |
| **Suivante** | Déplacer samedi/dimanche au lundi suivant. |
| **Précédente** | Déplacer samedi/dimanche au vendredi précédent. |
| **La plus proche** | Samedi → vendredi, dimanche → lundi. |
| **Suivante modifiée** | Lundi suivant, sauf s'il passe au mois suivant ; dans ce cas, le vendredi précédent. |

### Code d'affectation comptable (AP)

Sélectionnez le **champ du code d'affectation comptable** pour renseigner le code d'affectation comptable (AP) de la facture à partir des conditions de paiement du fournisseur. Le code peut ensuite servir à acheminer automatiquement les factures, par exemple vers différents approbateurs ou groupes de comptabilité fournisseurs, selon les conditions de paiement.

## Remplacements des conditions d'escompte

Utilisez les **Remplacements des conditions d’escompte** pour définir votre propre signification d'un code d'escompte. Un **préfixe** est le début du code tel qu'il apparaît sur la facture. L'association attribue à ce préfixe un pourcentage d'escompte et un nombre de jours, à la place de la lecture standard du code (voir Formats pris en charge). Cliquez sur **Ajouter une association** pour ajouter une ligne avec **Préfixe**, **Pourcentage** et **Jours**. Pour modifier ou supprimer une association existante, ouvrez le menu (⋮) en fin de ligne et choisissez **Modifier** ou **Supprimer**.

## Remplacements des conditions de paiement

<figure><img src="../../../.gitbook/assets/core6846-payment-term-overwrites-fr.png" alt="Remplacements des conditions de paiement"><figcaption><p>Remplacements des conditions de paiement</p></figcaption></figure>

Utilisez les **Remplacements des conditions de paiement** pour définir votre propre signification d'un code de conditions de paiement, par exemple un code propre à un fournisseur. Une ligne attribue au code un type de délai, un nombre de jours et une description. Cliquez sur **Ajouter une association** pour ajouter une ligne avec **Code**, **Type de délai**, **Jours** et **Description**, puis utilisez le menu (⋮) en fin de ligne pour modifier ou supprimer une association.

## Formats pris en charge

<figure><img src="../../../.gitbook/assets/core6846-supported-formats-fr.png" alt="Formats de conditions de paiement et d'escompte pris en charge"><figcaption><p>Formats de conditions de paiement et d'escompte pris en charge</p></figcaption></figure>

DocBits reconnaît les codes de conditions de paiement et d'escompte suivants.

**Formats de conditions de paiement pris en charge**

| Format | Exemple | Signification |
|--------|---------|---------------|
| Infor M3 | `N90`, `N30` | Net 90 / 30 jours |
| Infor M3 | `NET` | Payable à réception |
| Infor M3 | `M20` | Le 20 du mois suivant |
| Infor M3 | `E15` | Fin de mois + 15 jours |
| Infor LN | `030`, `30` | Net 30 jours |
| Reversed | `14N`, `30N` | Net 14 / 30 jours |
| Codes texte | `REC`, `DUE`, `COD` | Payable à réception |

**Format des conditions d'escompte** : les conditions d'escompte codent les escomptes pour paiement anticipé sous forme de codes à 3 chiffres : le premier chiffre est le pourcentage d'escompte, les deux derniers sont le nombre de jours pour payer.

| Code | Signification |
|------|---------------|
| `210` | 2 % d'escompte si payé sous 10 jours |
| `130` | 1 % d'escompte si payé sous 30 jours |
| `545` | 5 % d'escompte si payé sous 45 jours |
| `0` | Aucun escompte |
