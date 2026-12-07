---
description: Prise en charge des documents électroniques MYINVOIS dans DocBits
---

# 🇲🇾 MYINVOIS

Utilisez cette page lorsque des fournisseurs malaisiens envoient des documents MyInvois au format XML UBL 2.1. DocBits lit le XML et en renseigne les champs de la facture.

{% hint style="info" %}
DocBits lit le chemin XML de ce format. La plateforme nationale accepte aussi JSON, mais cela ne signifie pas que l’import JSON est disponible dans ce mappage DocBits. La lecture d’un fichier ne soumet rien à la LHDN, et un fichier lu avec succès ne prouve pas que la LHDN l’a accepté.
{% endhint %}

| Propriété | Valeur |
| --------- | ------ |
| **Pays / Région** | Malaisie |
| **Types de documents** | Facture, Note de crédit, Note de débit, Facture d'autofacturation |
| **Format** | XML UBL 2.1 |
| **Norme** | MyInvois (LHDN - Lembaga Hasil Dalam Negeri) |

MyInvois est le système de facturation électronique de la Malaisie, exploité par l’administration fiscale (LHDN). Il exige que les factures soient soumises au portail MyInvois pour validation, où elles reçoivent un identifiant unique. Le système utilise UBL 2.1 ; consultez les annonces de la LHDN pour connaître les dates de déploiement en vigueur pour la taille de votre entreprise.

## Comment DocBits la traite

DocBits dispose d’une entrée de format dédiée pour cette norme (libellé exact : `MYINVOIS`). Les factures et les avoirs disposent chacun de leur propre entrée de règle avec classification, transformation, aperçu et chemins d’extraction. Le [Guide Malaisie](malaysia.md) répertorie les composants de configuration exacts. Vous pouvez vérifier ou remplacer le mappage sous **Paramètres → Traitement des documents → Types de documents → E-Doc** ; les paramètres de votre organisation prévalent sur les valeurs par défaut.

## Aperçu par défaut

<figure><img src="../../../../../../.gitbook/assets/myinvois-preview.png" alt="Aperçu d'une facture MyInvois dans DocBits"><figcaption><p>Aperçu DocBits par défaut d'une facture MyInvois de Malaisie</p></figcaption></figure>

## Voir aussi

* [Documents électroniques pris en charge](./)
* [Guide Malaisie](malaysia.md)
