---
description: Prise en charge du document électronique TURKEY E-ARSIV dans DocBits
---

# 🇹🇷 TURKEY E-ARSIV

Utilisez cette page lorsque vous recevez des factures e-Arşiv de Turquie. DocBits lit le XML UBL-TR et l’utilise pour l’aperçu et les champs de la facture.

{% hint style="info" %}
L’entrée n’identifie pas de version UBL-TR précise : vérifiez donc le profil et la structure du document de votre fichier. La lecture d’un fichier ne transmet rien à la GİB, et un fichier lu avec succès ne prouve pas que la GİB l’a accepté.
{% endhint %}

| Propriété | Valeur |
| --- | --- |
| **Pays / Région** | Turquie |
| **Types de documents** | Facture d’archive |
| **Format** | UBL-TR XML |
| **Norme** | e-Arşiv Fatura (GİB - administration fiscale) |
| **Destinataire** | Non enregistré dans le système e-Fatura |

Turkey e-Arşiv (e-Archive) est utilisé pour les factures émises à des destinataires qui ne sont pas enregistrés dans le système turc e-Fatura. Les factures e-Arşiv sont conservées sur la plateforme de la GİB (Gelir İdaresi Başkanlığı) et peuvent être remises aux destinataires au format PDF ou sur papier. DocBits traite le format XML UBL-TR.

## Comment DocBits le traite

DocBits dispose d’une entrée de format dédiée pour cette norme (libellé exact : `TURKEY E-ARSIV`). Pour les factures, la classification, la transformation, l’aperçu et les chemins d’extraction sont disponibles. Le [guide Turquie](turkey.md) répertorie les composants de configuration exacts. Vous pouvez vérifier ou remplacer la correspondance sous **Paramètres → Traitement des documents → Types de documents → E-Doc** ; les paramètres de votre organisation priment sur les valeurs par défaut.

## Aperçu par défaut

<figure><img src="../../../../../../.gitbook/assets/turkey-e-arsiv-preview.png" alt="Aperçu d'une facture Turkey E-Arsiv dans DocBits"><figcaption><p>Aperçu DocBits par défaut pour une facture Turkey E-Arsiv</p></figcaption></figure>

## Voir aussi

* [Documents électroniques pris en charge](./)
* [Guide Turquie](turkey.md)
* [TURKEY E-FATURA](turkey-e-fatura.md)
