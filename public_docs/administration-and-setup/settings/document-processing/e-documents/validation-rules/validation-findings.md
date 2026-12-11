# Codes du rapport de validation

Recherchez le code dans le rapport et ouvrez la ligne indiquée du XML. Commencez par les erreurs de lecture, car elles peuvent empêcher les contrôles suivants.

[Rapport de validation](validation-report.md)

## Fichier et pièce jointe XML

| Code | Marche à suivre |
| --- | --- |
| `PDF-UNREADABLE` | Ouvrez le PDF original. S’il est endommagé, demandez un nouvel exemplaire. |
| `PDFA-NOT-A3` | Vérifiez la version PDF/A. Au besoin, demandez un export PDF/A-3. |
| `FX-AF-MISSING` | Demandez au fournisseur de recréer le PDF en y intégrant le XML de facture. |
| `XML-PARSE` | Vérifiez la ligne et la colonne. Demandez la correction des balises XML incorrectes. |
| `XSD-VALIDATION-ERROR` | La structure ne respecte pas le schéma. Transmettez le nom de l’élément et son chemin XML au fournisseur. |

## Version et contrôles effectués

| Code | Marche à suivre |
| --- | --- |
| `VAL-VERSION-NOT-ALLOWED` | Comparez la version déclarée aux versions acceptées pour ce type de document. |
| `VAL-PROFILE-NOT-ALLOWED` | Vérifiez le profil ZUGFeRD ou Factur-X avec votre administrateur. |
| `VAL-VERSION-NO-BUNDLE` | Les règles de cette version manquent. DocBits n’a vérifié ni le schéma ni les règles métier. Cela peut arriver avec XRechnung 4.0 Preview. |
| `VAL-FORMAT-UNSUPPORTED` | Aucun jeu de règles ne correspond au format. Ce seul constat ne bloque pas la facture. Consultez votre administrateur. |
| `VAL-RULES-NOT-CHECKED` | Aucune règle métier n’a pu être appliquée. Indiquez à votre administrateur le format, le profil et l’heure du contrôle. |

## Identifiants et montants

| Code | Marche à suivre |
| --- | --- |
| `BR-CO-26` | Demandez un identifiant du vendeur dans le XML (BT-29, BT-30 ou BT-31). |
| `BR-DE-15` | La référence de l’acheteur (BT-10) manque. Communiquez au fournisseur la référence convenue. |
| `VAL-BUYER-REFERENCE-MISSING` | Votre organisation exige la référence pour ce format. Vérifiez le choix dans l’assistant. |
| `VAL-AMOUNT-SUM-MISMATCH` | Comparez le total au montant calculé et vérifiez la tolérance d’arrondi. |

## Coordonnées bancaires et TVA

| Code | Marche à suivre |
| --- | --- |
| `VAL-IBAN-CHECKSUM` | La clé de contrôle est incorrecte. Demandez au fournisseur de vérifier l’IBAN. |
| `VAL-IBAN-COUNTRY-NOT-ALLOWED` | Comparez le préfixe de l’IBAN à la restriction de pays. |
| `VAL-BIC-MISSING` | Le BIC requis pour ce virement manque. Vérifiez le mode de paiement. |
| `VAL-BIC-INVALID` | Demandez au fournisseur de vérifier le format du BIC. |
| `VAL-VAT-REVERSE-CHARGE-NOT-ACCEPTED` | Vérifiez si vous acceptez l’autoliquidation (`AE`). |
| `VAL-VAT-INTRA-COMMUNITY-NOT-ACCEPTED` | Revoyez le réglage pour les livraisons intracommunautaires (`K`). |

Après un changement de configuration, relancez le traitement. Si le fournisseur a corrigé la facture, traitez le nouveau fichier comme un document distinct.

[Étape suivante et rejet d'un document](validation-next-step-and-reject.md)
