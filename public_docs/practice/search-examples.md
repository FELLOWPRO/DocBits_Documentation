# 20 exemples de recherche

Utilisez Ctrl/Cmd + K pour les pages et le tableau de bord pour les documents. Combinez les filtres avec AND ou OR. Les champs extraits nécessitent la recherche plein texte.

[Recherche Rapide Globale](../end-user-and-partner-section/end-user-section/global-quick-search.md) · [Recherche rapide](../end-user-and-partner-section/end-user-section/dashboard/quick-search.md)

| # | Tâche | Recherche |
| --- | --- | --- |
| 1 | Nom de fichier | `filename=inv` |
| 2 | Nom de fichier · PDF | `filename:.pdf` |
| 3 | À valider | `status=ready_for_validation` |
| 4 | Erreur | `status=error` |
| 5 | Terminé | `status=finished` |
| 6 | Statut ≠ finished | `status!=finished` |
| 7 | Date · Aujourd’hui | `created_on=today()` |
| 8 | Date · ≥ −7 | `created_on>=today()-7` |
| 9 | Export | `status=exported` |
| 10 | À valider / Erreur | `status=ready_for_validation OR status=error` |
| 11 | Numéro de facture | `invoice_number=inv-4711` |
| 12 | Fournisseur | `supplier_name=Test` |
| 13 | Commande | `purchase_order=PO-45001234` |
| 14 | Montant > 5000 | `total_amount>5000` |
| 15 | Montant · 100–200 | `total_amount between 100 and 200` |
| 16 | Échéance < Aujourd’hui | `invoice_due_date<today()` |
| 17 | Avoir · is_edoc | `is_edoc=true AND sub_doc_type=CREDIT_NOTE` |
| 18 | Complet | `po_match_status=full_matched` |
| 19 | Partiel | `po_match_status=partial_matched` |
| 20 | Montant + Échéance | `total_amount>5000 AND invoice_due_date<today()` |

[Diagnostic par symptôme](diagnosis.md) · [Vérifier une facture en 5 minutes](invoice-check.md)
