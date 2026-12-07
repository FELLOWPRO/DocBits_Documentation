---
description: Prise en charge du document électronique FACTURX dans DocBits
---

# 🇫🇷 FACTURX

{% hint style="info" %}
**Avant de vous appuyer sur ce format.** Le marqueur XML 1p0 et Factur-X XMP Version 1.0 n’identifient pas une version de publication. Conservez le libellé générique lorsque la publication est inconnue. Aperçu du pays : [France](france.md).
{% endhint %}

| Propriété              | Valeur                   |
| ---------------------- | ------------------------ |
| **Pays / Région**      | France / Allemagne       |
| **Types de documents** | Facture, Avoir           |
| **Format**             | CII (intégré en PDF/A-3) |
| **Norme**              | Factur-X                 |
| **Basée sur**          | EN 16931                 |

Factur-X est le format hybride français de facture électronique, équivalent au ZUGFeRD allemand : un fichier PDF/A-3 avec les données de la facture intégrées sous forme de XML CII. Un Guideline ID CII harmonisé peut identifier une famille et un profil tout en partageant le même marqueur 1p0 entre plusieurs versions. Factur-X XMP Version 1.0 est un marqueur de schéma, et non une publication telle que 1.08 ou 1.09. Les métadonnées XMP de ZUGFeRD peuvent déclarer sa version. En l’absence de métadonnées faisant autorité, conservez le résultat de famille générique et confirmez le fichier d’origine avec l’émetteur.

## Versions

| Version | Description |
| --- | --- |
| Factur-X (générique) | À utiliser lorsque la publication ne peut pas être identifiée à partir du fichier. |
| Factur-X 1.0.05 / ZUGFeRD 2.1 | Publications équivalentes, parues en 2020. La première version publiée conjointement, qui établit l’interopérabilité entre les écosystèmes français et allemand de facturation électronique. Profils : Minimum, Basic WL, Basic, EN 16931, Extended. |
| Factur-X 1.0.07.2 / ZUGFeRD 2.3.2 | Publications équivalentes, parues en novembre 2024. Corrections et mises à jour des règles métier, validation Schematron améliorée et alignement sur la spécification CII D22B. |
| [Factur-X 1.09 / ZUGFeRD 2.5](facturx-1-09-zugferd-2-5.md) | Publications équivalentes. Dispose de sa propre page avec la liste des profils et des remarques de test. |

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

<figure><img src="../../../../../../.gitbook/assets/facturx-preview.png" alt="Aperçu d'une facture Factur-X dans DocBits"><figcaption><p>Aperçu DocBits par défaut d'une facture française Factur-X</p></figcaption></figure>

## Voir aussi

* [France](france.md)
* [Factur-X 1.09 / ZUGFeRD 2.5](facturx-1-09-zugferd-2-5.md)
* [Configuration de ZUGFeRD](../zugferd/)
* [Documents électroniques pris en charge](./)
