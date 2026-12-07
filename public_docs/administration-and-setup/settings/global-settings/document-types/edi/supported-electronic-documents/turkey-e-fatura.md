---
description: Prise en charge du document électronique TURKEY E-FATURA dans DocBits
---

# 🇹🇷 TURKEY E-FATURA

Utilisez cette page lorsque vous recevez des factures e-Fatura de contribuables turcs enregistrés. DocBits lit le XML UBL-TR et l’utilise pour l’aperçu et les champs de la facture.

{% hint style="info" %}
L’entrée n’identifie pas de version UBL-TR précise : vérifiez donc le profil et la structure du document de votre fichier. La lecture d’un fichier ne transmet rien à la GİB, et un fichier lu avec succès ne prouve pas que la GİB l’a accepté.
{% endhint %}

| Propriété | Valeur |
| --- | --- |
| **Pays / Région** | Turquie |
| **Types de documents** | Facture, avoir |
| **Format** | UBL-TR XML |
| **Norme** | e-Fatura (GİB - administration fiscale) |
| **Destinataire** | Contribuable enregistré e-Fatura |

Turkey e-Fatura est la principale norme de facture électronique imposée par la GİB (administration fiscale) pour les transactions B2B entre contribuables enregistrés. Les factures sont échangées via des intégrateurs agréés et la plateforme de la GİB. Le format utilise UBL-TR, la version localisée d’UBL pour la Turquie, avec des champs propres au pays pour l’identification fiscale TCKN/VKN.

## Comment DocBits le traite

DocBits dispose d’une entrée de format dédiée pour cette norme (libellé exact : `TURKEY E-FATURA`). Pour les factures, la classification, la transformation, l’aperçu et les chemins d’extraction sont disponibles. Le [guide Turquie](turkey.md) répertorie les composants de configuration exacts. Vous pouvez vérifier ou remplacer la correspondance sous **Paramètres → Traitement des documents → Types de documents → E-Doc** ; les paramètres de votre organisation priment sur les valeurs par défaut.

## Limites

* Avoirs : la liste de règles ne comporte pas d’entrée d’avoir distincte pour ce format. Une transformation peut classer un avoir au moyen de la correspondance Facture ; testez donc un avoir représentatif avant de vous y fier.

## Aperçu par défaut

<figure><img src="../../../../../../.gitbook/assets/turkey-e-fatura-preview.png" alt="Aperçu d'une facture Turkey E-Fatura dans DocBits"><figcaption><p>Aperçu DocBits par défaut pour une facture Turkey E-Fatura</p></figcaption></figure>

## Voir aussi

* [Documents électroniques pris en charge](./)
* [Guide Turquie](turkey.md)
* [TURKEY E-ARSIV](turkey-e-arsiv.md)
