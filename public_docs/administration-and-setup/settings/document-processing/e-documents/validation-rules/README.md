# Validation des factures électroniques

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/einvoice-validation/v1/fr.mp4" %}

Si le traitement continue malgré une erreur dans le rapport, vérifiez l’option **Blocage** du type de document. Quand elle est désactivée, DocBits enregistre l’erreur et poursuit le traitement.

[Validation pour chaque type de document](validation-per-document-type.md) · [Codes du rapport de validation](validation-findings.md)

## Valider les factures électroniques avec les règles de KoSIT

Pour une XRechnung, DocBits vérifie le XML UBL ou CII à l’aide des schémas et des règles de [KoSIT](https://github.com/itplr-kosit/validator-configuration-xrechnung). Aux règles européennes EN 16931 s’ajoutent les exigences allemandes, dont la référence de l’acheteur (`BR-DE-15`).

Pour ZUGFeRD et Factur-X, DocBits vérifie aussi le format du PDF et la façon dont le XML y est intégré. Un PDF numérisé sans XML de facture suit le circuit habituel des PDF. Votre organisation peut aussi définir des contrôles sur l’IBAN et les arrondis.

**Paramètres → Traitement des documents → Documents électroniques → Validation des factures électroniques**

Avant d’activer le blocage, comparez les rapports d’une facture correcte et d’une copie comportant une erreur dans un environnement de test. Désactivez les notifications aux fournisseurs pour cet essai. Vérifiez la version des règles utilisée.

[Les douze questions de l’assistant de validation](validation-questions.md) · [Routage des notifications](../notification-routing.md)

Si le rapport indique `BR-CO-26`, recherchez l’identifiant du vendeur dans le XML. S’il figure uniquement sur le PDF, demandez au fournisseur de l’ajouter au XML et de renvoyer la facture.

[Rapport de validation](validation-report.md)

La page comporte deux onglets : **Règles et politique** (tous les paramètres) et **Journal des modifications** (qui a changé quoi). Seuls les administrateurs de l'organisation modifient ces paramètres.

> Cette page concerne les **factures électroniques** (XRechnung, ZUGFeRD, Factur-X). Elle n'est pas identique à **Data Validation Rules**, qui contrôlent les champs extraits des documents.

## Contenu de cette page

<figure><img src="../../../../../.gitbook/assets/einvoice-settings-table-20261207-fr.png" alt="Page Validation des factures électroniques, onglet Règles et politique, avec le tableau Validation pour chaque type de document et les interrupteurs Activé et Blocage"><figcaption><p>Validation et blocage par type de document.</p></figcaption></figure>

L'onglet **Règles et politique** contient, de haut en bas : le tableau **Validation pour chaque type de document**, la carte **Configuration de la validation**, les cartes **Versions XRechnung acceptées** et **Profils ZUGFeRD / Factur-X acceptés**, l'explication **Que signifient ces niveaux de gravité ?** et le tableau de toutes les règles.

| Sujet | Ce qu'il fait | Pour qui |
| ----------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------- |
| [Configuration de la validation et versions acceptées](validation-setup.md) | L'assistant de configuration, les versions de XRechnung acceptées, les profils acceptés et ce que signifie chaque gravité. | Administrateurs de l'organisation |
| [Gravité des règles](validation-rule-severities.md) | Le tableau des règles : modifier la gravité de chaque règle pour votre organisation. | Administrateurs de l'organisation |
| [Validation par type de document](validation-per-document-type.md) | Activer la validation (**Activé**) et décider si un contrôle en échec bloque le document (**Blocage**). Chaque changement demande une confirmation. | Administrateurs de l'organisation |
| [Journal des modifications](validation-change-log.md) | Chaque changement des paramètres : quand, qui, quelle règle, de → à. | Administrateurs de l'organisation |
| [L'écran d'erreur d'une facture électronique rejetée](validation-error-screen.md) | Ce que vous voyez quand vous téléversez un XML incorrect : l'explication, la ligne fautive et l'étape suivante. | Toutes les personnes qui traitent des factures |
| [Rapport de validation](validation-report.md) | Ce qu'un utilisateur voit quand une facture échoue : les constats en langage clair. Il s'ouvre depuis le document, pas depuis cette page. | Toutes les personnes qui traitent des factures |
| [Étape suivante et rejet d'un document](validation-next-step-and-reject.md) | Que faire après avoir lu le rapport, les téléchargements du rapport et **Reject document**. | Toutes les personnes qui traitent des factures |
