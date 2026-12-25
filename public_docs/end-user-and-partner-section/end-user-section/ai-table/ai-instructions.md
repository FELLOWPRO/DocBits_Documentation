# Instructions IA

[AI Table](README.md) · [Structured Output pour les tableaux](structured-output.md)

## Donner des instructions à l'IA

Sous le tableau, la carte **Instructions pour l'IA** indique à l'IA ce qu'elle doit faire autrement. Elle comporte deux champs de saisie et quatre boutons que vous utiliserez en permanence.

<figure><img src="../../../.gitbook/assets/ai-table-instructions-fr.png" alt="Carte Instructions pour l'IA avec prompt, colonnes supplémentaires et boutons"><figcaption><p>La carte Instructions pour l'IA.</p></figcaption></figure>

* **Prompt pour l'IA.** Écrivez une instruction par ligne, en langage courant. Tapez **@** pour insérer un nom de colonne, afin que l'IA sache exactement de quelle colonne vous parlez.
* **Colonnes supplémentaires pour l'IA.** Choisissez les colonnes que l'IA doit renvoyer en plus des colonnes habituelles.
* **État de la formation.** La pastille affiche **Formation appliquée** lorsqu'une formation enregistrée a été utilisée lors de la dernière exécution, ou **Aucune formation appliquée** dans le cas contraire.

<figure><img src="../../../.gitbook/assets/ai-table-prompt-mention-fr.png" alt="La saisie de @ ouvre la liste des colonnes du tableau"><figcaption><p>Tapez <strong>@</strong> dans le prompt pour choisir une colonne. Dès que quelque chose a changé, <strong>Test de changement</strong> apparaît à côté de <strong>Appliquer</strong>.</p></figcaption></figure>

{% hint style="warning" %}
Un prompt modifié oblige l'IA à relire le tableau, et elle peut modifier toutes les colonnes, pas seulement celle à laquelle vous pensiez. Vérifiez ensuite l'ensemble du tableau.
{% endhint %}

### Suggérer avec Nexus

Vous ne savez pas quoi écrire ? Cliquez sur **Suggérer avec Nexus**. DocBits examine l'extraction de ce document et propose des instructions ou des colonnes supplémentaires. Rien n'est appliqué tant que vous ne cliquez pas sur **Insérer** (ajoute la ligne à votre prompt) ou sur **Ajouter une colonne**.

<figure><img src="../../../.gitbook/assets/ai-table-nexus-suggest-fr.png" alt="Une suggestion de Nexus avec un bouton Insérer"><figcaption><p>Une suggestion de Nexus. <strong>Insérer</strong> la copie dans le prompt.</p></figcaption></figure>

Si votre organisation a désactivé le conseiller IA, DocBits vous l'indique au lieu de faire une suggestion.

### Tester, appliquer, enregistrer : ce que fait chaque bouton

| Bouton | Ce qui se passe | Conservé pour les documents suivants ? |
| --- | --- | --- |
| **Test de changement** | Exécute votre modification et affiche une comparaison. **Rien n'est écrit**, ni dans le document ni sous forme de règle. | Non |
| **Appliquer** | Reconstruit le tableau avec vos modifications et place le résultat dans ce document dans l'éditeur. L'IA ne relit le tableau que si le prompt ou les colonnes supplémentaires ont changé ; sinon, DocBits réutilise le résultat IA enregistré. Le résultat ne devient définitif que lorsque vous enregistrez le document. | Non |
| **Enregistrer comme formation** (info-bulle *Règles de sauvegarde*) | Enregistre le prompt, les colonnes supplémentaires, le mappage des colonnes, les colonnes masquées, les formats de montant et les réglages **Extract From** pour cette mise en page de fournisseur. Les documents suivants de cette mise en page sont lus de la même manière. | Oui |
| **Supprimer** (info-bulle *Supprimer les règles*) | Supprime les règles de tableau enregistrées pour cette mise en page de fournisseur, sans confirmation supplémentaire, et réextrait le tableau sans elles. Cela supprime aussi l'entraînement de tableau classique enregistré pour la même mise en page. Enregistrez le document pour conserver le nouveau tableau. | Les supprime |
| **Exporter** | Télécharge le tableau sous forme de fichier CSV. | Non |

{% hint style="info" %}
Les remappages d'en-tête, **Supprimer la colonne**, **Formatage du montant**, **Extract From** et **Restaurer colonne du tableau** se comportent comme **Appliquer** : ils reconstruisent aussitôt le tableau pour ce document et sont enregistrés avec le document, pas comme règle. Seul **Enregistrer comme formation** apprend quelque chose à DocBits pour les documents suivants.
{% endhint %}

Si le document contient déjà des lignes rapprochées d'un bon de commande, Appliquer et Enregistrer avertissent que **vous risquez de perdre les connexions au bon de commande**. Choisissez **Terminé** pour continuer et refaites ensuite le rapprochement.

<figure><img src="../../../.gitbook/assets/ai-table-test-change-fr.png" alt="Boîte de dialogue Test de changement avec quatre cellules modifiées dans la colonne DESCRIPTION"><figcaption><p>La boîte de dialogue <strong>Test de changement</strong> compare le nouveau résultat au tableau que vous voyez actuellement. Ici, une instruction a mis les quatre descriptions en majuscules.</p></figcaption></figure>

La boîte de dialogue **Test de changement** compte ce qui changerait : cellules modifiées, colonnes ajoutées, colonnes manquantes et colonnes réaffectées. Chaque cellule est marquée **Ajouté**, **Modifié**, **Manquant**, **Réaffecté** ou **Inchangé**. En bas, la boîte de dialogue liste les éléments de preuve de l'exécution : *Conseils efficaces*, *Formation sélectionnée*, *Politique de la colonne* et *Les substitutions de requêtes utilisées*. Choisissez **Appliquer le résultat à ce document** pour le reprendre (puis enregistrez le document), ou **Jeter** pour l'abandonner. Si vous modifiez le prompt après le test, le résultat est marqué comme périmé et vous devez tester à nouveau.

Après **Enregistrer comme formation**, DocBits indique que la formation sera utilisée lors du prochain retraitement ; l'exécution en cours ne l'a pas encore utilisée. Vérifiez sur le prochain document de cette mise en page que la pastille indique **Formation appliquée**.

### Réextraire le tableau AI étape par étape <a id="re-extract-the-ai-table-step-by-step"></a>

1. Ouvrez le document sur l'écran de validation et sélectionnez l'onglet **TABLEAU EXTRAIT IA**. Vous devez pouvoir modifier le document.
2. Sous le tableau, modifiez **Prompt pour l'IA** ou **Colonnes supplémentaires pour l'IA**. Sans modification à cet endroit, l'IA ne relit pas le tableau.
3. Choisissez **Test de changement** pour comparer d'abord, puis **Appliquer le résultat à ce document**. Ou choisissez directement **Appliquer**.
4. Si le document est rapproché d'une commande, un avertissement apparaît. **Terminé** poursuit et supprime les rapprochements ; rapprochez ensuite les lignes à nouveau.
5. Vérifiez tout le tableau, puis enregistrez le document. Sans enregistrement, le nouveau tableau est perdu.
6. Si les documents suivants de cette mise en page doivent être lus de la même façon, choisissez **Enregistrer comme formation**.

Autres façons de réextraire le tableau, par exemple après un changement de modèle d'IA : [Réextraire le tableau AI](README.md#re-extract-the-ai-table).
