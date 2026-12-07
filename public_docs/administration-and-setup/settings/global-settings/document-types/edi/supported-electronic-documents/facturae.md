---
description: Prise en charge du document électronique FACTURAE dans DocBits
---

# 🇪🇸 FACTURAE

{% hint style="info" %}
**Avant de vous appuyer sur ce format.** Vérifiez l’espace de noms et la version du schéma. L’extraction d’un fichier XML signé ne vérifie pas, à elle seule, sa signature ni son acceptation par FACe. Aperçu du pays : [Espagne](spain.md).
{% endhint %}

| Propriété              | Valeur                                   |
| ---------------------- | ---------------------------------------- |
| **Pays / Région**      | Espagne                                  |
| **Types de documents** | Facture, Avoir, Facture rectificative    |
| **Format**             | XML                                      |
| **Norme**              | Facturae                                 |

Facturae est la norme espagnole de facturation électronique, obligatoire pour les transactions entre entreprises et administrations via le portail FACe (Punto General de Entrada de Facturas Electrónicas). DocBits prend en charge les versions 3.2, 3.2.1 et 3.2.2. Les trois partagent le même aperçu et le même ensemble de composants ; elles sont donc décrites sur cette page.

## Versions

| Version | Description | Types de documents |
| --- | --- | --- |
| Facturae 3.2 | Une version très répandue de la norme. Elle définit la structure XML des factures, notamment l’identification du vendeur et de l’acheteur, les lignes, les détails de la TVA espagnole (IVA) et les exigences de signature numérique. | Facture, Avoir, Facture rectificative |
| Facturae 3.2.1 | Une mise à jour de maintenance avec des corrections du schéma XML, des règles de validation améliorées et des catégories de taxes supplémentaires exigées par la réglementation fiscale espagnole. | Facture, Avoir, Facture rectificative |
| Facturae 3.2.2 | Traitement des taxes mis à jour pour la compatibilité avec le SII (Suministro Inmediato de Información) et meilleure prise en charge des factures rectificatives. | Facture, Avoir, Facture rectificative |

Vérifiez l’espace de noms et la version du schéma de votre fichier pour savoir quelle version il utilise.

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

<figure><img src="../../../../../../.gitbook/assets/spain-facturae-preview.png" alt="Aperçu d'une facture Facturae dans DocBits"><figcaption><p>Aperçu DocBits par défaut d'une facture espagnole Facturae</p></figcaption></figure>

## Voir aussi

* [Espagne](spain.md)
* [Documents électroniques pris en charge](./)
* Facturae 3.2
* Facturae 3.2.1
* Facturae 3.2.2
