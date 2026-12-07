---
description: Prise en charge des documents électroniques China Fapiao (FAPIAO, E-FAPIAO, Facture TVA générale, Facture TVA spéciale) dans DocBits
---

# 🇨🇳 China Fapiao

{% hint style="info" %}
**Avant de vous appuyer sur ce format.** L’adaptateur documenté utilise l’espace de noms XML urn:china:tax:fapiao:1.0. Ne supposez pas que chaque fichier OFD natif, PDF ou export de plateforme fiscale respecte ce contrat. Aperçu du pays : [Chine](china.md).
{% endhint %}

| Propriété | Valeur |
|----------|-------|
| **Pays / Région** | China |
| **Types de documents** | General VAT Invoice (普通发票), Special VAT Invoice (专用发票), E-Fapiao |
| **Format** | XML |
| **Norme** | Fapiao (发票), State Taxation Administration |
| **Locale** | `zh_CN` |

Le catalogue comprend Fapiao, E-Fapiao, General VAT Invoice et Special VAT Invoice.

| Valeur fapiao_type | Type de document |
|-------------------|--------------|
| 普通发票 | General VAT Invoice (FAPIAO / GENERAL VAT INVOICE) |
| 专用发票 | Special VAT Invoice (SPECIAL VAT INVOICE) |
| 电子发票 | E-Fapiao (E-FAPIAO) |

## Où le trouver

Ouvrez **Paramètres → Traitement des documents → Types de documents**, sélectionnez le type de document et ouvrez **E-Doc**. Vous y voyez les trois étapes que DocBits exécute pour ce format (Transformation, Chemins d’extraction, Aperçu). Voir [Documents électroniques et configuration EDI](../README.md).

## Ce que DocBits fournit

| Composant | Statut |
|-----------|--------|
| Aperçu | ✅ Supported |
| Extraction des champs | ✅ Supported |
| Transformation | ✅ Supported |

Ce sont les étapes que DocBits fournit pour ce format. Elles ne certifient ni une signature numérique ni l’acceptation par une autorité fiscale ou un réseau. Testez des fichiers représentatifs de vos propres partenaires commerciaux avant la mise en production.

## Aperçu par défaut

<figure><img src="../../../../../../.gitbook/assets/china-fapiao-preview.png" alt="Aperçu d'une China Fapiao General VAT Invoice dans DocBits"><figcaption><p>Aperçu par défaut DocBits pour une China Fapiao General VAT Invoice (普通发票)</p></figcaption></figure>

## Mappage des champs

Les tableaux indiquent où DocBits lit chaque valeur dans le fichier XML (colonne XPath). La plupart des lecteurs n’ont besoin que de la première et de la dernière colonne : le champ DocBits et sa remarque.

### Champs d'en-tête

| Champ DocBits | Élément XML source | Remarques |
|---|---|---|
| `invoice_id` | `fapiao_head/fapiao_number` | Numéro Fapiao — 8 chiffres (发票号码) |
| `invoice_date` | `fapiao_head/issue_date` | Date d'émission (ISO 8601) |
| `currency` | Fixe : `CNY` | Toujours yuan renminbi chinois |
| `total_amount` | `total/total_with_tax` | Montant total TTC (价税合计) |
| `net_amount` | `total/total_amount` | Montant net HT (金额) |
| `tax_amount` | `total/total_tax` | Montant total de la TVA (税额) |
| `supplier_name` | `seller/name` | Nom de l'entreprise vendeuse (销售方名称) |
| `supplier_id` | `seller/taxpayer_id` | Identifiant fiscal du vendeur — 18 caractères (纳税人识别号) |
| `supplier_address` | `seller/address` | Adresse du vendeur |
| `supplier_country` | Fixe : `CN` | Toujours Chine |
| `iban` | `seller/bank_account` | Numéro de compte bancaire du vendeur |
| `buyer_name` | `buyer/name` | Nom de l'entreprise acheteuse (购买方名称) |
| `buyer_id` | `buyer/taxpayer_id` | Identifiant fiscal de l'acheteur (纳税人识别号) |
| `buyer_address` | `buyer/address` | Adresse de l'acheteur |
| `buyer_country` | Fixe : `CN` | Toujours Chine |

### Tableau des lignes (`INVOICE_TABLE`)

Chemin de la ligne : `items/item`

| Colonne | Élément XML source | Remarques |
|---|---|---|
| `POSITION` | `seq` | Numéro de séquence de la ligne |
| `DESCRIPTION` | `name` + `spec` | Désignation et spécification de l'article (concaténées) |
| `QUANTITY` | `quantity` | Quantité |
| `UNIT` | `unit` | Unité de mesure (ex. 箱, 台, 项) |
| `UNIT_PRICE` | `unit_price` | Prix unitaire HT |
| `VAT_RATE` | `tax_rate` | Taux de TVA en % (généralement 6 %, 9 % ou 13 %) |
| `VAT` | `tax_amount` | Montant de TVA par ligne |
| `NET_AMOUNT` | `amount` | Total de la ligne HT |

## Règles de classification

DocBits détecte les documents China Fapiao en faisant correspondre le namespace XML et le `fapiao_type` :

| Type de document électronique | Modèle |
|--------------------------|---------|
| CHINA GENERAL VAT INVOICE | `urn:china:tax:fapiao:1.0` + `<fapiao_type>普通发票</fapiao_type>` |
| CHINA SPECIAL VAT INVOICE | `urn:china:tax:fapiao:1.0` + `<fapiao_type>专用发票</fapiao_type>` |
| CHINA E-FAPIAO | `urn:china:tax:fapiao:1.0` + `<fapiao_type>电子发票</fapiao_type>` |

L'élément racine est `<fapiao>` avec le namespace `urn:china:tax:fapiao:1.0`. La classification utilise le principe **premier résultat gagnant**, trié par longueur de motif (le plus long d'abord).

## Voir aussi

- [Formats eDocs, versions et guides par pays](README.md)
- [Documents électroniques pris en charge](./)
