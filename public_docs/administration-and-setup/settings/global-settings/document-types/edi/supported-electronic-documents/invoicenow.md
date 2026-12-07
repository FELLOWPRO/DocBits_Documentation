---
description: Prise en charge des documents électroniques INVOICENOW dans DocBits
---

# 🇸🇬 INVOICENOW

{% hint style="info" %}
**Avant de vous appuyer sur ce format.** Vérifiez les identifiants du profil singapourien. Un profil national et Peppol BIS générique peuvent partager la syntaxe UBL sans partager toutes les règles métier. Aperçu du pays : [Singapour](singapore.md).
{% endhint %}

| Propriété | Valeur |
| --------- | ------ |
| **Pays / Région** | Singapour |
| **Types de documents** | Facture, Note de crédit |
| **Format** | XML UBL 2.1 (Peppol) |
| **Norme** | InvoiceNow (IMDA) |

InvoiceNow est l'initiative nationale singapourienne de facturation électronique, construite sur le réseau Peppol et pilotée par l'IMDA (Infocomm Media Development Authority). Elle permet aux entreprises d'échanger des factures électroniques structurées via des points d'accès Peppol au format UBL 2.1.

## InvoiceNow SG

DocBits dispose aussi d’une entrée **InvoiceNow SG**. Il s’agit de la localisation propre à Singapour de la norme Peppol BIS Billing : elle étend le modèle Peppol de base avec des règles métier propres à Singapour, le traitement de la GST et les exigences d’identification par UEN (Unique Entity Number). Les deux entrées utilisent du XML UBL 2.1, le même aperçu et le même ensemble de composants ; elles sont donc décrites sur cette page. Vérifiez les identifiants de profil de Singapour dans votre fichier pour savoir lequel s’applique.

## Où le trouver

Ouvrez **Paramètres → Traitement des documents → Types de documents**, sélectionnez le type de document et ouvrez **E-Doc**. Vous y voyez les trois étapes que DocBits exécute pour ce format (Transformation, Chemins d’extraction, Aperçu). Voir [Documents électroniques et configuration EDI](../README.md).

## Ce que DocBits fournit

| Composant | Statut |
| --------- | ------ |
| Aperçu | ✅ Pris en charge |
| Extraction des champs | ✅ Pris en charge |
| Transformation | ✅ Pris en charge |

Ce sont les étapes que DocBits fournit pour ce format. Elles ne certifient ni une signature numérique ni l’acceptation par une autorité fiscale ou un réseau. Testez des fichiers représentatifs de vos propres partenaires commerciaux avant la mise en production.

## Aperçu par défaut

<figure><img src="../../../../../../.gitbook/assets/invoicenow-preview.png" alt="Aperçu d'une facture InvoiceNow dans DocBits"><figcaption><p>Aperçu DocBits par défaut d'une facture InvoiceNow de Singapour</p></figcaption></figure>

## Voir aussi

* [Singapour](singapore.md)
* [Peppol BIS 3.0](peppol-bis-3-0.md)
* [Documents électroniques pris en charge](./)
