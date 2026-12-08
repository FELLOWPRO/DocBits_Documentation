# Portail fournisseurs et Infor CSD

L’[intégration de factures Infor CSD](../../../infor-integration-and-configuration/exporting-to-infor/csd/README.md) utilise des fournisseurs existants. Importer leurs données dans DocBits ou transmettre une facture ne crée ni ne modifie leur fiche ERP depuis le portail.

## Périmètre du modèle standard

Le [modèle M3](export-configuration-for-supplier-portal-for-m3.md) utilise des programmes MI tels que `CRS620MI` et les opérations M3. Il ne constitue pas un mapping prêt à l’emploi pour créer ou modifier des fournisseurs dans CSD. Une autre URL ou un mapping de factures ne remplace pas l’interface fournisseurs.

## Définir l’écriture dans l’ERP

Documentez et approuvez :

1. Société destinataire, transport et opérations de création/mise à jour prises en charge.
2. État de validation du portail déclenchant l’écriture et gestion des modifications ultérieures.
3. Mapping des identifiants, noms, adresses, contacts, taxes et paiements requis.
4. Système attribuant l’identifiant, règles de doublons et distinction création/mise à jour.
5. Réponse ERP, stockage de l’identifiant et rapprochement avec l’import habituel.
6. Erreurs, responsable de leur résolution et effet d’un échec sur la validation.

Testez une création, une modification ultérieure et un rejet hors production. Comparez la fiche ERP et le fournisseur DocBits. Tant que cette interface n’est pas convenue et validée, gérez le fournisseur dans l’ERP puis importez-le dans DocBits.
