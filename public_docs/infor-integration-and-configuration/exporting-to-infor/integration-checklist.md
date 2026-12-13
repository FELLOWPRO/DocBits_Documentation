# Liste de contrôle des intégrations LN et CSD

Utilisez-la avec les guides [LN](ln/README.md) et [CSD](csd/README.md) pour convenir du mapping et vérifier le résultat ERP.

## Consigner le périmètre

Documentez environnement, organisation/sous-organisation, société cible, interface, versions des mappings et responsables. Utilisez `<DOCBITS_ORG_ID>`, `<TARGET_COMPANY>`, `<SUPPLIER_ID>`, `<INVOICE_NUMBER>` et `<CORRELATION_ID>` dans les exemples partagés. Ces marqueurs ne sont pas un payload importable. Conservez données réelles et identifiants d’accès dans les dossiers protégés, sans les copier dans la documentation générale.

## Contrôler le mapping

| Domaine | Vérification |
| --- | --- |
| Fournisseur et société | Identifiant existant et même entité dans les deux systèmes ; sociétés financière/logistique LN correctes. |
| Routage | Organisation/sous-organisation et export corrects. Si des groupes de vendors CSD interviennent, définir leur correspondance et le traitement des valeurs non associées. |
| Identité et dates | Numéro, type, doublons et avoirs convenus. Comparer source, date interprétée et format sortant ; `03/04` est ambigu sans convention. |
| Montants | Devise, net, taxes, total, arrondis et change si nécessaire. |
| Taxes | Code, pays, base et montant dans les en-têtes/lignes réellement transmis, pas seulement affichés dans DocBits. |
| Commandes et coûts | Références complètes commande/ligne/réception, avec suffixes convenus. Pour les coûts : comptes, dimensions et processus sans commande. |
| IDM et résultat | Document, métadonnées et lien corrects ; fiche/statut ERP prouvant l’acceptation et corrélation des réponses. |

## Tests de réception

Testez hors production : facture avec commande valide ; facture sans commande si nécessaire ; plusieurs lignes de taxes le cas échéant ; fournisseur invalide ; rejet destinataire ; nouvel envoi corrigé sans doublon ; document IDM si inclus. Vérifiez les fiches ERP et conservez les résultats.

La création et modification depuis le portail nécessitent des tests séparés de création, changement, doublons et rejet. La réception des factures ne vérifie pas cette fonction.

## Diagnostic et traçabilité

Vérifiez environnement, endpoint, identifiants et droits. Si une taxe manque, suivez le payload et chaque transformation jusqu’à la validation ERP. Pour une date, comparez source, interprétation et export. Pour une commande, contrôlez références et import ; pour les coûts, le processus sans commande [CSD](csd/README.md#factures-sans-commande).

Suivez la même facture dans DocBits, ION et IDM si utilisés, puis la fiche ERP ou son rejet. Notez horodatage avec fuseau, version du mapping, corrélation et statut par système. Un succès HTTP ION ou une fiche IDM ne prouve pas l’acceptation ERP. Recherchez un enregistrement existant avant tout nouvel envoi et confirmez le retour configuré, sans supposer de callback automatique.

**Quelle connexion manque ?** · [Infor et export](../../practice/50-cases.md#set-7)
