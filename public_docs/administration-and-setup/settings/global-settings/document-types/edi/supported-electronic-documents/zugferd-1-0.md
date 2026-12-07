---
description: Prise en charge du document électronique ZUGFeRD 1.0 (Basic, Comfort, Extended) dans DocBits
---

# 🇩🇪 ZUGFERD 1.0

{% hint style="info" %}
Consultez le guide du pays pour connaître les limites de version, la configuration effectivement utilisée et la vidéo explicative du pays : [Allemagne](germany.md). La syntaxe, la version de publication et le profil sont des choix distincts ; une entrée du catalogue ne prouve pas à elle seule que chaque fichier ou profil est traité.
{% endhint %}

| Propriété | Valeur |
| --- | --- |
| **Pays / Région** | Allemagne |
| **Types de documents** | Facture, avoir |
| **Format** | CII (intégré dans un PDF/A-3) |
| **Norme** | ZUGFeRD 1.0 |
| **Profils** | Basic, Comfort, Extended |
| **Basé sur** | Spécification ZUGFeRD 1.0 |

ZUGFeRD 1.0 était la norme allemande originelle de facture hybride, publiée en 2014. Elle intègre un fichier XML CII (ZUGFeRD-invoice.xml) dans un document PDF/A-3. Cette version est antérieure à la norme européenne EN 16931 et utilise son propre système de profils. DocBits utilise une seule configuration ZUGFeRD 1.0 pour les trois profils.

## Profils

| Profil | Ce qu’il ajoute |
| --- | --- |
| Basic | Données essentielles de la facture : numéro de facture, date, vendeur et acheteur, lignes et totaux de taxe. |
| Comfort | Complète Basic par des champs supplémentaires tels que les conditions de paiement, les informations de livraison et des ventilations de taxe détaillées. |
| Extended | Le profil le plus complet ; ajoute des extensions sectorielles à Basic et Comfort. |

Plus le profil est complet, plus DocBits peut remplir de champs automatiquement. Les champs qu’un profil ne contient pas restent vides et doivent être complétés manuellement ou par des règles.

## Configuration

DocBits fournit des entrées Preview, Field Extraction et Transformation pour ZUGFeRD 1.0 sous **Paramètres → Traitement des documents → Types de documents → Facture → E-Doc**. Voir [Configuration ZUGFeRD](../zugferd/configuration.md) pour savoir comment les consulter ou les modifier. Ces entrées confirment la configuration disponible, et non le traitement réussi de chaque fichier. Testez des factures et des avoirs représentatifs, les champs obligatoires et l’export ERP avant toute utilisation en production.

## Voir aussi

* [Correspondance des champs ZUGFeRD 1.0](../zugferd/README.md)
* [Configuration ZUGFeRD](../zugferd/configuration.md)
* [Documents électroniques pris en charge](./)
