# Votre première facture en 15 minutes

Utilisez un environnement de test sans approbation automatique, envoi ni export en production. Sans droit d’import, vérifiez hors ligne le fichier et les résultats enregistrés.

## 0–3 min · Kit de formation aux workflows

Téléchargez le kit de formation et ouvrez la facture d’exercice. Vérifiez le numéro et la devise. Cette facture fictive ne doit pas être payée.

**WF-TRAINING-001** · EUR · `training-invoice.pdf` · [Kit de formation aux workflows](../administration-and-setup/workflow/workflow-training-kit.md)

[Client · des factures manquent](50-cases.md#chat-1)

## 3–6 min · Importation Manuelle

Importez le PDF une seule fois dans l’organisation de test. Notez l’identifiant. Si le traitement tarde, consultez l’historique et recherchez le numéro avant tout nouvel import.

[Importation Manuelle](../end-user-and-partner-section/end-user-section/how-to-import-documents/manual-import.md) · [Statut des documents](../end-user-and-partner-section/end-user-section/dashboard/document-status.md) · [Flux du document](../end-user-and-partner-section/end-user-section/dashboard/document-flow.md)

[Consultant junior · configurer les avoirs](50-cases.md#chat-2)

## 6–10 min · Écran de validation

Comparez les deux lignes à l’original. En cas d’écart, vérifiez dans l’ordre le texte OCR, la correspondance des champs et la règle de validation.

| Lignes | Hors taxes | Taxe | Total |
| --- | --- | --- | --- |
| 10 × 100 + 5 × 100 | 1 500 EUR | 285 EUR | 1 785 EUR |

[Contrôle des champs d'en-tête : d'où viennent les données](../end-user-and-partner-section/end-user-section/validation-screen/header-field-check.md) · [Vérifications automatiques sur l'écran de validation](../end-user-and-partner-section/end-user-section/validation-screen/automatic-checks-on-the-validation-screen.md) · [Texte manquant dans l'extraction OCR](../end-user-and-partner-section/end-user-section/validation-screen/troubleshooting/missing-text-in-ocr-extraction.md)

[Consultant senior · vérifier une règle](50-cases.md#chat-3)

## 10–15 min · Cas Advanced : acheminement des factures

Consultez les réponses enregistrées. Les montants supérieurs à 1 000 EUR, dont celui de cette facture, sont soumis à vérification. La simulation ne prouve ni l’approbation ni la comptabilisation dans l’ERP.

[Administrateur de l’organisation · modifier l’extraction des codes QR](50-cases.md#chat-5)

[Cas Advanced : acheminement des factures](../administration-and-setup/workflow/advanced-workflow-case-study.md) · [Configurer et tester les approbations de factures](../administration-and-setup/settings/global-settings/document-types/more-settings/approval/README.md) · [Historique de l'approbation](../administration-and-setup/settings/global-settings/document-types/more-settings/approval/approval-history.md)

## Tests de recette

Validez la structure avant de tester la logique métier. Chaque cas JSON modifie séparément les données d’entrée. Vérifiez les sept résultats enregistrés avec le script fourni.

| JSON | EUR | Résultat attendu |
| --- | --- | --- |
| `above` | 1 785 | `REVIEW` |
| `below` | < 1 000 | `STANDARD` |
| `boundary` | 1 000 | `STANDARD` |
| `just-above` | 1 000.01 | `REVIEW` |
| `missing` · `invalid-number` | — | `DATA_ERROR` |
| `other-invoice` | — | `failed_condition` |

[Kit de formation aux workflows](../administration-and-setup/workflow/workflow-training-kit.md) · `python3 verify_results.py` · `acceptance-record-template.json`

Vidéo courte · [Valider un Workflow](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/v3/fr/965640b7c7fad209/index.html?v=short-workflow-validate) · [Sous-titres](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-validate/v1/fr.vtt)

* `00:00` · Valider vérifie la construction
* `00:16` · Un clic sur un message montre la carte
* `00:28` · Aucun message : Workflow valide
* `00:35` · Valider d'abord, puis tester

## Vérifier la destination après approbation

**M3** · Comparez société, numéro de facture, montant et réponse de la transaction. [Guide de diagnostic d'exportation de l'API M3](../overview-and-basics/faq/infor-m3-m3-integration/m3-api-export-diagnostic-guide.md)

**LN** · Contrôlez la correspondance des taxes et des lignes ainsi que le numéro externe. [Configuration LN](../infor-integration-and-configuration/exporting-to-infor/ln/ln-configuration.md)

**IDM** · Recherchez le document dans les archives par type et par clé. Sa présence ne prouve pas sa comptabilisation. [Exportation vers IDM](../infor-integration-and-configuration/exporting-to-infor/exporting-to-idm.md)

[Liste de contrôle des intégrations LN et CSD](../infor-integration-and-configuration/exporting-to-infor/integration-checklist.md) · [Mappage de l'exportation des documents](../infor-integration-and-configuration/exporting-to-infor/document-export-mapping.md)

Étape suivante · [50 cas pratiques par tâche](50-cases.md) · [Que voulez-vous faire dans DocBits ?](README.md)
