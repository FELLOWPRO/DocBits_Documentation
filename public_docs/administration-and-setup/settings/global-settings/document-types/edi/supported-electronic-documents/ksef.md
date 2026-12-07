---
description: Prise en charge du document électronique KSEF dans DocBits (générique, FA2 et FA3)
---

# 🇵🇱 KSEF

Utilisez cette page lorsque des fournisseurs polonais envoient des factures au format XML KSeF. DocBits lit le XML et l’utilise pour l’aperçu et les champs de la facture. Cette page couvre l’entrée KSeF générique et les versions de schéma FA(2) et FA(3).

{% hint style="info" %}
FA(2) et FA(3) utilisent des structures différentes ; vérifiez donc quel schéma votre fichier utilise et testez l’entrée correspondante. La lecture d’un fichier ne soumet pas de facture à KSeF, et un fichier lu avec succès ne prouve pas que KSeF l’a accepté.
{% endhint %}

| Propriété | Valeur |
| --------- | ------ |
| **Pays / Région** | Pologne |
| **Types de documents** | Facture, Note de crédit, Facture rectificative |
| **Format** | XML |
| **Norme** | KSeF (Krajowy System e-Faktur) |

KSeF est le système national polonais de facturation électronique, exploité par le ministère des Finances et utilisé par les entreprises polonaises assujetties à la TVA.

## Entrées et versions

| Libellé exact du format | Schéma | Types de documents |
| --- | --- | --- |
| `KSEF` | Entrée générique | Facture, Note de crédit, Facture rectificative |
| `KSEF FA2` | FA(2), la deuxième version du schéma. Définit la structure XML des factures structurées (faktury) : données du vendeur et de l’acheteur, lignes, taux de TVA et conditions de paiement. | Facture, Facture rectificative |
| `KSEF FA3` | FA(3), la dernière version du schéma. Ajoute d’autres types de documents, une meilleure prise en charge des factures rectificatives et des règles de validation mises à jour, alignées sur la réglementation polonaise de la TVA. | Facture, Facture rectificative |

## Comment DocBits la traite

Chaque entrée du tableau dispose de sa propre règle avec classification, transformation, aperçu et chemins d’extraction pour les factures. Le [Guide Pologne](poland.md) répertorie les composants de configuration exacts. Vous pouvez vérifier ou remplacer le mappage sous **Paramètres → Traitement des documents → Types de documents → E-Doc** ; les paramètres de votre organisation prévalent sur les valeurs par défaut.

## Limites

* Testez des factures rectificatives représentatives pour le schéma que vous recevez (FA(2) ou FA(3)).

## Aperçu par défaut

<figure><img src="../../../../../../.gitbook/assets/ksef-preview.png" alt="Aperçu d'une facture KSeF dans DocBits"><figcaption><p>Aperçu DocBits par défaut d'une facture KSeF de Pologne</p></figcaption></figure>

## Voir aussi

* [Documents électroniques pris en charge](./)
* [Guide Pologne](poland.md)
