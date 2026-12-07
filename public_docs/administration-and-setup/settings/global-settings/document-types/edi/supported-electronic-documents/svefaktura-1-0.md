---
description: Prise en charge du document électronique SVEFAKTURA 1.0 dans DocBits
---

# 🇸🇪 SVEFAKTURA 1.0

Utilisez cette page lorsque des fournisseurs suédois envoient encore des fichiers Svefaktura 1.0. DocBits lit le XML UBL et l’utilise pour l’aperçu et les champs de la facture.

{% hint style="info" %}
Svefaktura 1.0 est un format historique. Distinguez-le de [Peppol BIS Billing 3.0](peppol-bis-3-0.md) et vérifiez le profil attendu par le destinataire.
{% endhint %}

| Propriété | Valeur |
| --- | --- |
| **Pays / Région** | Suède |
| **Types de documents** | Facture |
| **Format** | UBL XML |
| **Norme** | Svefaktura 1.0 |

Svefaktura 1.0 est le format suédois de facturation électronique basé sur UBL, géré par l’Association suédoise des autorités locales et des régions (SFTI). Si la facturation électronique suédoise plus récente s’est tournée vers Peppol BIS, Svefaktura 1.0 reste utilisé et pris en charge pour le traitement des documents historiques.

## Comment DocBits le traite

DocBits dispose d’une entrée de format dédiée pour cette norme (libellé exact : `SVEFAKTURA 1.0`). Pour les factures, la classification, la transformation, l’aperçu et les chemins d’extraction sont disponibles. Le [guide Suède](sweden.md) répertorie les composants de configuration exacts. Vous pouvez vérifier ou remplacer la correspondance sous **Paramètres → Traitement des documents → Types de documents → E-Doc** ; les paramètres de votre organisation priment sur les valeurs par défaut.

## Aperçu par défaut

<figure><img src="../../../../../../.gitbook/assets/svefaktura-1-0-preview.png" alt="Aperçu d'une facture Svefaktura 1.0 dans DocBits"><figcaption><p>Aperçu DocBits par défaut pour une facture Svefaktura 1.0 de Suède</p></figcaption></figure>

## Voir aussi

* [Documents électroniques pris en charge](./)
* [Guide Suède](sweden.md)
* [Peppol BIS 3.0](peppol-bis-3-0.md)
