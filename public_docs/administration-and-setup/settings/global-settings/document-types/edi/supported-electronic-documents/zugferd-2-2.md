---
description: Prise en charge du document électronique ZUGFERD 2.2 dans DocBits
---

# 🇩🇪 ZUGFERD 2.2

{% hint style="info" %}
Consultez le guide du pays pour connaître les limites de version, la configuration effectivement utilisée et la vidéo explicative du pays : [Allemagne](germany.md). La syntaxe, la version de publication et le profil sont des choix distincts ; une entrée du catalogue ne prouve pas à elle seule que chaque fichier ou profil est traité.
{% endhint %}

| Propriété | Valeur |
| --- | --- |
| **Pays / Région** | Allemagne |
| **Types de documents** | Facture, avoir |
| **Format** | CII (intégré dans un PDF/A-3) |
| **Norme** | ZUGFeRD 2.2 |
| **Basé sur** | EN 16931 |

ZUGFeRD 2.2, publié en 2022, s’aligne sur la norme européenne EN 16931 et équivaut à Factur-X 1.0.06. Il utilise la syntaxe XML CII D16B et prend en charge cinq profils de conformité : Minimum, Basic WL, Basic, EN 16931 (Comfort) et Extended.

## Configuration

DocBits fournit des entrées Preview, Field Extraction et Transformation pour ZUGFeRD 2.2 sous **Paramètres → Traitement des documents → Types de documents → Facture → E-Doc**. Voir [Configuration ZUGFeRD](../zugferd/configuration.md) pour savoir comment les consulter ou les modifier. Ces entrées confirment la configuration disponible, et non le traitement réussi de chaque fichier ou profil. Testez des factures et des avoirs représentatifs, les champs obligatoires et l’export ERP avant toute utilisation en production.

## Voir aussi

* [Correspondance des champs ZUGFeRD 2.2](../zugferd/README.md)
* [Configuration ZUGFeRD](../zugferd/configuration.md)
* [Documents électroniques pris en charge](./)
