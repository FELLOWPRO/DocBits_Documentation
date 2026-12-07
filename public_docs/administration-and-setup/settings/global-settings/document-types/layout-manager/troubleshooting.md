# Dépannage

## Résolution des problèmes courants

### Les champs ne correspondent pas aux documents numérisés :

* Comparez la mise en page avec le document d'exemple : ouvrez la mise en page dans le **Layout Builder** et utilisez **Document** au-dessus du canevas pour afficher le document numérisé à côté des champs.
* Vérifiez que le champ que vous voyez sur le canevas est bien celui que vous voulez. Sélectionnez-le et lisez le **Field Name** grisé dans le panneau **Properties** : deux champs peuvent porter des libellés semblables, et c'est le nom technique qui est capturé.
* Vérifiez que le champ est placé là où les utilisateurs l'attendent. **Structure** affiche la mise en page sous forme d'arborescence dans l'ordre où elle apparaît sur le document ; sélectionnez-y une ligne pour sélectionner le même élément sur le canevas, et faites glisser les groupes et les champs sur le canevas pour les réordonner.
* Si un champ manque à l'écran, ouvrez **Fields**, basculez le filtre sur **Unused** et faites glisser le champ dans le groupe auquel il appartient.

### Un champ ne peut pas être saisi ou n'est pas visible sur le document :

* Sélectionnez le champ et vérifiez ses **Properties** : **Readonly** laisse le champ visible mais non modifiable, **Hidden** le garde hors de la mise en page. Les deux sont définis par mise en page ; un même champ peut donc se comporter différemment sur les écrans de validation, d'approbation, de rejet et de revue.
* **Element width** détermine la part de la ligne qu'occupe un champ : 25, 33, 50, 66, 75 ou 100 pour cent de la largeur.

### Les données ne sont pas extraites correctement :

* Le Layout Builder détermine seulement quels champs sont affichés et dans quel ordre. L'extraction, l'OCR et la correspondance se configurent sur le champ lui-même : allez dans **Paramètres → Traitement des documents → Types de documents**, trouvez le type de document et sélectionnez **Champs**.
* Vérifiez la qualité de la capture sur le document d'exemple dans l'aperçu **Document** avant de modifier la mise en page : un champ mal capturé à cet endroit est un problème de paramètres de champ ou de modèle, pas de mise en page.

### Validation des données défectueuse :

* Les règles de validation ne font pas partie de la mise en page. Vérifiez-les dans les paramètres **Validation Rules** du type de document et dans les paramètres **Champs** du champ concerné.
* Dans la mise en page, **Readonly**, **Hidden** et un **Label** ne modifient que ce que voit l'utilisateur ; ils ne peuvent pas rendre une valeur valide ou invalide.

### La mise en page ne peut pas être enregistrée :

* Une boîte de dialogue indique ce qui ne va pas : la mise en page n'a pas de nom, un champ est utilisé deux fois, un groupe est vide, ou un champ n'existe plus dans les paramètres de champs du type de document. Sélectionnez une entrée pour accéder à l'élément et le corriger. Pour les champs manquants, **Remove missing fields (and save)** retire les éléments concernés et enregistre ; replacez ensuite le champ sous son nouveau nom. Voir [Enregistrer et appliquer les modifications](save-and-apply-changes.md).
* **Enregistrer** est grisé tant que rien n'a changé. Une mise en page **System default** n'a aucun bouton **Enregistrer** : clonez-la d'abord.

### Une modification de mise en page n'atteint pas les documents :

* Sélectionnez **Enregistrer** dans l'en-tête du Layout Builder : une mise en page n'est stockée que lorsque vous l'enregistrez.
* Chaque écran a ses propres mises en page et ses propres règles : les onglets **Validation des champs**, **Approbation**, **Rejeter** et **Revoir** contiennent des mises en page distinctes ; une règle de l'écran d'approbation ne modifie donc jamais l'écran de validation.
* Vérifiez que le document reçoit bien cette mise en page. Ouvrez **Règles de sélection** pour l'écran et regardez la règle qui correspond à l'origine du document : les règles sont évaluées par priorité et la première correspondance l'emporte. La ligne **FALLBACK** est la mise en page utilisée lorsqu'aucune règle ne correspond.
* La mise en page **System default** peut être consultée mais pas modifiée. Sélectionnez **Cloner** sur sa carte, modifiez la copie et faites pointer une règle de sélection vers elle.

### Les mises en page des documents sont confuses ou inefficaces :

* Regroupez les champs apparentés au lieu de tout lister dans un seul bloc, et placez en premier dans chaque groupe les champs dont les utilisateurs ont besoin.
* Placez côte à côte les champs qui vont ensemble avec **Element width**, et utilisez **Tab index** pour définir l'ordre dans lequel le clavier parcourt les champs.
* Utilisez la vue **Table** du canevas pour les lignes d'articles : un long tableau de lignes est plus facile à lire lorsque les colonnes importantes viennent en premier.
