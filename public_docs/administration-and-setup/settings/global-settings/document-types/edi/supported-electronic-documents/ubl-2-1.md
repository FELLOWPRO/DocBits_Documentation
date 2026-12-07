---
description: Prise en charge du document électronique UBL 2.1 dans DocBits
---

# UBL 2.1

Utilisez cette page pour les fichiers UBL 2.1 génériques qui n’appartiennent à aucune norme propre à un pays. DocBits lit le XML UBL et l’utilise pour l’aperçu et les champs du document.

{% hint style="info" %}
UBL 2.1 est une syntaxe, et non un profil national. Si votre fichier porte un identifiant de profil national ou Peppol, utilisez l’entrée correspondante, par exemple [Peppol BIS 3.0](peppol-bis-3-0.md), [OIOUBL 2.1](oioubl-2-1.md) ou [SI-UBL 2.0](si-ubl-2-0.md). La lecture d’un fichier ne vous connecte pas au réseau Peppol ; un point d’accès est une connexion distincte.
{% endhint %}

| Propriété | Valeur |
| --- | --- |
| **Pays / Région** | International |
| **Types de documents** | Facture, avoir, commande, avis d’expédition |
| **Format** | UBL 2.1 XML |
| **Norme** | OASIS UBL 2.1 (Universal Business Language) |

UBL 2.1 (Universal Business Language) est la norme ouverte OASIS pour les documents commerciaux. Il sert de base à de nombreuses normes nationales de facturation électronique, dont Peppol BIS, XRechnung (variante UBL), OIOUBL et SI-UBL. DocBits traite les factures UBL 2.1 génériques qui ne correspondent à aucune norme propre à un pays.

Les entrées suivantes existent pour UBL 2.1 :

| Libellé exact du format | Type de document |
| --- | --- |
| `UBL 2.1` | Facture |
| `UBL 2.1 CREDITNOTE` | Avoir |
| `UBL 2.1 ORDER` | Commande |
| `UBL 2.1 ORDER RESPONSE` | Réponse à la commande |
| `UBL 2.1 DESPATCH ADVICE` | Avis d’expédition (bon de livraison) |

## Comment DocBits le traite

DocBits dispose d’une entrée de format dédiée pour cette norme (libellé exact : `UBL 2.1`). Il existe des entrées distinctes pour chaque type de document UBL (voir le tableau ci-dessus). Le [guide International](international.md) répertorie les composants de configuration exacts. Vous pouvez vérifier ou remplacer la correspondance sous **Paramètres → Traitement des documents → Types de documents → E-Doc** ; les paramètres de votre organisation priment sur les valeurs par défaut.

## Aperçu par défaut

<figure><img src="../../../../../../.gitbook/assets/ubl-2-1-preview.png" alt="Aperçu d'une facture UBL 2.1 dans DocBits"><figcaption><p>Aperçu DocBits par défaut pour une facture UBL 2.1</p></figcaption></figure>

## Voir aussi

* [Documents électroniques pris en charge](./)
* [Guide International](international.md)
