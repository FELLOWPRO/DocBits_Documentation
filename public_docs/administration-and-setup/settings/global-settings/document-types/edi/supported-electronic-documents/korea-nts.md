---
description: Prise en charge des documents électroniques KOREA NTS dans DocBits
---

# 🇰🇷 KOREA NTS

Utilisez cette page lorsque vous recevez des documents fiscaux coréens dans la structure XML du National Tax Service (NTS). DocBits lit le XML comme des données structurées et l’utilise pour l’aperçu et les champs de la facture.

{% hint style="info" %}
DocBits lit le fichier, l’affiche dans l’aperçu et renseigne les champs de la facture. Il ne soumet rien à la plateforme fiscale coréenne, et un fichier lu avec succès ne prouve pas que la plateforme fiscale coréenne l’a accepté. Korea NTS et [Korea E-Tax Invoice](korea-e-tax-invoice.md) sont des entrées distinctes sans numéro de version ; comparez donc la structure XML de votre fichier avec l’entrée.
{% endhint %}

| Propriété | Valeur |
| --------- | ------ |
| **Pays / Région** | Corée du Sud |
| **Types de documents** | Facture fiscale, Reçu de caisse |
| **Format** | XML |
| **Norme** | NTS (National Tax Service) |

Korea NTS désigne le système plus large de documents électroniques du National Tax Service, qui englobe les factures fiscales, les reçus de caisse et d'autres documents fiscaux. DocBits traite les documents NTS et extrait tous les champs standard, notamment les numéros d'enregistrement des entreprises, les valeurs de fourniture et les montants de taxe.

## Comment DocBits la traite

DocBits dispose d’une entrée de format dédiée pour cette norme (libellé exact : `KOREA NTS`). Pour les factures, la classification, la transformation, l’aperçu et les chemins d’extraction sont disponibles. Le [Guide Corée du Sud](korea.md) répertorie les composants de configuration exacts. Vous pouvez vérifier ou remplacer le mappage sous **Paramètres → Traitement des documents → Types de documents → E-Doc** ; les paramètres de votre organisation prévalent sur les valeurs par défaut.

## Limites

* L’entrée ne comporte pas de numéro de version. Faites correspondre la structure XML réelle de votre fichier et testez des documents représentatifs.

## Aperçu par défaut

<figure><img src="../../../../../../.gitbook/assets/korea-nts-preview.png" alt="Aperçu d'une facture Korea NTS dans DocBits"><figcaption><p>Aperçu DocBits par défaut d'une facture Korea NTS</p></figcaption></figure>

## Voir aussi

* [Documents électroniques pris en charge](./)
* [Guide Corée du Sud](korea.md)
* [Korea E-Tax Invoice](korea-e-tax-invoice.md)
