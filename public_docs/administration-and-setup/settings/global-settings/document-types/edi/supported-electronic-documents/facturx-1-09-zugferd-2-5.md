---
description: Prise en charge du document électronique FACTURX 1.09 - ZUGFERD 2.5 dans DocBits
---

# 🇫🇷 FACTURX 1.09 - ZUGFERD 2.5

{% hint style="info" %}
**Avant de vous appuyer sur ce format.** Le marqueur XML 1p0 et Factur-X XMP Version 1.0 n’identifient pas une version de publication. Conservez le libellé générique lorsque la publication est inconnue. Aperçu du pays : [France](france.md).
{% endhint %}

| Propriété | Valeur |
|----------|-------|
| **Pays / Région** | France / Allemagne |
| **Types de documents** | Facture, Avoir (vérifier la correspondance effective) |
| **Format** | XML CII incorporé dans un PDF/A-3 |
| **Norme** | Factur-X 1.09 / ZUGFeRD 2.5 |
| **Basée sur** | EN 16931 |

ZUGFeRD 2.5 et Factur-X 1.09 sont des publications équivalentes. Le format hybride incorpore du XML CII D22B dans un PDF/A-3 ; UBL n’est pas sa syntaxe XML. Consultez la [référence de publication FeRD](https://www.ferd-net.de/publikationen-produkte/publikationen/detailseite/zugferd-25-english).

Le standard définit les profils MINIMUM, BASIC WL, BASIC, EN16931 et EXTENDED. Un nom de profil dans le catalogue ne prouve ni sa détection automatique ni une couverture complète des champs. MINIMUM et BASIC WL peuvent omettre des informations de lignes nécessaires à votre intégration.

Une [publication ultérieure Factur-X 1.09.2 / ZUGFeRD 2.5.2](https://fnfe-mpe.org/factur-x/factur-x_en/) existe et doit être identifiée séparément ; le seul identifiant de famille `1p0` ne suffit pas.

## Où le trouver

Ouvrez **Paramètres → Traitement des documents → Types de documents**, sélectionnez le type de document et ouvrez **E-Doc**. Vous y voyez les trois étapes que DocBits exécute pour ce format (Transformation, Chemins d’extraction, Aperçu). Voir [Documents électroniques et configuration EDI](../README.md).

## Ce que DocBits fournit

DocBits dispose d’une configuration pour `FACTURX 1.09 - ZUGFERD 2.5` pour les factures :

| Composant | Configuration |
|-----------|---------------|
| Aperçu | `PREVIEW` (XSLT) |
| Extraction des champs | `EXTRACTION_PATHS` (JSON) |
| Transformation | `TRANSFORMATION` (XSLT) |

Ces entrées confirment une configuration disponible, pas le traitement réussi de chaque fichier ou profil. Vérifiez la source par défaut ou personnalisée et la version active dans votre organisation. La rétrocompatibilité du standard ne garantit pas des résultats d’extraction ou de transformation inchangés. Testez séparément des factures et avoirs représentatifs, les champs nécessaires et l’export ERP ; la validation légale et les exigences du réseau de transmission nécessitent leur propre recette.

## Voir aussi

- [ZUGFeRD 2.5](zugferd-2-5.md)
- [Configuration de ZUGFeRD](../zugferd/configuration.md)
- [Mappage des champs ZUGFeRD](../zugferd/)
- [Documents électroniques pris en charge](./)
