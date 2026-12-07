---
description: Prise en charge des documents électroniques Finvoice (1.3, 2.0, 2.01 et 3.0) dans DocBits
---

# 🇫🇮 FINVOICE

{% hint style="info" %}
**Avant de vous appuyer sur ce format.** Vérifiez la version source avant de choisir une correspondance. Le libellé TEAPPSXML ne précise pas de version. Aperçu du pays : [Finlande](finland.md).
{% endhint %}

| Propriété              | Valeur                                       |
| ---------------------- | -------------------------------------------- |
| **Pays / Région**      | Finlande                                     |
| **Types de documents** | Facture, avoir (selon la version)            |
| **Format**             | XML (enveloppe SOAP jusqu’à la version 2.01) |
| **Norme**              | Finvoice 1.3, 2.0, 2.01, 3.0                 |

Finvoice est la norme finlandaise de facturation électronique. Elle définit un format XML structuré pour la facturation entre les banques finlandaises et leurs clients entreprises. DocBits prend en charge quatre versions. Elles partagent le même aperçu et les mêmes composants ; elles sont donc décrites sur cette page.

## Versions

| Version       | Description                                                                                                                                                                     | Types de documents | Format              |
| ------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------ | ------------------- |
| Finvoice 1.3  | Version antérieure. Elle utilise une enveloppe de message SOAP.                                                                                                                 | Facture            | XML (enveloppe SOAP) |
| Finvoice 2.0  | Meilleure prise en charge des conditions de paiement, des détails de livraison et de la déclaration de TVA de l’UE. Elle conserve le modèle de transport SOAP des réseaux bancaires finlandais. | Facture, avoir     | XML (enveloppe SOAP) |
| Finvoice 2.01 | Version de maintenance qui corrige des problèmes de schéma de la version 2.0 et ajoute les références de pièces jointes et les scénarios de facturation à l’initiative de l’acheteur. | Facture, avoir     | XML (enveloppe SOAP) |
| Finvoice 3.0  | Introduit un alignement sur la norme européenne EN 16931 tout en maintenant la rétrocompatibilité avec l’infrastructure bancaire finlandaise. Prend en charge la facturation nationale et transfrontalière. | Facture, avoir     | XML                 |

Vérifiez la version déclarée dans votre fichier avant de choisir une correspondance.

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

<figure><img src="../../../../../../.gitbook/assets/finland-finvoice-preview.png" alt="Aperçu d'une facture Finvoice dans DocBits"><figcaption><p>Aperçu DocBits par défaut d'une facture finlandaise Finvoice (identique pour toutes les versions)</p></figcaption></figure>

## Voir aussi

* [Finlande](finland.md)
* [Documents électroniques pris en charge](./)
