---
description: Prise en charge des documents électroniques PEPPOL BIS 3.0 dans DocBits
---

# 🇪🇺 PEPPOL BIS 3.0

Utilisez cette page lorsque des fournisseurs envoient des factures au format Peppol BIS Billing 3.0, le profil européen courant de facture électronique. DocBits lit le XML UBL et l’utilise pour l’aperçu et les champs de la facture.

{% hint style="info" %}
La lecture d’un fichier Peppol dans DocBits ne vous connecte pas au réseau Peppol. La réception de fichiers via un point d’accès est une connexion distincte. Pour l’Allemagne, consultez aussi [XRechnung](../xrechnung/). Les factures, commandes, réponses à commande et avis d’expédition Peppol disposent d’entrées distinctes.
{% endhint %}

| Propriété | Valeur |
| --------- | ------ |
| **Pays / Région** | Union européenne / International |
| **Types de documents** | Facture, Note de crédit |
| **Format** | XML UBL 2.1 |
| **Norme** | Peppol BIS Billing 3.0 |

Peppol BIS Billing 3.0 est le profil européen de facturation électronique utilisé sur l’ensemble du réseau Peppol. Il repose sur OASIS UBL 2.1 et met en œuvre la norme européenne EN 16931 relative à la facturation électronique. Peppol permet l’échange transfrontalier de factures B2B et B2G via des points d’accès certifiés.

Les entrées Peppol suivantes existent :

| Libellé exact du format | Type de document |
| --- | --- |
| `PEPPOL BIS 3.0` | Facture |
| `PEPPOL ORDER 3.0` | Commande |
| `PEPPOL ORDER RESPONSE 3.0` | Réponse à commande |
| `PEPPOL DESPATCH ADVICE 3.0` | Avis d’expédition (bon de livraison) |

## Comment DocBits la traite

DocBits dispose d’une entrée de format dédiée pour cette norme (libellé exact : `PEPPOL BIS 3.0`). Pour les factures, la classification, la transformation, l’aperçu et les chemins d’extraction sont disponibles. Le [Guide International](international.md) répertorie les composants de configuration exacts. Vous pouvez vérifier ou remplacer le mappage sous **Paramètres → Traitement des documents → Types de documents → E-Doc** ; les paramètres de votre organisation prévalent sur les valeurs par défaut.

## Limites

* Avoirs : la liste des règles ne contient pas d’entrée d’avoir distincte pour ce format. Une transformation peut classer un avoir via le mappage de facture ; testez donc un avoir représentatif avant de vous y fier.
* Peppol BIS 3.0 est l’un des nombreux profils fondés sur UBL. Comparez les identifiants de personnalisation et de profil de votre fichier avec [OIOUBL 2.1](oioubl-2-1.md), [SI-UBL 2.0](si-ubl-2-0.md) et l’entrée générique [UBL 2.1](ubl-2-1.md).

## Aperçu par défaut

<figure><img src="../../../../../../.gitbook/assets/peppol-bis-3-0-preview.png" alt="Aperçu d'une facture Peppol BIS 3.0 dans DocBits"><figcaption><p>Aperçu DocBits par défaut d'une facture Peppol BIS 3.0</p></figcaption></figure>

## Voir aussi

* [Documents électroniques pris en charge](./)
* [Guide International](international.md)
* [Peppol BIS Billing 3.0](../peppol-bis-billing-3.0/)
