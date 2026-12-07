---
description: Prise en charge des documents électroniques OIOUBL 2.1 dans DocBits
---

# 🇩🇰 OIOUBL 2.1

Utilisez cette page lorsque des fournisseurs danois envoient des fichiers OIOUBL 2.1. DocBits lit le XML UBL et l’utilise pour l’aperçu et les champs de la facture.

{% hint style="info" %}
OIOUBL et [Peppol BIS](peppol-bis-3-0.md) sont des profils distincts. La syntaxe UBL seule n’indique pas qu’un fichier est de l’OIOUBL ; vérifiez donc l’identifiant de profil dans le fichier.
{% endhint %}

| Propriété | Valeur |
| --------- | ------ |
| **Pays / Région** | Danemark |
| **Types de documents** | Facture, Note de crédit, Relance, Relevé |
| **Format** | XML UBL 2.1 |
| **Norme** | OIOUBL 2.1 |

OIOUBL 2.1 est la version actuelle de la norme danoise de facturation électronique. Fondée sur OASIS UBL 2.1, elle étend la norme internationale avec des règles métier et des listes de codes propres au Danemark, exigées par le secteur public danois.

## Comment DocBits la traite

DocBits dispose d’une entrée de format dédiée pour cette norme (libellé exact : `OIOUBL 2.1`). Pour les factures, la classification, la transformation, l’aperçu et les chemins d’extraction sont disponibles. Le [Guide Danemark](denmark.md) répertorie les composants de configuration exacts. Vous pouvez vérifier ou remplacer le mappage sous **Paramètres → Traitement des documents → Types de documents → E-Doc** ; les paramètres de votre organisation prévalent sur les valeurs par défaut.

## Limites

* Avoirs : la liste des règles ne contient pas d’entrée d’avoir distincte pour ce format. Une transformation peut classer un avoir via le mappage de facture ; testez donc un avoir représentatif avant de vous y fier.
* Relance et Relevé sont des types de documents de la norme OIOUBL. La liste des règles ne contient une entrée que pour les factures ; testez donc ces types de documents avant de vous y fier.

## Aperçu par défaut

<figure><img src="../../../../../../.gitbook/assets/denmark-oioubl-preview.png" alt="Aperçu d'une facture OIOUBL 2.1 dans DocBits"><figcaption><p>Aperçu DocBits par défaut d'une facture OIOUBL 2.1 du Danemark</p></figcaption></figure>

## Voir aussi

* [Documents électroniques pris en charge](./)
* [Guide Danemark](denmark.md)
* [Denmark OIOUBL](denmark-oioubl.md)
