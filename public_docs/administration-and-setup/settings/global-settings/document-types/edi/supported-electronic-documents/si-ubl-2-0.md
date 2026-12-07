---
description: Prise en charge des documents électroniques SI-UBL 2.0 dans DocBits
---

# 🇳🇱 SI-UBL 2.0

Utilisez cette page lorsque des fournisseurs néerlandais envoient des factures SI-UBL 2.0. DocBits lit le XML UBL et l’utilise pour l’aperçu et les champs de la facture.

{% hint style="info" %}
Un fichier UBL n’est pas automatiquement du SI-UBL 2.0. DocBits reconnaît la norme néerlandaise à son identifiant de personnalisation ; vérifiez donc cet identifiant dans le fichier ainsi que le mappage national correspondant.
{% endhint %}

| Propriété | Valeur |
| --------- | ------ |
| **Pays / Région** | Pays-Bas |
| **Types de documents** | Facture, Note de crédit |
| **Format** | XML UBL 2.1 |
| **Norme** | SI-UBL 2.0 (Standaard Invoice - UBL) |

SI-UBL 2.0 est la norme néerlandaise de facturation électronique fondée sur OASIS UBL 2.1. Elle est maintenue par le NLCIUS (Netherlands Core Invoice Usage Specification) et s'aligne sur EN 16931. SI-UBL est largement utilisée dans les transactions B2G et B2B néerlandaises, notamment via le réseau Peppol.

## Comment DocBits la traite

DocBits dispose d’une entrée de format dédiée pour cette norme (libellé exact : `SI-UBL 2.0`). Pour les factures, la classification, la transformation, l’aperçu et les chemins d’extraction sont disponibles. Le [Guide Pays-Bas](netherlands.md) répertorie les composants de configuration exacts. Vous pouvez vérifier ou remplacer le mappage sous **Paramètres → Traitement des documents → Types de documents → E-Doc** ; les paramètres de votre organisation prévalent sur les valeurs par défaut.

## Limites

* Avoirs : la liste des règles ne contient pas d’entrée d’avoir distincte pour ce format. Une transformation peut classer un avoir via le mappage de facture ; testez donc un avoir représentatif avant de vous y fier.

## Aperçu par défaut

<figure><img src="../../../../../../.gitbook/assets/si-ubl-2-0-preview.png" alt="Aperçu d'une facture SI-UBL 2.0 dans DocBits"><figcaption><p>Aperçu DocBits par défaut d'une facture SI-UBL 2.0 des Pays-Bas</p></figcaption></figure>

## Voir aussi

* [Documents électroniques pris en charge](./)
* [Guide Pays-Bas](netherlands.md)
