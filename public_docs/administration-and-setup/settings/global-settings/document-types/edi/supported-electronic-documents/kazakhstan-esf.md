---
description: Prise en charge des documents électroniques KAZAKHSTAN ESF dans DocBits
---

# 🇰🇿 KAZAKHSTAN ESF

{% hint style="info" %}
**Avant de vous appuyer sur ce format.** Le libellé ne précise pas de version. Confirmez le schéma XML réel et ne déduisez pas la transmission à la plateforme fiscale de la prise en charge de l’extraction. Aperçu du pays : [Kazakhstan](kazakhstan.md).
{% endhint %}

| Propriété | Valeur |
| --------- | ------ |
| **Pays / Région** | Kazakhstan |
| **Types de documents** | Facture |
| **Format** | XML |
| **Norme** | ESF (Электронные счета-фактуры / Facture électronique) |

Kazakhstan ESF (Электронные счета-фактуры) est le système de facturation électronique exploité par le Comité des recettes de l'État. Toutes les entreprises assujetties à la TVA doivent émettre leurs factures électroniques via le système d'information ESF. Les documents comportent l'identification fiscale BIN/IIN, les calculs de TVA et sont signés numériquement.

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

<figure><img src="../../../../../../.gitbook/assets/kazakhstan-esf-preview.png" alt="Aperçu d'une facture Kazakhstan ESF dans DocBits"><figcaption><p>Aperçu DocBits par défaut d'une facture Kazakhstan ESF</p></figcaption></figure>

## Voir aussi

* [Documents électroniques pris en charge](./)
