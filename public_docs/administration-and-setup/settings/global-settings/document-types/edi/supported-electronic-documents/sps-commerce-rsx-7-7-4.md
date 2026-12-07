---
description: Prise en charge du document électronique SPS COMMERCE RSX 7.7.4 dans DocBits
---

# SPS COMMERCE RSX 7.7.4

Utilisez cette page lorsque des partenaires commerciaux envoient des transactions de distribution sous forme de fichiers SPS Commerce RSX (Retail Standard XML). DocBits lit le XML et l’utilise pour l’aperçu et les champs du document.

{% hint style="info" %}
SPS Commerce RSX est un format XML de la distribution, et non un format Peppol. Le traitement du fichier ne fournit pas à lui seul la connectivité avec les partenaires commerciaux.
{% endhint %}

| Propriété | Valeur |
| --- | --- |
| **Pays / Région** | International (principalement l’Amérique du Nord) |
| **Types de documents** | Facture (810), commande (850), ASN (856) |
| **Format** | XML |
| **Norme** | SPS Commerce RSX 7.7.4 (Retail Standard XML) |

SPS Commerce RSX (Retail Standard XML) 7.7.4 est une norme de conversion EDI vers XML utilisée dans la chaîne logistique de la distribution. Elle fournit des représentations XML des transactions EDI courantes, notamment les factures (810), les commandes (850) et les avis d’expédition anticipés (856).

## Comment DocBits le traite

DocBits dispose d’une entrée de format dédiée pour cette norme (libellé exact : `SPS COMMERCE RSX 7.7.4`). La facture, la commande, l’avis d’expédition anticipé, l’accusé de réception de commande et la modification de commande ont chacun leur propre entrée de règle avec classification, transformation, aperçu et chemins d’extraction. Le [guide International](international.md) répertorie les composants de configuration exacts. Vous pouvez vérifier ou remplacer la correspondance sous **Paramètres → Traitement des documents → Types de documents → E-Doc** ; les paramètres de votre organisation priment sur les valeurs par défaut.

## Voir aussi

* [Documents électroniques pris en charge](./)
* [Guide International](international.md)
