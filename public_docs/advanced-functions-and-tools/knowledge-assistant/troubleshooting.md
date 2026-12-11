# Dépannage

La plupart des problèmes se résolvent avec **Rebuild Document** (traiter à nouveau le document) ou avec une question plus précise. Les tableaux ne listent que des cas que nous avons observés lors de nos tests. Pour savoir comment atteindre chaque fonction, voir [Tâches et où les trouver](tasks-and-where-to-find-them.md).

## Documents et traitement

| Symptôme | Cause (brève) | Action |
| --- | --- | --- |
| Le document affiche **May be stuck** ; la chronologie indique « No progress for N minutes » | Le traitement n'a rien signalé depuis longtemps. | Ouvrez le document, ouvrez son pipeline de traitement, choisissez **Stop parsing**, puis **Rebuild Document**. Si vous ne faites rien, le système passe de lui-même le document à Failed au bout d'un moment. |
| Le document affiche **Failed** avec « task stuck in processing… » | Un blocage a été terminé automatiquement. | **Rebuild Document**. Si le problème persiste, signalez le nom du document au support. |
| Un PDF numérisé n'a pas de texte après le traitement, ou affiche Failed et le message mentionne la reconnaissance de texte | La reconnaissance de texte n'a pas pu être jointe, ou l'image ne couvre qu'une partie de la page et la page est traitée comme une page de texte. | **Rebuild Document** un peu plus tard. Créez si possible les numérisations en pleine page. Si le problème persiste, contactez votre administrateur. |
| Un fichier endommagé affiche **Failed** | Le fichier ne peut pas être lu. Pour les fichiers Word endommagés, Failed peut mettre jusqu'à environ 3 minutes à apparaître. | Ouvrez le fichier dans son programme d'origine, enregistrez-le à nouveau et téléversez-le de nouveau. |
| Le téléversement est refusé | Les fichiers d'e-mail (.eml), les fichiers XML, les fichiers vides et un fichier déjà présent dans la base de connaissances ne sont pas acceptés. L'import par adresse web est désactivé. | Convertissez le fichier dans un format pris en charge, par exemple PDF. En cas de doublon, le document existant reste inchangé. |
| Le téléversement s'arrête avec **Storage quota exceeded** | Le quota de stockage de votre organisation est atteint. | Supprimez les documents dont vous n'avez plus besoin ; l'espace est libéré. Pour davantage d'espace, contactez votre administrateur. Un document rédigé avec **Online Edit** peut aussi finir en Failed plus tard lorsque le quota est atteint. |
| Une photo ne peut pas être téléversée, **Upload and parse** est grisé | Dans des versions de test antérieures, le traitement des images (« Multimodal ») devait être activé et un modèle choisi avant de pouvoir téléverser des photos à l'écran. Nous ne l'avons pas revérifié sur la version actuelle. | Activez le traitement des images et choisissez un modèle (administrateur). Si le bouton reste grisé, contactez le support. |
| Après **Save and Close** dans les paramètres de la base de connaissances, les valeurs sont incorrectes | Lors de nos tests, l'enregistrement de la taille des sections n'a pas fonctionné de manière fiable ; des paramètres existants pouvaient être réinitialisés. Nous ne l'avons pas revérifié sur la version actuelle. | Vérifiez les valeurs après l'enregistrement et ne les modifiez pas sans nécessité. Consulter et fermer sans enregistrer est sans risque. |
| Un document Excel est consultable mais n'a pas de description courte | La description automatique des documents de type tableau échoue parfois. Le contenu est tout de même lu. | Aucune action nécessaire, les questions fonctionnent. Saisissez une description à la main si vous en souhaitez une. |

## Questions et réponses

