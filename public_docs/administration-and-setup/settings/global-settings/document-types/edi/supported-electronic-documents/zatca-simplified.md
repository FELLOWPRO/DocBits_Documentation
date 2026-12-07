---
description: Prise en charge du document électronique ZATCA SIMPLIFIED dans DocBits
---

# 🇸🇦 ZATCA SIMPLIFIED

{% hint style="info" %}
La ZATCA est l’autorité fiscale de l’Arabie saoudite (Zakat, Tax and Customs Authority). DocBits lit, affiche en aperçu et fait correspondre les fichiers XML UBL 2.1 de la ZATCA. Il ne signe pas les factures, ne les fait pas valider par la ZATCA et ne les lui déclare pas ; ces étapes restent du ressort du système de l’émetteur. Pour les quatre libellés ZATCA et la vérification de la configuration, consultez le guide du pays : [Arabie saoudite](saudi-arabia.md).
{% endhint %}

| Propriété | Valeur |
| --- | --- |
| **Pays / Région** | Arabie saoudite |
| **Types de documents** | Facture fiscale simplifiée |
| **Format** | UBL 2.1 XML |
| **Norme** | ZATCA Simplified Tax Invoice |

ZATCA Simplified Tax Invoice est utilisée pour les transactions B2C en Arabie saoudite lorsque le montant total (TVA comprise) ne dépasse pas 1 000 SAR. Contrairement aux factures fiscales standard, les factures simplifiées n’exigent pas l’identification de l’acheteur, mais doivent comporter un code QR contenant les informations du vendeur encodées en TLV, le montant de la TVA et l’horodatage. Les factures simplifiées sont déclarées à la ZATCA après leur émission, dans un délai de 24 heures ; les factures standard sont validées avant d’être communiquées (voir [ZATCA TAX INVOICE](zatca-tax-invoice.md)).

## Statut de prise en charge

| Composant | Statut |
| --- | --- |
| Aperçu | ✅ Pris en charge |
| Extraction des champs | ✅ Pris en charge |
| Transformation | ✅ Pris en charge |

## Aperçu par défaut

<figure><img src="../../../../../../.gitbook/assets/zatca-simplified-preview.png" alt="Aperçu de la facture ZATCA Simplified dans DocBits"><figcaption><p>Aperçu DocBits par défaut pour une facture ZATCA Simplified d'Arabie saoudite</p></figcaption></figure>

## Voir aussi

* [ZATCA TAX INVOICE](zatca-tax-invoice.md)
* [ZATCA REPORTING](zatca-reporting.md)
* [Guide du pays Arabie saoudite](saudi-arabia.md)
* [Documents électroniques pris en charge](./)
