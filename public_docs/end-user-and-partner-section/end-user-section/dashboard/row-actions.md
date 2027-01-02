---
description: "Référence de toutes les actions de ligne du tableau de bord : l’icône de doublons et chaque entrée du menu Actions, avec leur objet, leur effet, leur visibilité et leurs risques."
---

# Actions de ligne

La colonne **Actions** du tableau de bord contient deux éléments pour chaque document : une icône qui signale d’éventuels doublons et le menu **Actions** à trois points. Cette page explique chaque entrée : à quoi elle sert, ce qu’elle fait exactement au document, qui la voit et à quoi il faut faire attention.

Les entrées affichées dépendent de vos autorisations, du statut du document, des réglages de votre organisation et des modules actifs. Une entrée qui ne s’applique pas à un document n’est pas affichée. Si une entrée attendue est absente, vérifiez d’abord les conditions du tableau ci-dessous, puis demandez à votre administrateur.

<!-- screenshots pending: duplicate panel, restart workflows confirmation, workflow log panel, e-invoice download options -->

<figure><img src="../../../.gitbook/assets/row-actions-menu-0101-fr.png" alt="Menu des actions pour une facture PDF à valider" width="248"><figcaption><p>Ouvrez les trois points de la ligne. Dix actions sont disponibles pour cette facture. Les actions liées aux workflows dépendent des conditions décrites plus bas.</p></figcaption></figure>

## Toutes les entrées en un coup d’œil

| Entrée | Effet | Affichée lorsque |
| --- | --- | --- |
| Icône de doublons (orange) | Ouvre le panneau des doublons pour comparer les documents associés. Ne modifie rien. | Le document a des doublons possibles. |
| **Valider** | Ouvre le document dans l’écran de validation. | Vous pouvez modifier le document et il n’est ni en cours de traitement, ni dans un workflow, ni en redémarrage, ni terminé, ni en statut d’erreur, ni en attente de confirmation de qualité. |
| **Attribuer à** | Attribue le document à un utilisateur ou à un groupe. | Vous pouvez mettre le document à jour, il n’est ni terminé, ni dans un workflow, ni en cours de traitement ou de redémarrage, et le réglage **Attribuer à** vous y autorise. |
| **flux de documents** | Affiche les étapes de traitement sous forme de cartes numérotées. | Toujours. |
| **Télécharger** | Enregistre le fichier d’origine. | Vous pouvez consulter le document et il n’est ni en cours de traitement ni en redémarrage. |
| **Télécharger les fichiers de prévisualisation** | Enregistre le PDF d’aperçu lisible d’un document électronique. | Le document possède un fichier d’aperçu. |
| **Redémarrer** | Traite à nouveau le document à partir du fichier d’origine. Supprime les données extraites. | Administrateurs, ou utilisateurs autorisés par le réglage **Redémarrer**, selon le statut. |
| **Redémarrer avec les pages** | Comme **Redémarrer**, mais limité aux premières pages. | Comme **Redémarrer**, mais pas tant que le document attend une confirmation de qualité. |
| **Redémarrer les flux de travail** | Relance les workflows du statut actuel. Conserve toutes les données. | Administrateurs, workflows activés, et seulement pour certains statuts. |
| **Registres des documents** | Affiche l’historique enregistré du document. | Toujours. |
| **Journaux de flux de travail** | Affiche les exécutions de workflow du document. | Administrateurs, workflows activés. |
| **Journaux d'exécution des règles** | Affiche ce que les règles ont fait du document. | Administrateurs, et le type de document utilise une fonction de règles. |
| **Analyser** | Ouvre l’analyse du document par l’assistant. | L’**Assistant de validation** est activé. |
| **Supprimer** | Supprime le document après confirmation. | Vous pouvez le supprimer et il n’est ni terminé, ni exporté, ni dans un workflow, ni en cours de traitement ou de redémarrage. |

