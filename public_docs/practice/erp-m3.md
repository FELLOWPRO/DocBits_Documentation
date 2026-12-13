# Infor M3 · Configuration et recette

Pour ION, vérifiez le point de connexion et la division cible. Pour l’API, comparez la première ligne rejetée au mapping et à la réponse M3.

[M3](../infor-integration-and-configuration/exporting-to-infor/m3/README.md)

1. **Périmètre** — Définissez l’organisation de test, les rôles et les critères mesurables. Testez aussi un refus d’accès avec un compte standard. [Configuration et recette](implementation.md)
2. **Données de base** — Comparez le fournisseur et la ligne de commande aux données de base. Associez numéro, devise et taxe aux champs cibles. [M3](../infor-integration-and-configuration/importing-customer-master-data/m3/README.md)
3. **Correspondance** — `inv-4711` → `PO-45001234` → 3 000,00 EUR · [M3](../infor-integration-and-configuration/exporting-to-infor/m3/README.md) · [Vérifier une facture en 5 minutes](invoice-check.md)
4. **Test** — Testez un cas conforme et un écart. Notez les valeurs attendues et obtenues et l’identifiant externe. En cas d’échec, arrêtez et rétablissez la dernière configuration validée. [Automatisation des Tests de Factures avec DocBits](../end-user-and-partner-section/partner-section/invoice-automation-testing-with-docbits.md) · [Guide de diagnostic d'exportation de l'API M3](../overview-and-basics/faq/infor-m3-m3-integration/m3-api-export-diagnostic-guide.md)

Comparez la cible, l’heure et l’identifiant externe avant tout nouvel envoi. [Flux du document](../end-user-and-partner-section/end-user-section/dashboard/document-flow.md)
