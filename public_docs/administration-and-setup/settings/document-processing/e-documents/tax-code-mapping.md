# Associer les catégories de TVA des factures électroniques aux codes ERP

Une facture électronique peut contenir une catégorie de TVA comme **S** au lieu du code fiscal de l'ERP. La **correspondance des codes fiscaux** définit la conversion prévue. Elle est distincte de la modification des montants fiscaux et des règles de validation des factures électroniques.

<figure><img src="../../../../.gitbook/assets/edoc-tax-mapping-page-20261207-fr.png" alt="La page Cartographie du code fiscal avec le bouton Ajouter une cartographie et un tableau vide"><figcaption><p>Cartographie du code fiscal avec un tableau vide. Les entrées sont ajoutées avec Ajouter une cartographie.</p></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/edoc-tax-mapping-form-20261207-fr.png" alt="La boîte de dialogue Ajouter un mappage des codes fiscaux avant l'enregistrement d'une entrée"><figcaption><p>Le formulaire avant l'enregistrement d'une entrée.</p></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/edoc-tax-mapping-category-20261207-fr.png" alt="La liste des dix catégories de TVA des factures électroniques ouverte dans la boîte de dialogue"><figcaption><p>La liste fixe des catégories de TVA.</p></figcaption></figure>

## Avant de commencer

Vous devez disposer des droits d'administrateur ; la page n'est pas accessible aux autres utilisateurs. Les modifications ne s'appliquent qu'à l'organisation courante. Préparez le pays fiscal, la catégorie de TVA et le taux des factures concernées, ainsi que le code fiscal ERP convenu avec votre administrateur ERP.

## Ajouter une correspondance

1. Ouvrez **Paramètres → Traitement des documents → Documents électroniques → Cartographie du code fiscal**. Le tableau répertorie les entrées existantes avec les colonnes **Pays fiscal**, **Catégorie de TVA sur les factures électroniques**, **Taux d'imposition (%)**, **Code fiscal ERP**, **Sous-organisations** et **Actif**. Un tableau vide n'affiche que la ligne d'en-tête.
2. Choisissez **Ajouter une cartographie**.
3. Saisissez le **Pays fiscal** avec son code ISO à deux lettres, par exemple `DE`. Le champ est obligatoire.
4. Sélectionnez la **Catégorie de TVA sur les factures électroniques** (par défaut **S — Standard rate**). La liste est fixe et contient les dix catégories ci-dessous. Elles ont des significations différentes ; ne les interchangez pas pour contourner une erreur.
5. Saisissez éventuellement le **Taux d'imposition (%)**. Laissez le champ vide pour accepter tous les taux de cette catégorie.
6. Saisissez le **Code fiscal ERP**. Laissez-le vide pour autoriser explicitement l'export de la catégorie brute sans modification ; utilisez-le seulement si la destination accepte la catégorie. Ces entrées apparaissent avec un badge orange **allowed unmapped**.
7. Sélectionnez éventuellement une des **Sous-organisations** (sélection unique). Laissez le champ vide pour appliquer la correspondance à toute l'organisation. Pour plusieurs sous-organisations, créez une entrée pour chacune.
8. Choisissez **Ajouter** (ou **Annuler** pour fermer la boîte de dialogue sans rien enregistrer). Les nouvelles entrées sont toujours actives ; la colonne **Actif** est en lecture seule (coche verte).
9. Testez une facture électronique représentative avec une destination d'export contrôlée, et testez aussi une correspondance absente pour vérifier le cas d'échec.

| Code | Signification |
|---|---|
| S | Taux normal |
| AA | Taux réduit |
| Z | Taux zéro |
| E | Exonéré de taxe |
| AE | Autoliquidation de la TVA |
| K | Exonéré intracommunautaire |
| G | Exportation hors UE |
| O | Hors champ de la taxe |
| L | Îles Canaries (IGIC) |
| M | Ceuta/Melilla (IPSI) |

Les libellés des catégories s'affichent en anglais dans toutes les langues de l'interface.

Par exemple, une facture allemande avec la catégorie `S` et le taux `19` exige le code ERP configuré pour ce cas. Prenez le code réel dans la configuration de votre ERP ; un code de démonstration n'est pas une valeur de production par défaut.

## Règles de saisie

* Le pays fiscal doit comporter exactement deux lettres.
* Le code fiscal ERP peut comporter 50 caractères au maximum et ne doit pas contenir de tiret bas (`_`).
* Il ne peut exister qu'une seule entrée active pour la même combinaison de pays, de catégorie, de taux et de sous-organisation. Sinon, DocBits refuse l'entrée avec le message « An active mapping with this key already exists ».

## Quelle entrée est utilisée

Lorsque plusieurs entrées correspondent à une ligne de facture, la plus spécifique l'emporte : une entrée pour la sous-organisation prévaut sur une entrée valable pour toute l'organisation, et une entrée avec un taux exact prévaut sur une entrée valable pour la catégorie seule. Si deux entrées sont aussi spécifiques l'une que l'autre, la correspondance est ambiguë et l'export s'arrête avec une erreur ; évitez donc les entrées qui se chevauchent.

## Ce qui se passe à l'export

Avant un export, DocBits remplace les catégories de TVA brutes (comme `S` ou `Z`) dans les champs de code fiscal et dans les colonnes fiscales des tableaux par le code fiscal ERP associé. Si une catégorie n'a pas d'entrée, l'export s'arrête avec une erreur au lieu d'envoyer un code fiscal non valide à l'ERP. Une entrée avec un code ERP vide laisse passer la catégorie brute. Les modifications ne s'appliquent qu'aux exports ultérieurs ; les exports précédents ne sont pas modifiés.

## Modifier ou supprimer une correspondance

Les entrées ne peuvent pas être modifiées. Pour en changer une, supprimez-la avec l'icône de corbeille rouge dans la dernière colonne (confirmez la boîte de dialogue), puis ajoutez-la de nouveau. La suppression est définitive et n'affecte que les exports futurs.

## Résoudre une erreur

En cas d'erreur de correspondance absente, comparez le pays, la catégorie, le taux et la sous-organisation de la facture avec vos entrées. Vérifiez la réponse de l'intégration avant de répéter un export dont le résultat côté destination est incertain.

Voir [Validation des factures électroniques](validation-rules/README.md) et [Exportation](../export/README.md).
