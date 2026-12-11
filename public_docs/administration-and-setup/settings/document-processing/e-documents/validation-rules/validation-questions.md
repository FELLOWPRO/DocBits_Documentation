# Les douze questions de l’assistant de validation

Dans **Configuration de la validation**, choisissez **Modifier les réponses**, puis **Personnalisation**. L’assistant part du profil B2B national. Voici les décisions à prendre.

[Configuration de la validation et versions acceptées](validation-setup.md)

## Formats acceptés

| Question | Effet de votre choix |
| --- | --- |
| 1. Quelles versions de XRechnung acceptez-vous ? | Sélectionnez les versions de vos fournisseurs. Si la version est exclue, la validation s’arrête avant le contrôle du schéma. |
| 2. Quels profils acceptez-vous ? | MINIMUM et BASIC WL ne contiennent pas de lignes de facture. Vérifiez si votre ERP en a besoin. |
| 3. Autorisez-vous PDF/A-1 et PDF/A-2 ? | DocBits attend un PDF/A-3. Si vous autorisez les versions antérieures, `PDFA-NOT-A3` devient un avertissement et le contrôle du XML se poursuit. |

## Coordonnées bancaires

| Question | Effet de votre choix |
| --- | --- |
| 4. Acceptez-vous les factures sans IBAN ? | Certains renseignements de paiement manquants (`BR-50`) déclenchent un avertissement. DocBits vérifie toujours la clé d’un IBAN fourni. |
| 5. Acceptez-vous uniquement les IBAN allemands ? | Avec cette restriction, tout préfixe autre que DE entraîne une erreur. |
| 6. Le BIC est-il obligatoire pour un virement ? | Si oui, un BIC absent ou incorrect entraîne une erreur. Sinon, seul un BIC mal formé déclenche un avertissement. |

## TVA et arrondis

| Question | Effet de votre choix |
| --- | --- |
| 7. Acceptez-vous l’autoliquidation de la TVA ? | Si vous refusez, la catégorie `AE` entraîne une erreur. |
| 8. Acceptez-vous les livraisons intracommunautaires ? | Si vous refusez, la catégorie `K` entraîne une erreur. La correspondance avec le code ERP intervient à l’export. |
| 9. Quel écart d’arrondi acceptez-vous ? | À 0,00 €, les règles habituelles s’appliquent. À 0,01 € ou 0,05 €, DocBits applique la tolérance aux montants qu’il peut recalculer pour la TVA, le total TTC et le solde dû. |

Pour un total calculé de 119,00 € et une tolérance de 0,01 €, 119,01 € reste dans la limite. À 119,02 €, DocBits signale `VAL-AMOUNT-SUM-MISMATCH`. Les règles `BR-CO-14`, `BR-CO-15` et `BR-CO-16` ne deviennent des avertissements que si le total correspondant a pu être recalculé.

[Associer les catégories de TVA des factures électroniques aux codes ERP](../tax-code-mapping.md)

## Référence et traitement des erreurs

| Question | Effet de votre choix |
| --- | --- |
| 10. Quand exigez-vous la référence de l’acheteur (BT-10) ? | Si elle est facultative, `BR-DE-15` devient un avertissement. Elle est obligatoire par défaut pour XRechnung. Vous pouvez l’exiger pour tous les formats contrôlés. Les administrations allemandes utilisent souvent leur Leitweg-ID. |
| 11. Que faire en cas d’erreur ? | Le rejet active le blocage. Si vous poursuivez, le rapport conserve les erreurs. La journalisation seule les transforme en avertissements sauf si le contrôle a dû s’arrêter. Elle ne bloque aucune facture et n’avertit pas le fournisseur. |
| 12. Faut-il avertir le fournisseur ? | Vérifiez cette option même si le blocage est désactivé. Choisissez l’agent chargé de chaque anomalie dans **Actions**. |

L’assistant conserve les niveaux de gravité modifiés manuellement. Avant d’enregistrer, vérifiez les versions, les profils, le blocage et les notifications. Les rapports existants restent inchangés.

[Gravité des règles](validation-rule-severities.md) · [Routage des notifications](../notification-routing.md)
