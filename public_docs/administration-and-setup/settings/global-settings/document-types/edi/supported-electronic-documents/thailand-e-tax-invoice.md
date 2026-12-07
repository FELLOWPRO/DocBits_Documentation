---
description: Prise en charge du document électronique THAILAND E-TAX INVOICE dans DocBits
---

# 🇹🇭 THAILAND E-TAX INVOICE

Utilisez cette page lorsque des fournisseurs thaïlandais envoient des factures e-Tax. DocBits lit le XML structuré, qui peut aussi être intégré dans un fichier PDF/A-3, et l’utilise pour l’aperçu et les champs de la facture.

{% hint style="info" %}
DocBits lit les données XML. La vérification de la signature numérique et la transmission à l’administration fiscale (Revenue Department) ne font pas partie de la lecture du fichier et exigent des contrôles distincts. Conservez le XML d’origine ou le PDF avec son XML intégré.
{% endhint %}

| Propriété | Valeur |
| --- | --- |
| **Pays / Région** | Thaïlande |
| **Types de documents** | Facture fiscale, reçu |
| **Format** | XML (intégré dans un PDF/A-3) |
| **Norme** | e-Tax Invoice & e-Receipt (Revenue Department) |

Thailand e-Tax Invoice est la norme de facture fiscale et de reçu électroniques régie par le Revenue Department. Elle utilise un format hybride proche de ZUGFeRD, qui intègre des données XML structurées dans un document PDF/A-3. Le système exige une signature numérique au moyen d’un certificat délivré par une autorité de certification thaïlandaise.

## Comment DocBits le traite

DocBits dispose d’une entrée de format dédiée pour cette norme (libellé exact : `THAILAND E-TAX INVOICE`). Pour les factures, la classification, la transformation, l’aperçu et les chemins d’extraction sont disponibles. Le [guide Thaïlande](thailand.md) répertorie les composants de configuration exacts. Vous pouvez vérifier ou remplacer la correspondance sous **Paramètres → Traitement des documents → Types de documents → E-Doc** ; les paramètres de votre organisation priment sur les valeurs par défaut.

## Limites

* Avoirs : la liste de règles ne comporte pas d’entrée d’avoir distincte pour ce format. Une transformation peut classer un avoir au moyen de la correspondance Facture ; testez donc un avoir représentatif avant de vous y fier.

## Aperçu par défaut

<figure><img src="../../../../../../.gitbook/assets/thailand-e-tax-invoice-preview.png" alt="Aperçu d'une facture Thailand e-Tax Invoice dans DocBits"><figcaption><p>Aperçu DocBits par défaut pour une facture Thailand e-Tax Invoice</p></figcaption></figure>

## Voir aussi

* [Documents électroniques pris en charge](./)
* [Guide Thaïlande](thailand.md)
