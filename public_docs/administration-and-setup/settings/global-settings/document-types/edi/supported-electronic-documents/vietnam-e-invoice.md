---
description: Prise en charge du document électronique VIETNAM E-INVOICE dans DocBits
---

# 🇻🇳 VIETNAM E-INVOICE

{% hint style="info" %}
Les factures électroniques vietnamiennes proviennent de différents prestataires de facturation et plateformes fiscales, et leur structure XML peut varier. Le libellé n’indique pas de version : vérifiez donc l’espace de noms et le schéma du fichier reçu. Pour les vérifications de configuration, consultez le guide du pays : [Viêt Nam](vietnam.md).
{% endhint %}

| Propriété | Valeur |
| --- | --- |
| **Pays / Région** | Viêt Nam |
| **Types de documents** | Facture |
| **Format** | XML |
| **Norme** | Facture électronique vietnamienne (décret 123/2020, circulaire 78/2021) |

Vietnam E-Invoice est la norme de facturation électronique imposée par la direction générale des impôts en vertu du décret 123/2020 et de la circulaire 78/2021. Les entreprises vietnamiennes émettent des factures électroniques qui sont transmises au système de l’administration fiscale et validées par celui-ci, et chaque facture porte un code de vérification unique. Utilisez cette entrée pour les factures électroniques XML reçues de fournisseurs vietnamiens. DocBits lit les données de la facture dans le fichier XML.

## Statut de prise en charge

| Composant | Statut |
| --- | --- |
| Aperçu | ✅ Pris en charge |
| Extraction des champs | ✅ Pris en charge |
| Transformation | ✅ Pris en charge |

## Aperçu par défaut

<figure><img src="../../../../../../.gitbook/assets/vietnam-e-invoice-preview.png" alt="Aperçu d'une facture Vietnam E-Invoice dans DocBits"><figcaption><p>Aperçu DocBits par défaut pour une facture Vietnam E-Invoice</p></figcaption></figure>

## Voir aussi

* [Guide du pays Viêt Nam](vietnam.md)
* [Documents électroniques pris en charge](./)
