---
description: Prise en charge des documents électroniques MEXICO CFDI 3.3 dans DocBits
---

# 🇲🇽 MEXICO CFDI 3.3

Utilisez cette page pour les fichiers CFDI mexicains de version 3.3. Cette version a été remplacée par [CFDI 4.0](mexico-cfdi-4-0.md) ; vous la rencontrerez surtout sur des factures historiques.

{% hint style="info" %}
Vérifiez l’espace de noms, la version et l’attribut `TipoDeComprobante` du fichier pour savoir de quel type de document et de quelle version il s’agit. Un avoir ne se reconnaît pas à un montant négatif seul. La lecture d’un fichier ne soumet rien au SAT, et un fichier lu avec succès ne prouve pas que le SAT l’a accepté.
{% endhint %}

| Propriété | Valeur |
| --------- | ------ |
| **Pays / Région** | Mexique |
| **Types de documents** | Facture, Note de crédit, Reçu de paiement |
| **Format** | XML |
| **Norme** | CFDI 3.3 (Comprobante Fiscal Digital por Internet) |

CFDI 3.3 est la génération précédente de la norme mexicaine de reçu fiscal numérique émise par le SAT (Servicio de Administración Tributaria). Bien qu'elle ait été remplacée par CFDI 4.0, de nombreuses factures historiques utilisent encore cette version. Elle comprend l'UUID (folio fiscal), les identifiants RFC et les calculs de taxes IEPS/IVA.

## Comment DocBits la traite

DocBits dispose d’une entrée de format dédiée pour cette norme (libellé exact : `MEXICO CFDI 3.3`). Pour les factures, la classification, la transformation, l’aperçu et les chemins d’extraction sont disponibles. Le [Guide Mexique](mexico.md) répertorie les composants de configuration exacts. Vous pouvez vérifier ou remplacer le mappage sous **Paramètres → Traitement des documents → Types de documents → E-Doc** ; les paramètres de votre organisation prévalent sur les valeurs par défaut.

## Limites

* Avoirs : la liste des règles ne contient pas d’entrée d’avoir distincte pour ce format. Une transformation peut classer un avoir via le mappage de facture ; testez donc un avoir représentatif avant de vous y fier.

## Aperçu par défaut

<figure><img src="../../../../../../.gitbook/assets/mexico-cfdi-3-3-preview.png" alt="Aperçu d'une facture Mexico CFDI 3.3 dans DocBits"><figcaption><p>Aperçu DocBits par défaut d'une facture Mexico CFDI 3.3</p></figcaption></figure>

## Voir aussi

* [Documents électroniques pris en charge](./)
* [Guide Mexique](mexico.md)
