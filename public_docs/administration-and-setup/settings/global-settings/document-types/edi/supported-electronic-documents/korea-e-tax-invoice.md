---
description: Prise en charge des documents électroniques KOREA E-TAX INVOICE dans DocBits
---

# 🇰🇷 KOREA E-TAX INVOICE

{% hint style="info" %}
**Avant de vous appuyer sur ce format.** Les libellés ne précisent pas de version. Faites correspondre la structure XML réelle et ne considérez pas l’extraction comme une preuve d’acceptation par la plateforme fiscale. Aperçu du pays : [Corée du Sud](korea.md).
{% endhint %}

| Propriété | Valeur |
| --------- | ------ |
| **Pays / Région** | Corée du Sud |
| **Types de documents** | Facture fiscale |
| **Format** | XML |
| **Norme** | Korean E-Tax Invoice (NTS HomeTax) |

Korea E-Tax Invoice est la norme de facture fiscale électronique exploitée par le National Tax Service (NTS) via le système HomeTax. Les entreprises doivent émettre des factures fiscales électroniques pour les transactions B2B et les transmettre au NTS. Le format comprend le numéro d'enregistrement de l'entreprise, le détail des montants de taxe et le numéro d'approbation du NTS.

## Où le trouver

Ouvrez **Paramètres → Traitement des documents → Types de documents**, sélectionnez le type de document et ouvrez **E-Doc**. Vous y voyez les trois étapes que DocBits exécute pour ce format (Transformation, Chemins d’extraction, Aperçu). Voir [Documents électroniques et configuration EDI](../README.md).

## Ce que DocBits fournit

| Composant | Statut |
| --------- | ------ |
| Aperçu | ✅ Pris en charge |
| Extraction des champs | ✅ Pris en charge |
| Transformation | ✅ Pris en charge |

Ce sont les étapes que DocBits fournit pour ce format. Elles ne certifient ni une signature numérique ni l’acceptation par une autorité fiscale ou un réseau. Testez des fichiers représentatifs de vos propres partenaires commerciaux avant la mise en production.

## Aperçu par défaut

<figure><img src="../../../../../../.gitbook/assets/korea-e-tax-invoice-preview.png" alt="Aperçu d'une Korea e-Tax Invoice dans DocBits"><figcaption><p>Aperçu DocBits par défaut d'une Korea e-Tax Invoice</p></figcaption></figure>

## Voir aussi

* [Korea NTS](korea-nts.md) (famille plus large de documents NTS, y compris les reçus de caisse)
* [Documents électroniques pris en charge](./)
