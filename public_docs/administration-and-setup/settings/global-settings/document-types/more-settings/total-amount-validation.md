# Validation du montant total

La **Validation du montant total** (**Total Amount Validation**) détermine avec quelle rigueur DocBits compare le montant total **calculé** d'un document avec le montant total **extrait**. Si les deux diffèrent de plus que ce qui est autorisé, le champ est marqué en rouge sur l'écran de validation. Utilisez ce paramètre pour accepter de petites différences d'arrondi ou pour exiger une correspondance exacte.

Le paramètre s'applique à un type de document à la fois. La carte n'est affichée que pour ces types de documents : **Facture**, **Confirmation de commande**, **Note de crédit** et **Commandes clients**.

## Ouvrir le paramètre

1. Ouvrez **Paramètres → Traitement des documents → Types de documents**.
2. Sur la carte du type de document, sélectionnez l'icône d'engrenage (**Plus de Paramètres**).
3. Déployez **Total Amount Validation**. Son sous-titre indique *Check of the calculated against the extracted total amount* (contrôle du montant total calculé par rapport au montant total extrait).

## L'interrupteur de tolérance

La carte comporte un seul interrupteur, **Allow a tolerance for the total amount** (autoriser une tolérance pour le montant total). Il a trois états :

| État | Effet |
| --- | --- |
| Jamais enregistré pour ce type de document | La carte affiche une note indiquant que la tolérance d'arrondi par défaut de l'organisation s'applique. C'est l'état d'un type de document avant que quelqu'un ait utilisé l'interrupteur. |
| **Désactivé** (enregistré) | Chaque différence entre le total calculé et le total extrait marque le champ en rouge, même une différence de 0,01. |
| **Activé** | Les différences jusqu'au maximum que vous définissez sont acceptées. |

Pour exiger une correspondance exacte sur un type de document qui n'a jamais été enregistré, activez la tolérance puis désactivez-la à nouveau.

Lorsque l'interrupteur est activé, deux champs apparaissent :

| Champ | Signification |
| --- | --- |
| **Max. difference** | La différence maximale acceptée. Saisissez un nombre supérieur ou égal à 0. La valeur par défaut est **0,1**. |
| Unité | **Value** pour un montant absolu, ou **%** pour un pourcentage du total calculé. Un pourcentage doit être compris entre 0 et 100. |

Chaque modification est enregistrée dès que vous la faites, avec le message *Saved Successfully!*.

{% hint style="info" %}
Une tolérance rend le contrôle plus indulgent. Gardez-la aussi petite que votre processus le permet, car une tolérance plus grande laisse passer inaperçues de vraies erreurs d'extraction dans le total.
{% endhint %}

## Pages associées

* [Plus de paramètres](README.md)
* [Règles de validation personnalisées](../custom-validation-rules.md)
