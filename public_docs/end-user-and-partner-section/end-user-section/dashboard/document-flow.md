# Flux du document

Le flux du document montre l’ordre, le statut et la durée des étapes de traitement. L’exemple utilise une facture fictive.

## Ouvrir le flux

Le plus rapide : dans le menu **Actions** de la ligne du tableau de bord, choisissez **flux de documents**. L’entrée est affichée pour chaque document ; voir [Actions de ligne](row-actions.md). Vous pouvez aussi ouvrir le flux depuis l’écran de validation, comme décrit ci-dessous.

Recherchez le document dans le tableau de bord. Les valeurs des documents sont masquées.

<figure><img src="../../../.gitbook/assets/s150-document-flow-dashboard-menu-fr.png" alt="Recherche du document fictif dans le tableau de bord ; les valeurs sont masquées."><figcaption><p>Recherche du document fictif dans le tableau de bord ; les valeurs sont masquées.</p></figcaption></figure>

Ouvrez la validation des champs, puis le menu d’options de la barre droite pour consulter le flux du document.

<figure><img src="../../../.gitbook/assets/s150-document-flow-validation-menu-fr.png" alt="Menu d’options de validation permettant d’ouvrir le flux du document."><figcaption><p>Menu d’options de validation permettant d’ouvrir le flux du document.</p></figcaption></figure>

## Lire les étapes

Chaque carte représente une étape, comme l’import, l’OCR, la classification ou l’extraction des champs. Suivez leur numérotation.

<figure><img src="../../../.gitbook/assets/s150-document-flow-overview-fr.png" alt="Étapes de traitement d’une facture fictive ; les codes techniques restent inchangés."><figcaption><p>Étapes de traitement d’une facture fictive ; les codes techniques restent inchangés.</p></figcaption></figure>

Les identifiants techniques comme `DOCUMENT_IMPORTED` et `COMPLETE` restent inchangés. `COMPLETE` indique une étape terminée.

## Consulter les détails

Sélectionnez une carte pour consulter ses détails et journaux disponibles.

| Détail | Signification |
| --- | --- |
| Module | Composant de traitement de l’étape |
| Statut | État actuel de cette étape |
| Durée | Temps de traitement enregistré |
| Journaux | Messages techniques disponibles |

Examinez les messages d’une étape en attente ou en échec avant de relancer le traitement. Certains titres de diagnostic peuvent rester en anglais dans le produit.

Les détails de chaque étape présentent le composant de traitement, le statut, la durée et les journaux techniques disponibles.

**Où voir la dernière étape du traitement ?** · [Import et recherche](../../../practice/50-cases.md#set-1)
