---
description: Prise en charge des documents électroniques JP PINT dans DocBits
---

# 🇯🇵 JP PINT

{% hint style="info" %}
**Avant de vous appuyer sur ce format.** L’autofacturation est une variante de processus métier, et non un choix de langue. Vérifiez l’identifiant de personnalisation et la variante configurée. Aperçu du pays : [Japon](japan.md).
{% endhint %}

| Propriété | Valeur |
| --------- | ------ |
| **Pays / Région** | Japon |
| **Types de documents** | Facture |
| **Format** | XML UBL 2.1 |
| **Norme** | JP PINT (Peppol International Model for Japan) |

JP PINT est l'implémentation japonaise du modèle de facture Peppol International (PINT). Elle adapte la norme Peppol mondiale aux exigences commerciales japonaises, notamment la prise en charge du système de factures qualifiées (適格請求書) introduit par la révision de la loi sur la taxe de consommation.

## Autofacturation

DocBits dispose aussi d’une entrée **JP PINT Self-Billing** pour la variante d’autofacturation. Dans l’autofacturation, l’acheteur émet la facture au nom du fournisseur, comme le permet le droit fiscal japonais sous certaines conditions. Elle suit la même structure JP PINT, avec des rôles des parties inversés, et s’affiche dans DocBits comme une facture d’autofacturation. L’autofacturation est une variante de processus métier, et non un choix de langue : vérifiez l’identifiant de personnalisation dans votre fichier pour savoir quelle variante s’applique.

## Où le trouver

Ouvrez **Paramètres → Traitement des documents → Types de documents**, sélectionnez le type de document et ouvrez **E-Doc**. Vous y voyez les trois étapes que DocBits exécute pour ce format (Transformation, Chemins d’extraction, Aperçu). Voir [Documents électroniques et configuration EDI](../README.md).

## Ce que DocBits fournit

| Composant | Statut |
| --------- | ------ |
| Aperçu | ✅ Pris en charge |
| Extraction des champs | ✅ Pris en charge |
| Transformation | ✅ Pris en charge |

Ce sont les étapes que DocBits fournit pour ce format. Elles ne certifient ni une signature numérique ni l’acceptation par une autorité fiscale ou un réseau. Testez des fichiers représentatifs de vos propres partenaires commerciaux avant la mise en production.

## Aperçu par défaut

<figure><img src="../../../../../../.gitbook/assets/jp-pint-preview.png" alt="Aperçu d'une facture JP PINT dans DocBits"><figcaption><p>Aperçu DocBits par défaut d'une facture JP PINT du Japon</p></figcaption></figure>

## Voir aussi

* [Japon](japan.md)
* [Documents électroniques pris en charge](./)
* JP PINT Self-Billing
