---
description: Prise en charge du document électronique ZATCA REPORTING dans DocBits
---

# 🇸🇦 ZATCA REPORTING

{% hint style="info" %}
La ZATCA est l’autorité fiscale de l’Arabie saoudite (Zakat, Tax and Customs Authority). DocBits lit, affiche en aperçu et fait correspondre les fichiers XML UBL 2.1 de la ZATCA. Il ne signe pas les factures, ne les fait pas valider par la ZATCA et ne les lui déclare pas ; ces étapes restent du ressort du système de l’émetteur. Pour les quatre libellés ZATCA et la vérification de la configuration, consultez le guide du pays : [Arabie saoudite](saudi-arabia.md).
{% endhint %}

| Propriété | Valeur |
| --- | --- |
| **Pays / Région** | Arabie saoudite |
| **Types de documents** | Facture déclarée |
| **Format** | UBL 2.1 XML |
| **Norme** | ZATCA Reporting (intégration phase 2) |

ZATCA Reporting est le libellé des factures traitées dans le processus de la phase 2 (intégration), dans lequel les factures sont transmises à la plateforme de la ZATCA. « Facture déclarée » décrit l’état de traitement d’une facture, et non un type de facture distinct.

## Ce qui diffère des autres variantes

* Les factures simplifiées (aux particuliers, voir [ZATCA SIMPLIFIED](zatca-simplified.md)) sont déclarées à la ZATCA après leur émission, dans un délai de 24 heures.
* Les factures standard (interentreprises, voir [ZATCA TAX INVOICE](zatca-tax-invoice.md)) sont validées par la plateforme de la ZATCA avant d’être communiquées à l’acheteur.

DocBits lit le XML d’une facture déclarée et en extrait les champs. DocBits ne vérifie pas si une facture a effectivement été validée ou déclarée.

## Statut de prise en charge

| Composant | Statut |
| --- | --- |
| Aperçu | ✅ Pris en charge |
| Extraction des champs | ✅ Pris en charge |
| Transformation | ✅ Pris en charge |

## Aperçu par défaut

<figure><img src="../../../../../../.gitbook/assets/zatca-reporting-preview.png" alt="Aperçu de la facture ZATCA Reporting dans DocBits"><figcaption><p>Aperçu DocBits par défaut pour une facture ZATCA Reporting d'Arabie saoudite</p></figcaption></figure>

## Voir aussi

* [ZATCA FATOORAH](zatca-fatoorah.md)
* [ZATCA SIMPLIFIED](zatca-simplified.md)
* [ZATCA TAX INVOICE](zatca-tax-invoice.md)
* [Guide du pays Arabie saoudite](saudi-arabia.md)
* [Documents électroniques pris en charge](./)
