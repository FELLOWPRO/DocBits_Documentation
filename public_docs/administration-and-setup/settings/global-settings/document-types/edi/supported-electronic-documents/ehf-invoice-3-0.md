---
description: Prise en charge du document électronique EHF INVOICE 3.0 dans DocBits
---

# 🇳🇴 EHF INVOICE 3.0

{% hint style="info" %}
**Avant de vous appuyer sur ce format.** Choisissez la correspondance du document métier réel. Une commande ou un avis d’expédition n’est pas une facture. Aperçu du pays : [Norvège](norway.md).
{% endhint %}

| Propriété              | Valeur                                            |
| ---------------------- | ------------------------------------------------- |
| **Pays / Région**      | Norvège                                           |
| **Types de documents** | Facture, Avoir                                    |
| **Format**             | UBL 2.1 XML                                       |
| **Norme**              | EHF Invoice 3.0 (basée sur Peppol BIS Billing 3.0) |

EHF (Elektronisk Handelsformat) Invoice 3.0 est la norme norvégienne de facturation électronique, maintenue par l'Agence pour la gestion publique et le gouvernement électronique (Difi). La version 3.0 est alignée sur Peppol BIS Billing 3.0, ce qui rend les factures électroniques norvégiennes interopérables sur l'ensemble du réseau européen Peppol.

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

<figure><img src="../../../../../../.gitbook/assets/ehf-invoice-3-0-preview.png" alt="Aperçu d'EHF Invoice 3.0 dans DocBits"><figcaption><p>Aperçu DocBits par défaut d'une facture norvégienne EHF Invoice 3.0</p></figcaption></figure>

## Voir aussi

* [Documents électroniques pris en charge](./)
* [Peppol BIS 3.0](peppol-bis-3-0.md)
