---
description: Prise en charge du document électronique FATTURAPA dans DocBits
---

# 🇮🇹 FATTURAPA

{% hint style="info" %}
**Avant de vous appuyer sur ce format.** Le libellé de famille ne certifie pas chaque version de FatturaPA ni la transmission via SDI. Vérifiez le schéma source et les exigences du destinataire. Aperçu du pays : [Italie](italy.md).
{% endhint %}

| Propriété              | Valeur                                   |
| ---------------------- | ---------------------------------------- |
| **Pays / Région**      | Italie                                   |
| **Types de documents** | Facture, Avoir, Facture simplifiée       |
| **Format**             | XML (FatturaPA 1.2.x)                    |
| **Norme**              | FatturaPA (SDI)                          |

FatturaPA est la norme italienne de facturation électronique imposée par l'Agenzia delle Entrate. Depuis janvier 2019, toutes les factures entre entreprises italiennes doivent être transmises via le Sistema di Interscambio (SDI). DocBits traite les documents XML FatturaPA et en extrait tous les champs d'en-tête et de lignes.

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

<figure><img src="../../../../../../.gitbook/assets/fatturapa-preview.png" alt="Aperçu d'une facture FatturaPA dans DocBits"><figcaption><p>Aperçu DocBits par défaut d'une facture italienne FatturaPA</p></figcaption></figure>

## Voir aussi

* [Documents électroniques pris en charge](./)
