---
description: Prise en charge des documents électroniques MEXICO CFDI 4.0 dans DocBits
---

# 🇲🇽 MEXICO CFDI 4.0

Utilisez cette page pour les fichiers CFDI mexicains de version 4.0, la version actuelle de la norme. Les fichiers plus anciens utilisent [CFDI 3.3](mexico-cfdi-3-3.md).

{% hint style="info" %}
Vérifiez l’espace de noms, la version et l’attribut `TipoDeComprobante` du fichier pour savoir de quel type de document et de quelle version il s’agit. Un avoir ne se reconnaît pas à un montant négatif seul. La lecture d’un fichier ne soumet rien au SAT, et un fichier lu avec succès ne prouve pas que le SAT l’a accepté.
{% endhint %}

| Propriété | Valeur |
| --------- | ------ |
| **Pays / Région** | Mexique |
| **Types de documents** | Facture, Note de crédit, Reçu de paiement |
| **Format** | XML |
| **Norme** | CFDI 4.0 (Comprobante Fiscal Digital por Internet) |

CFDI 4.0 est la version actuelle de la norme mexicaine de reçu fiscal numérique. Par rapport à [CFDI 3.3](mexico-cfdi-3-3.md), elle exige le nom du destinataire et son régime fiscal (régimen fiscal), ajoute le champ d’exportation et inclut le sceau numérique mis à jour ainsi que la chaîne de certificats du SAT.

## Comment DocBits la traite

DocBits dispose d’une entrée de format dédiée pour cette norme (libellé exact : `MEXICO CFDI 4.0`). Pour les factures, la classification, la transformation, l’aperçu et les chemins d’extraction sont disponibles. Le [Guide Mexique](mexico.md) répertorie les composants de configuration exacts. Vous pouvez vérifier ou remplacer le mappage sous **Paramètres → Traitement des documents → Types de documents → E-Doc** ; les paramètres de votre organisation prévalent sur les valeurs par défaut.

## Limites

* Avoirs : la liste des règles ne contient pas d’entrée d’avoir distincte pour ce format. Une transformation peut classer un avoir via le mappage de facture ; testez donc un avoir représentatif avant de vous y fier.

## Aperçu par défaut

<figure><img src="../../../../../../.gitbook/assets/mexico-cfdi-4-0-preview.png" alt="Aperçu d'une facture Mexico CFDI 4.0 dans DocBits"><figcaption><p>Aperçu DocBits par défaut d'une facture Mexico CFDI 4.0</p></figcaption></figure>

## Voir aussi

* [Documents électroniques pris en charge](./)
* [Guide Mexique](mexico.md)
