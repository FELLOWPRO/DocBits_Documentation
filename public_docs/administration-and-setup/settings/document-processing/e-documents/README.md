# Documents électroniques

DocBits valide les factures électroniques entrantes (e-invoices) au regard des normes officielles — **XRechnung**, **ZUGFeRD** et **Factur-X** — et achemine les problèmes détectés vers le bon responsable. Ces normes décrivent les données structurées contenues dans un fichier de facture, afin que la facture puisse être traitée sans ressaisie manuelle. Le groupe de paramètres **Documents électroniques** (**Paramètres → Traitement des documents → Documents électroniques**) comporte ces pages :

* **[Validation des factures électroniques](validation-rules/README.md)** — choisissez les versions et profils de facture électronique que vous acceptez et définissez la gravité de chaque règle de validation pour votre organisation.
* **[Rapport de validation](validation-rules/validation-report.md)** — ce que voit un utilisateur lorsqu'une facture échoue à la validation : les résultats en langage clair, l'étape suivante et la possibilité de rejeter le document.
* **[Validation pour chaque type de document](validation-rules/validation-per-document-type.md)** — pour les administrateurs : activer la validation et définir si elle bloque, par type de document, avec un journal des modifications.
* **[Routage des notifications](notification-routing.md)** — affiché sous **Actes** dans la barre latérale ; décidez quels résultats sont transmis à quel responsable (un agent automatisé) pour suite à donner.
* **[Correspondance des codes fiscaux](tax-code-mapping.md)** — associez les catégories de TVA des factures électroniques aux codes fiscaux de votre ERP avant l'export.

Ensemble, elles vous permettent de décider **ce qui constitue un problème** sur une facture électronique entrante et **qui s'en charge**.

## Activer ou désactiver la validation des factures électroniques

Les pages Documents électroniques ne prennent effet qu'une fois la **validation des factures électroniques activée pour le type de document**. L'interrupteur principal se trouve sur le type de document lui-même.

Accédez à **Paramètres → Traitement des documents → Types de document**, sélectionnez l'icône d'engrenage (**Plus de paramètres**) sur la carte **Facture** et ouvrez la carte **Validation des factures électroniques**.

<figure><img src="../../../../.gitbook/assets/einvoice-enable-toggle-fr.png" alt="Les interrupteurs de validation des factures électroniques sur le type de document Facture"><figcaption><p>Activez ou désactivez la validation des factures électroniques par type de document, avec notification facultative du fournisseur</p></figcaption></figure>

* **Valider les factures électroniques entrantes** — l'interrupteur principal. Lorsqu'il est **activé**, chaque facture téléversée est vérifiée selon les règles officielles XRechnung (le jeu de règles KoSIT), les exigences de format PDF/A-3 du fichier de facture intégré et des contrôles de l'IBAN et du numéro de TVA, avec les gravités que vous avez définies sur la page [Validation des factures électroniques](validation-rules/README.md). Les factures non valides sont bloquées. Lorsqu'il est **désactivé**, les factures ignorent entièrement la validation des factures électroniques et les pages Validation des factures électroniques et Routage des notifications n'ont aucun effet.
* **Notifier le fournisseur en cas de rejet** — apparaît une fois la validation activée. Lorsqu'il est **activé**, une facture rejetée déclenche un e-mail au fournisseur répertoriant les champs manquants ou incorrects afin qu'il puisse la réémettre. Qui reçoit et traite chaque résultat se configure sur la page [Routage des notifications](notification-routing.md).

> L'interrupteur décrit ici est disponible pour le type de document **Facture**. Le tableau [Validation pour chaque type de document](validation-rules/validation-per-document-type.md) de la page Validation des factures électroniques indique l'état de la validation par type de document et permet aux administrateurs de décider aussi si un contrôle en échec bloque le document.

Vous pouvez aussi accéder directement ici avec la **recherche rapide globale** : appuyez sur <kbd>Cmd</kbd> + <kbd>K</kbd> (<kbd>Ctrl</kbd> + <kbd>K</kbd> sous Windows et Linux) n'importe où dans DocBits et saisissez *e-invoice*.

<figure><img src="../../../../.gitbook/assets/einvoice-quicksearch-fr.png" alt="La recherche rapide globale ouvre la Validation des factures électroniques"><figcaption><p>Saisissez « e-invoice » dans la recherche rapide pour accéder directement à l'interrupteur.</p></figcaption></figure>

Pour la conversion fiscale vers l'ERP, voir [Associer les catégories de TVA des factures électroniques aux codes ERP](tax-code-mapping.md).
