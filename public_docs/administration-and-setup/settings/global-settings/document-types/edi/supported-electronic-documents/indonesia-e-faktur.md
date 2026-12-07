---
description: Prise en charge du document électronique INDONESIA E-FAKTUR dans DocBits
---

# 🇮🇩 INDONESIA E-FAKTUR

{% hint style="info" %}
**Avant de vous appuyer sur ce format.** L’entrée ne précise pas de numéro de version. Confirmez le contenu XML réel ; une facture imprimée ou une image QR ne démontre pas la prise en charge XML. Aperçu du pays : [Indonésie](indonesia.md).
{% endhint %}

| Propriété              | Valeur                                     |
| ---------------------- | ------------------------------------------ |
| **Pays / Région**      | Indonésie                                  |
| **Types de documents** | Facture fiscale (Faktur Pajak)             |
| **Format**             | XML/CSV                                    |
| **Norme**              | e-Faktur (DJP - Direktorat Jenderal Pajak) |

e-Faktur est le système indonésien de facture fiscale électronique exploité par la Direction générale des impôts (DJP). Il est obligatoire pour tous les contribuables PKP (Pengusaha Kena Pajak) et comprend le numéro de série NSFP (Nomor Seri Faktur Pajak), les identifiants fiscaux NPWP et les calculs de PPN (TVA).

## Où le trouver

Ouvrez **Paramètres → Traitement des documents → Types de documents**, sélectionnez le type de document et ouvrez **E-Doc**. Vous y voyez les trois étapes que DocBits exécute pour ce format (Transformation, Chemins d’extraction, Aperçu). Voir [Documents électroniques et configuration EDI](../README.md).

## Ce que DocBits fournit

| Composant             | Statut           |
| --------------------- | ---------------- |
| Aperçu                | ✅ Pris en charge |
| Extraction des champs | ✅ Pris en charge |
| Transformation        | ✅ Pris en charge |

Ce sont les étapes que DocBits fournit pour ce format. Elles ne certifient ni une signature numérique ni l’acceptation par une autorité fiscale ou un réseau. Testez des fichiers représentatifs de vos propres partenaires commerciaux avant la mise en production.

## Aperçu par défaut

<figure><img src="../../../../../../.gitbook/assets/indonesia-e-faktur-preview.png" alt="Aperçu d'une facture Indonesia E-Faktur dans DocBits"><figcaption><p>Aperçu DocBits par défaut d'une facture indonésienne E-Faktur</p></figcaption></figure>

## Voir aussi

* [Documents électroniques pris en charge](./)
