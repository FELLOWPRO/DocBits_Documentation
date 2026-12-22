# Vérifier une facture en 5 minutes

Utilisez une organisation de test sans approbation automatique, envoi ni export en production. Sans accès, vérifiez le PDF hors ligne.

{% file src="../.gitbook/assets/transformation-training-invoice-fr-20261028.pdf" %}

[Réception](../end-user-and-partner-section/end-user-section/how-to-import-documents/manual-import.md) → [Traitement](../end-user-and-partner-section/end-user-section/dashboard/document-status.md) → [Contrôle](../end-user-and-partner-section/end-user-section/validation-screen/README.md) → [Commande](../end-user-and-partner-section/end-user-section/purchase-order-matching/README.md) → [Approbation](../end-user-and-partner-section/end-user-section/approve-or-reject-invoices.md) → [Export](../administration-and-setup/settings/document-processing/export/README.md)

## 0–1 min · [Importation Manuelle](../end-user-and-partner-section/end-user-section/how-to-import-documents/manual-import.md)

Importez une seule fois et notez l’identifiant du document. En cas de délai, consultez d’abord l’historique. [Flux du document](../end-user-and-partner-section/end-user-section/dashboard/document-flow.md)

## 1–3 min · [Écran de validation](../end-user-and-partner-section/end-user-section/validation-screen/README.md)

Comparez les deux lignes à l’original. Enregistrez les corrections et rouvrez la facture.

**Attendu** · `001` 10 × 200 + `002` 5 × 100 = 2 500 EUR

| Numéro de facture | Commande | Net | Taxe | Total |
| --- | --- | --- | --- | --- |
| `inv-4711` | `PO-45001234` | 2 000 + 500 | 500,00 | **3 000,00 EUR** |

## 3–5 min · [Écran de Correspondance des Bons de Commande](../end-user-and-partner-section/end-user-section/purchase-order-matching/README.md)

Vérifiez le numéro, l’unité et la réception. Modifiez une seule valeur à la fois.

| Commande · 001 | Exemple · 10 × 200 EUR | Résultat |
| --- | --- | --- |
| Quantité | 11 × 200 | +200 |
| Prix | 10 × 205 | +50 |
| Livraison partielle | 6 × 200 | 1 200 · 4 × 200 = 800 ouvert |
| Remise | 2 000 − 5 % | 1 900 (−100) |
| Tolérance ±20 | 2 025 − 2 000 | +25 > 20 → Contrôle |

## [Approuver ou rejeter une facture](../end-user-and-partner-section/end-user-section/approve-or-reject-invoices.md) → ERP

Vérifiez qui doit approuver. Pour un export de test configuré, comparez l’identifiant externe dans la cible. Prévoyez le délai de traitement en plus.

[Historique de l'approbation](../administration-and-setup/settings/global-settings/document-types/more-settings/approval/approval-history.md) · [Diagnostic par symptôme](diagnosis.md) · [Votre première facture en 15 minutes](first-invoice.md)