| Symptôme | Cause (brève) | Action |
| --- | --- | --- |
| La réponse est « pas dans les documents » alors que vous connaissez le document | Le document n'est pas encore Completed, a été supprimé, ou le numéro de votre question diffère. L'assistant ne confond pas des numéros proches. | Vérifiez l'état, copiez exactement le numéro depuis le document et posez de nouveau la question. |
| La réponse indique qu'elle **ne peut pas vérifier** un numéro ou un nom pourtant imprimé dans le document | Le document a été indexé de façon incomplète, ou la question a cherché dans toutes les bases de connaissances au lieu de celle qui contient le document. | Sélectionnez la base de connaissances avec **@**, puis choisissez **Rebuild Document** et posez de nouveau la question. Voir [Bases de connaissances : ce qui est lu et comment poser une question](knowledge-bases-and-search.md). |
| Une question de validité (« … est-il encore valable ? ») se termine par « À clarifier » ou « Pas univoque » au lieu de Oui ou Non | Le document indique une date de fin de validité dépassée mais porte lui-même la mention « valid ». La réponse reste alors hésitante. | Ajoutez : **« Répondez par oui ou non et indiquez la date de fin de validité. »** Avec cette formulation, l'assistant a donné un Non clair avec la date dans les cas que nous avons contrôlés. |
| Une réponse n'a pas de référence de source cliquable | Dans de rares cas isolés, la valeur était correcte mais la référence manquait. | Posez de nouveau la question ou ajoutez « Nommez la source. » Vérifiez toujours la valeur dans le document. |
| Un numéro de page pour un long document est décalé de un | Lors d'une exécution de test, la réponse indiquait la page 8 ; le passage se trouvait à la page 7. | Ouvrez toujours l'aperçu et confirmez-y la page. |
| Une question sur une photo reste sans réponse, ou la galerie est vide (« No caption ») | Les photos téléversées seules sont lues par reconnaissance de texte : interrogez sur le **texte** de la photo, pas sur ce que l'image montre. La galerie n'affiche que les images intégrées dans des documents, et les descriptions sont actuellement vides. | Demandez des valeurs écrites dans la photo, par exemple des numéros, des classes ou des quantités. Pour la galerie, le traitement des images de la base de connaissances doit être activé. |
| Excel comme source s'ouvre, mais la ligne n'est pas mise en évidence | L'aperçu ne peut pas sauter à une ligne dans les tableaux. | Le fichier s'ouvre ; cherchez-y la valeur indiquée. |
| Une réponse prend plus de temps | Lors de nos tests, les réponses prenaient en moyenne 6 à 9 secondes, certaines jusqu'à 25 secondes ; les questions sur des contradictions étaient les plus longues. | Patientez, ne renvoyez pas la question. |

## Modèle sectoriel et autorisations

| Symptôme | Cause (brève) | Action |
| --- | --- | --- |
| L'onglet **Organisation** avec **Industry templates** est absent dans Settings | Vous n'êtes pas administrateur. Seuls les administrateurs voient l'onglet. | Demandez à votre administrateur d'activer le modèle. |
| Le modèle est activé, mais les assistants sont absents dans Chat | Vous êtes connecté à une autre organisation, ou le modèle a été désactivé avec **Switch off**. Les modèles s'appliquent par organisation ; les assistants disparaissent lorsqu'ils sont désactivés, les documents restent. | Vérifiez l'organisation en haut à droite et vérifiez que la carte sous **Industry templates** affiche « On ». |
| Le téléversement, la modification, la suppression et le téléchargement ne sont pas proposés | Votre rôle est Viewer. | Demandez à votre administrateur de changer votre rôle en Contributor. |

## Utilisation

| Symptôme | Cause (brève) | Action |
| --- | --- | --- |
| Un dossier ne peut pas être déplacé ; le message apparaît en chinois | Le dossier cible se trouve à l'intérieur du dossier déplacé. Le message n'est pas encore traduit. | Choisissez un dossier cible en dehors du dossier déplacé. D'autres messages, par exemple lors de l'annulation d'un traitement, ne sont eux aussi que partiellement traduits. |
| Une erreur apparaît lors de l'enregistrement des métadonnées | Au maximum 20 champs par document sont possibles. | Supprimez les champs dont vous n'avez pas besoin. |
| « Chunk was modified by another user » apparaît lorsque vous modifiez une section | Une deuxième personne a modifié la même section. | Rechargez la page et refaites la modification. |
| Un diagramme Mermaid dans un document Markdown apparaît comme une ligne de texte | Les diagrammes dans Markdown ne sont pas dessinés. | Enregistrez aussi l'information sous forme de texte ou de tableau. |
| La copie d'une base de connaissances ne se distingue pas de l'original | La copie porte le même nom. | Renommez la copie. |

## Remarques de précaution

Ces cas ne se sont pas produits lors de nos tests :

* **Un document reste longtemps sur « In queue ».** Lors de gros imports, les documents attendent leur tour. Patientez quelques minutes ; si **May be stuck** apparaît, procédez comme ci-dessus.
* **Les chiffres issus de tableaux PDF semblent faux.** Vérifiez la valeur dans l'aperçu (voir [Ce qu'il peut et ne peut pas faire](what-it-can-and-cannot-do.md#tableaux-pdf)).
* **La réponse est dans la mauvaise langue.** Dans tous les tests, la réponse suivait la langue de la question, même pour des documents dans une autre langue. Ce n'est pas garanti. Si nécessaire, indiquez dans la question la langue souhaitée pour la réponse.
* **L'entrée de menu Company Brain est absente.** Le module doit être activé pour votre organisation. Contactez votre administrateur.
