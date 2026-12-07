---
description: Prise en charge du document électronique UAE VAT INVOICE dans DocBits
---

# 🇦🇪 UAE VAT INVOICE

Utilisez cette page lorsque des fournisseurs des Émirats arabes unis envoient des factures de TVA structurées. DocBits lit le XML et l’utilise pour l’aperçu et les champs de la facture.

{% hint style="info" %}
Une correspondance de facture de TVA ne signifie pas que chaque version Peppol ou PINT des Émirats est prise en charge. Confirmez la charge utile auprès de votre fournisseur ; les intégrations de transmission sont distinctes.
{% endhint %}

| Propriété | Valeur |
| --- | --- |
| **Pays / Région** | Émirats arabes unis |
| **Types de documents** | Facture fiscale, facture fiscale simplifiée |
| **Format** | XML |
| **Norme** | FTA VAT Invoice (Federal Tax Authority) |

UAE VAT Invoice est le format de facture aligné sur les exigences de la Federal Tax Authority (FTA). DocBits traite les factures de TVA structurées qui suivent les règles de TVA de la FTA, notamment l’identification par le TRN (Tax Registration Number) et le calcul de la TVA (par exemple au taux normal de 5 %).

## Comment DocBits le traite

DocBits dispose d’une entrée de format dédiée pour cette norme (libellé exact : `UAE VAT INVOICE`). Pour les factures, la classification, la transformation, l’aperçu et les chemins d’extraction sont disponibles. Le [guide Émirats arabes unis](united-arab-emirates.md) répertorie les composants de configuration exacts. Vous pouvez vérifier ou remplacer la correspondance sous **Paramètres → Traitement des documents → Types de documents → E-Doc** ; les paramètres de votre organisation priment sur les valeurs par défaut.

## Limites

* Avoirs : la liste de règles ne comporte pas d’entrée d’avoir distincte pour ce format. Une transformation peut classer un avoir au moyen de la correspondance Facture ; testez donc un avoir représentatif avant de vous y fier.
* Seul le chemin XML est documenté pour cette entrée. Les charges utiles JSON ne sont pas décrites comme prises en charge.

## Aperçu par défaut

<figure><img src="../../../../../../.gitbook/assets/uae-vat-invoice-preview.png" alt="Aperçu d'une facture UAE VAT Invoice dans DocBits"><figcaption><p>Aperçu DocBits par défaut pour une facture UAE VAT Invoice</p></figcaption></figure>

## Voir aussi

* [Documents électroniques pris en charge](./)
* [Guide Émirats arabes unis](united-arab-emirates.md)