D’autres entrées n’apparaissent que dans des situations particulières, voir [Entrées conditionnelles](#entrees-conditionnelles).

## Afficher les doublons (icône orange)

**Objet :** savoir si un document a déjà été importé ou saisi auparavant.

L’icône orange de doublons apparaît à côté du menu Actions d’un document qui a des doublons possibles. Son infobulle indique **Afficher les factures en double**. Sélectionnez-la pour ouvrir le panneau des doublons sous le tableau et comparer les documents associés. L’icône n’affiche qu’une information et ne modifie aucun document.

La manière dont DocBits détecte les doublons se règle par type de document, voir [Détection des doublons](../../../administration-and-setup/settings/global-settings/document-types/more-settings/duplicate-document-handling.md). L’icône est un contrôle différent du point d’exclamation rouge placé derrière le menu, qui signale que le document doit être redémarré.

<figure><img src="../../../.gitbook/assets/row-actions-dup-0102-fr.png" alt="Volet de détection des documents en double avec le nom du fichier, le nombre de pages, la date d’importation et le statut" width="610"><figcaption><p>Comparez le fichier proposé au document sélectionné. La présence d’un résultat ne suffit pas à confirmer un doublon.</p></figcaption></figure>

## Valider

**Objet :** vérifier et corriger le document.

**Valider** ouvre le document dans l’écran de validation, exactement comme si vous sélectionniez sa ligne. L’entrée s’affiche lorsque vous pouvez modifier le document et que son statut le permet. Elle n’est pas proposée pour les documents en cours de traitement, dans un workflow, en redémarrage, terminés, en statut d’erreur ou en attente de confirmation de qualité.

## Attribuer à

**Objet :** confier un document à la personne ou à l’équipe qui doit le traiter.

**Attribuer à** ouvre une boîte de dialogue. Sélectionnez éventuellement d’abord une sous-organisation, choisissez si le document va à un **User** ou à un **Group**, puis sélectionnez l’utilisateur ou le groupe et confirmez. La liste est ensuite actualisée.

Vous voyez l’entrée si vous pouvez mettre le document à jour, si le document n’est ni terminé, ni dans un workflow, ni en cours de traitement ou de redémarrage, et si le réglage **Attribuer à** de votre organisation vous y autorise : **Uniquement pour les Admin** (administrateurs seulement, valeur par défaut) ou **Tous les utilisateurs**. Voir [Paramètres du tableau de bord](../../../administration-and-setup/settings/global-settings/dashboard/README.md).

<figure><img src="../../../.gitbook/assets/row-actions-assign-0101-fr.png" alt="Choix de la sous-organisation et du destinataire" width="400"><figcaption><p>Dans la fenêtre « Assigner à », choisissez un utilisateur ou un groupe. Vérifiez le destinataire avant d’enregistrer.</p></figcaption></figure>

## flux de documents

**Objet :** comprendre par quelles étapes de traitement un document est passé et où il est bloqué.

**flux de documents** est disponible pour chaque document et ouvre l’historique de traitement sur sa propre page, sous forme de cartes numérotées indiquant le module, le statut, la durée et les journaux de chaque étape. Voir [Flux du document](document-flow.md) pour savoir comment lire les cartes.

<figure><img src="../../../.gitbook/assets/row-actions-flow-0101-fr.png" alt="Statistiques du traitement de la facture" width="320"><figcaption><p>Sur 15 étapes, 12 sont terminées et 3 sont en attente. La progression est donc de 80 %.</p></figcaption></figure>

## Télécharger

**Objet :** récupérer le fichier d’origine.

**Télécharger** enregistre le fichier d’origine du document. L’entrée s’affiche si vous pouvez consulter le document et s’il n’est ni en cours de traitement ni en redémarrage. D’autres entrées, comme **Download ZUGFeRD**, **Download Peppol** ou **Download annotated**, n’apparaissent que lorsque le document existe dans ce format ; voir [Entrées conditionnelles](#entrees-conditionnelles).

## Télécharger les fichiers de prévisualisation

**Objet :** lire un document électronique (par exemple une facture électronique) sous une forme lisible.

**Télécharger les fichiers de prévisualisation** enregistre le PDF d’aperçu lisible que DocBits a créé pour un document électronique. L’entrée n’est affichée que pour les documents qui possèdent un tel fichier d’aperçu ; les documents numérisés ou les PDF simples n’en ont normalement pas.

<figure><img src="../../../.gitbook/assets/row-actions-xml-0102-fr.png" alt="Menu des actions d’une facture XML avec deux options de téléchargement" width="304"><figcaption><p>« Télécharger » enregistre le fichier XML d’origine. Pour lire la facture au format PDF, choisissez « Télécharger les fichiers de prévisualisation ».</p></figcaption></figure>

## Redémarrer

**Objet :** traiter à nouveau un document depuis le début, par exemple après avoir modifié des réglages qui influencent l’extraction, ou lorsque le traitement s’est terminé par une erreur.

**Redémarrer** traite à nouveau le document à partir du fichier d’origine. DocBits supprime les données extraites, le statut de rapprochement des commandes, les avertissements, l’attribution de groupe et le journal d’export du document, puis relance l’ensemble du traitement. Les corrections que vous avez apportées ne sont pas conservées.

**Qui voit l’entrée :** les administrateurs, ou d’autres utilisateurs si le réglage **Redémarrer** de l’organisation le permet (**Uniquement pour les Admin**, **Uniquement Admin et Attribué**, **Tous les utilisateurs**) et s’ils peuvent mettre le document à jour. Pour les utilisateurs non administrateurs, le statut doit être **Prêt pour la validation**, un statut d’erreur ou **Erreur d'exportation**, ou le document est signalé comme nécessitant un redémarrage. Les documents terminés ne peuvent pas être redémarrés.

**Limites :** un document déjà en cours de traitement ne peut pas être redémarré, sauf s’il est signalé comme nécessitant un redémarrage. Si votre organisation verrouille les documents terminés, un document verrouillé est refusé. Un document en attente de confirmation de qualité est seulement confirmé, il n’est pas extrait à nouveau.

{% hint style="warning" %}
Redémarrer supprime les données extraites et vos corrections. Consultez d’abord les messages de traitement (voir [Flux du document](document-flow.md)) et utilisez plutôt [Redémarrer les flux de travail](#redemarrer-les-flux-de-travail) si seuls les workflows doivent être relancés.
{% endhint %}

## Redémarrer avec les pages

**Objet :** ne traiter que les premières pages d’un document très long, ou toutes les pages d’un document qui a été tronqué.

**Redémarrer avec les pages** fait la même chose que **Redémarrer**, mais demande d’abord combien de pages traiter. Sélectionnez **Toutes les pages** pour traiter tout le fichier. Si vous choisissez **Gamme de**, indiquez la dernière page dans le champ de droite. Le traitement commence toujours à la page 1 et se termine par défaut à la page 5. Cliquez sur **Redémarrer**. Le document est traité à nouveau à partir du fichier d’origine, avec uniquement les pages jusqu’à ce nombre. La limite est enregistrée avec le document : les redémarrages simples suivants la conservent jusqu’à ce que vous choisissiez **Toutes les pages**. Les valeurs non valides sont refusées.

Les mêmes règles de visibilité que pour **Redémarrer** s’appliquent, et l’entrée n’est pas disponible tant qu’un document attend une confirmation de qualité. Le même avertissement sur les données supprimées s’applique.

<figure><img src="../../../.gitbook/assets/row-actions-range-0101-fr.png" alt="Plage limitée à la première page" width="420"><figcaption><p>La plage commence toujours à la page 1. Pour traiter uniquement cette page, saisissez 1 dans le champ de droite.</p></figcaption></figure>

<figure><img src="../../../.gitbook/assets/row-actions-all-0101-fr.png" alt="Toutes les pages sélectionnées" width="420"><figcaption><p>Sélectionnez toutes les pages pour lever la limite précédente au prochain redémarrage.</p></figcaption></figure>

## Redémarrer les flux de travail

**Objet :** relancer les workflows d’un document sans l’extraire à nouveau.

**Redémarrer les flux de travail** conserve les données saisies telles quelles. Les workflows qui correspondent au statut actuel du document sont relancés. Une boîte de dialogue de confirmation indique combien de documents sont concernés ; ensuite, un message indique combien de workflows ont démarré, ont été ignorés ou ont échoué. Un document est compté comme échoué si aucun workflow n’a pu s’exécuter, par exemple lorsqu’un délai d’attente ou une limite d’exécution s’applique.

L’entrée est affichée aux administrateurs si les workflows sont activés, et uniquement pour les documents qui attendent une vérification ou une approbation, qui ont été rejetés ou qui sont en statut d’erreur. Les documents exportés sont volontairement exclus afin d’éviter un double export. Les résultats apparaissent dans les [Journaux de flux de travail](../../../administration-and-setup/workflow/workflow-logs.md).

Sous **Tous les flux de travail correspondants**, décochez les flux que vous ne souhaitez pas relancer. Vérifiez le nombre de flux indiqué sur le bouton avant de confirmer. Cliquez sur **Annuler** pour fermer la fenêtre sans relancer de flux.

<figure><img src="../../../.gitbook/assets/row-actions-bulk-0102-fr.png" alt="Deux flux sélectionnés pour une facture, « Approbation de facture » et « Vérifier l’échéance »" width="560"><figcaption><p>Dans cet exemple, le chiffre 1 dans la question désigne le document sélectionné. Le chiffre 2 sur le bouton indique combien de flux vont redémarrer.</p></figcaption></figure>

## Registres des documents

**Objet :** voir ce qui est arrivé à un document et qui a modifié son statut.

**Registres des documents** ouvre une fenêtre avec les entrées enregistrées (**Modifié Par/Le**, **Description**, **Statut Précédent**, **Statut Actuel**). Voir [Registres des documents](README.md#registres-des-documents) dans le guide du tableau de bord pour le détail de cette fenêtre. L’entrée est toujours affichée.

<figure><img src="../../../.gitbook/assets/row-actions-logs-0101-fr.png" alt="En-têtes du journal du document" width="800"><figcaption><p>Comparez les deux colonnes de droite pour repérer le changement de statut. À gauche figurent la personne, la date et la description.</p></figcaption></figure>

## Journaux de flux de travail

**Objet :** vérifier quels workflows se sont exécutés pour le document et avec quel résultat.

**Journaux de flux de travail** ouvre un panneau latéral à côté du tableau avec les exécutions de workflow du document ; il peut être ouvert en pleine page. L’entrée est affichée aux administrateurs lorsque les workflows sont activés. Voir [Journaux de flux de travail](../../../administration-and-setup/workflow/workflow-logs.md).

<figure><img src="../../../.gitbook/assets/row-actions-logs-0102-fr.png" alt="Exécution réussie du flux « Approbation de facture » avec la date, l’heure et la durée" width="635"><figcaption><p>La coche verte indique que le flux a abouti. Utilisez la flèche à gauche du nom pour afficher les détails de cette exécution.</p></figcaption></figure>

## Journaux d'exécution des règles

**Objet :** comprendre pourquoi une règle de validation, de transformation ou de sélection de mise en page s’est déclenchée, a modifié une valeur ou est restée silencieuse.

**Journaux d'exécution des règles** ouvre le journal des règles du document dans une boîte de dialogue plein écran ; le document et son type de document sont déjà renseignés. La vue est en lecture seule. L’entrée est affichée aux administrateurs lorsque le type de document utilise Manage Layouts, les règles de transformation ou les règles de validation personnalisées. Voir [Journaux d'exécution des règles](../../../administration-and-setup/settings/global-settings/document-types/rule-execution-logs.md).

<figure><img src="../../../.gitbook/assets/row-actions-rules-0101-fr.png" alt="Filtres du journal des règles" width="508"><figcaption><p>Choisissez le type de règle, puis vérifiez si la règle a été exécutée et avec quel résultat.</p></figcaption></figure>

## Analyser

**Objet :** obtenir une explication de la manière dont le document a été traité, y compris les durées.

**Analyser** ouvre l’analyse du document par l’assistant dans un panneau à côté du tableau ; sur les fenêtres étroites, le panneau recouvre le tableau. Sélectionner à nouveau **Analyser** pour le même document relance l’analyse. L’entrée est disponible lorsqu’un administrateur a activé l’**Assistant de validation** sous **Paramètres → Organisation et accès → Informations sur l’entreprise → Assistants** ; voir [Informations sur l’entreprise](../../../administration-and-setup/settings/global-settings/company-information/README.md). La même analyse s’ouvre depuis la fenêtre de statut. Si aucune durée de traitement n’a été enregistrée pour le document, le panneau l’indique.

<figure><img src="../../../.gitbook/assets/row-actions-analysis-0101-fr.png" alt="Durée de chaque étape du traitement" width="380"><figcaption><p>L’extraction a duré 4,46 secondes. Les temps d’attente sont affichés séparément. Certaines étapes techniques portent un nom anglais.</p></figcaption></figure>

## Supprimer

**Objet :** retirer les documents dont vous n’avez pas besoin, comme des téléversements de test ou des doublons.

**Supprimer** retire le document du tableau de bord après que vous avez confirmé l’avertissement **Document will be deleted**. Vous devez disposer de l’autorisation de supprimer le document. Les documents déjà exportés ou terminés, ainsi que les documents en cours de traitement (en cours, dans un workflow, en redémarrage), ne peuvent pas être supprimés.

La suppression marque le document comme supprimé (suppression logique) ; voir [Expiration des documents](../../../administration-and-setup/settings/document-processing/documents-expiry.md) pour savoir combien de temps les documents supprimés sont conservés. Si vous supprimez plusieurs documents à la fois et que certains ne peuvent pas l’être, un message en indique les raisons.

<figure><img src="../../../.gitbook/assets/row-actions-delete-0101-fr.png" alt="Confirmation de suppression" width="490"><figcaption><p>Annulez pour conserver le document.</p></figcaption></figure>

## Entrées conditionnelles

Ces entrées n’apparaissent que dans des situations particulières.

| Entrée | Affichée lorsque | Effet |
| --- | --- | --- |
| **Download ZUGFeRD**, **Download Peppol**, **Download annotated** | Les conditions de **Télécharger** sont remplies et le document existe dans ce format. | Enregistre le fichier dans ce format. |
| **Go to export** | Le document a un résultat d’export avec une adresse. | Ouvre l’adresse d’export dans un nouvel onglet du navigateur. |
| **Restart export** | Vous pouvez mettre le document à jour et son statut est **Erreur d'exportation**, ou il est signalé comme nécessitant un redémarrage. | Relance l’export. |
| **Retry failed export** | Statut **Erreur d'exportation**. | Répète l’export uniquement pour les cibles qui ont échoué. |
| **Return to validation** | Vous êtes administrateur et l’option d’organisation **Retour à la validation (documents exportés)** est activée. | Remet un document exporté en validation. |
| **Unarchive** | Le document est archivé et vous pouvez le mettre à jour. | Restaure le document depuis l’archive. |
| **Export history** | Le statut est **Erreur d'exportation**, **Terminé** ou **Exporté**. | Affiche les tentatives d’export du document. |

Avant de répéter plusieurs fois un export, lisez d’abord l’erreur d’export ; la cause se trouve généralement dans le mappage ou dans le système destinataire.

## Pages associées

* [Tableau de bord](README.md)
* [Statut des documents](document-status.md)
* [Flux du document](document-flow.md)
