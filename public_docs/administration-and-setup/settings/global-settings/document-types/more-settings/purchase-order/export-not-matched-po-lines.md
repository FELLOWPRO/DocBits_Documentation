# Export des lignes de commande non appariées

Par défaut, seules les lignes de bon de commande appariées à une ligne du document sont exportées. Activez **Export Not Matched PO Lines** (**Exporter les lignes de commande non appariées**) lorsque l'exportation doit contenir **toutes** les lignes du bon de commande, y compris les lignes que le fournisseur n'a pas confirmées ou facturées. L'option ne crée pas de correspondances supplémentaires. Son activation signifie que les lignes non appariées sont également envoyées à l'exportation vers Infor ERP / SAP ; vérifiez donc le processus de réception avant de l'activer.

## Où le trouver

Allez dans **Paramètres → Traitement des documents → Types de documents**, sélectionnez l'icône d'engrenage (**Plus de paramètres**) sur la carte du type de document, ouvrez la section **Bon de commande** et activez **Exporter les lignes de commande non appariées**.

![](<../../../../../../.gitbook/assets/image (39).png>)

## Comment ça fonctionne

* **Lorsque désactivé**, seules les lignes de commande d'achat appariées à une ligne du document sont exportées.
* **Lorsque activé**, toutes les lignes de commande d'achat sont exportées, même si elles ne sont pas appariées.

## Exemple

Une commande d'achat comporte trois lignes, mais le fournisseur envoie une confirmation de commande avec une seule ligne, et vous appariez cette ligne à une ligne de commande d'achat. Les deux lignes de commande d'achat restantes sont :

* **exclues de l'exportation** si le paramètre est désactivé,
* **incluses dans l'exportation** si le paramètre est activé.

<figure><picture><source srcset="../../../../../../.gitbook/assets/intro-process-03-po-export-fr-dark-20261029.png" media="(prefers-color-scheme: dark)"><img src="../../../../../../.gitbook/assets/intro-process-03-po-export-fr-light-20261029.png" alt="Comprendre la portée des exportations avec trois lignes de bon de commande"></picture><figcaption><p>La portée de l'exportation avec trois lignes de bon de commande, dont une est appariée.</p></figcaption></figure>

**Guides associés** · [Règles de Correspondance des Bons de Commande](purchase-order-matching-rules.md) · [préciser la référence des tolérances et comparaisons PO](../../../../../workflow/workflow-learning-path/tolerances-and-po.md)
