# Certificats d’analyse dans le tableau de bord COA

Vous recherchez un certificat d’analyse (COA) précis ? Le tableau de bord COA rassemble les certificats de votre organisation auxquels vous avez accès. Utilisez l’identifiant du document pour retrouver le certificat et vérifier ses données.

## Vérifier l’accès

Votre organisation doit avoir activé le paramètre `COA_DASHBOARD`. Si l’entrée manque ou qu’un message remplace la liste, demandez à votre administrateur de vérifier l’activation et vos droits d’accès. Au besoin, consultez le [support technique](technical-support-in-docbits/README.md).

<figure><img src="../../.gitbook/assets/diagnostic-coa-fr-20261231.png" alt="Message « Action non autorisée » à l’ouverture du tableau de bord COA"><figcaption><p>Ce message apparaît lorsque l’accès est bloqué. Le bouton à gauche permet de revenir au tableau de bord général.</p></figcaption></figure>

## Rechercher un certificat

1. Saisissez l’identifiant du document. La liste évolue au fil de la saisie et toute nouvelle recherche revient à la première page.
2. Cliquez sur l’icône des curseurs à côté du champ de recherche pour filtrer les résultats par statut. Effacez les filtres dans ce menu ou sélectionnez le compteur total au-dessus de la liste pour retrouver tous les certificats.
3. Le bouton d’actualisation à côté des paramètres de colonnes recharge la liste avec les filtres actifs. Les commandes sous le tableau permettent de changer de page et d’afficher 10, 20, 25 ou 50 documents par page.

## Lire les colonnes

Le tableau décrit un **exemple fictif**. Les noms des champs permettent de repérer les colonnes correspondantes.

| Champ | Signification | Exemple |
| --- | --- | --- |
| `Document_id` | Identifiant unique du certificat | COA-001 |
| `Status` | État du traitement affiché sur une pastille de couleur | En cours de vérification |
| `Filename` | Nom du fichier importé | Echantillon-001.pdf |
| `Created_on` | Date et heure de création | 12/10/2026 à 09 h 30 |
| `Sub_org_name` | Sous-organisation de rattachement | Laboratoire Nord |

Triez la liste avec les flèches des en-têtes. Faites glisser les colonnes pour les réorganiser. DocBits mémorise leur position pour chaque compte. L’icône des colonnes à côté de la recherche permet d’[afficher ou de masquer des colonnes](dashboard/change-document-columns.md).

## Vérifier le document

Cliquez sur la ligne correspondante. Sur l’[écran de validation](validation-screen/README.md) à l’adresse `/certificate-of-analysis/:id`, vous pouvez vérifier les valeurs extraites, associer des codes-barres aux champs, puis enregistrer ou exporter le document.

Consultez également la [présentation du tableau de bord](dashboard/README.md) et le [filtrage des documents](dashboard/filtering-documents.md).
