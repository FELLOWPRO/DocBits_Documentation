---
description: Prise en charge du document électronique INVOIC02 dans DocBits
---

# INVOIC02

{% hint style="info" %}
**Avant de vous appuyer sur ce format.** Les correspondances de facture, de commande, de réponse et d’expédition sont distinctes. Le traitement des fichiers ne fournit pas, à lui seul, de point d’accès Peppol ni de connexion aux partenaires commerciaux. Aperçu du pays : [International](international.md).
{% endhint %}

| Propriété              | Valeur                  |
| ---------------------- | ----------------------- |
| **Pays / Région**      | International           |
| **Types de documents** | Facture                 |
| **Format**             | EDIFACT                 |
| **Norme**              | UN/EDIFACT INVOIC D.02B |

INVOIC02 est un message de facture UN/EDIFACT basé sur la version D.02B du répertoire. EDIFACT (Electronic Data Interchange for Administration, Commerce and Transport) est une norme EDI très répandue dans la logistique, le commerce de détail et l'industrie. DocBits analyse la structure des segments EDIFACT et en extrait les champs d'en-tête, de lignes et de totaux.

## Où le trouver

Ouvrez **Paramètres → Traitement des documents → Types de documents**, sélectionnez le type de document et ouvrez **E-Doc**. Vous y voyez les trois étapes que DocBits exécute pour ce format (Transformation, Chemins d’extraction, Aperçu). Voir [Documents électroniques et configuration EDI](../README.md).

## Ce que DocBits fournit

| Composant             | Statut           |
| --------------------- | ---------------- |
| Aperçu                | ✅ Pris en charge |
| Extraction des champs | ✅ Pris en charge |
| Transformation        | ✅ Pris en charge |

Ce sont les étapes que DocBits fournit pour ce format. Elles ne certifient ni une signature numérique ni l’acceptation par une autorité fiscale ou un réseau. Testez des fichiers représentatifs de vos propres partenaires commerciaux avant la mise en production.

## Aperçu par défaut

<figure><img src="../../../../../../.gitbook/assets/invoic02-preview.png" alt="Aperçu d'une facture INVOIC02 dans DocBits"><figcaption><p>Aperçu DocBits par défaut d'une facture INVOIC02</p></figcaption></figure>

## Voir aussi

* [Documents électroniques pris en charge](./)
