# Validation pour chaque type de document

Les administrateurs décident, pour chaque type de document, si DocBits valide les factures électroniques entrantes et si un contrôle échoué bloque le document. Chaque modification est confirmée et inscrite dans le [journal des modifications](validation-change-log.md).

> Seuls les **administrateurs de l'organisation** peuvent modifier ces paramètres.

## Le tableau

Accédez à **Paramètres → Traitement des documents → Documents électroniques → Validation des factures électroniques**. L'onglet **Règles et politique** commence par le tableau **Validation pour chaque type de document**.

<figure><img src="../../../../../.gitbook/assets/einvoice-settings-table-20261207-fr.png" alt="Le tableau Validation pour chaque type de document avec les interrupteurs Activé et Blocage et les versions et profils acceptés de la ligne Invoice"><figcaption><p>Le tableau avec les interrupteurs Activé et Blocage.</p></figcaption></figure>

Le tableau comporte quatre colonnes : **Type De Document**, **Activé**, **Blocage** et **Versions Et Profils Acceptés**. Les types de document sont affichés avec leur nom d'affichage, par exemple Invoice ou Credit Note.

| Interrupteur | Ce qu'il fait |
| --- | --- |
| **Activé** | DocBits valide chaque facture électronique entrante de ce type de document et enregistre un [rapport de validation](validation-report.md). |
| **Blocage** | Une erreur métier arrête le traitement. Les avertissements seuls ne le bloquent pas. |

Les deux interrupteurs affichent **Activé** ou **Désactivé**. La colonne **Versions Et Profils Acceptés** indique les versions XRechnung et les profils ZUGFeRD / Factur-X acceptés qui s'appliquent au type de document, tels que définis sur [Configuration de la validation et versions acceptées](validation-setup.md). Si un type de document a des paramètres de sous-type, le tableau affiche à côté la remarque « Les paramètres de sous-type prévalent sur cette politique. ».

Prenons une XRechnung dont la seule erreur est l’absence de référence de l’acheteur (`BR-DE-15`). Si le résultat varie selon le sous-type, vérifiez d’abord les réglages de celui-ci.

| **Activé** | **Blocage** | Résultat |
| --- | --- | --- |
| Non | Non | DocBits ignore la validation électronique. |
| Oui | Non | L’erreur figure dans le rapport et le traitement continue. |
| Oui | Oui | Une erreur métier arrête le traitement. Les avertissements seuls ne le bloquent pas. |

[Les douze questions de l’assistant de validation](validation-questions.md)

## Modifier un paramètre

1. Cliquez sur l'interrupteur que vous voulez modifier.
2. DocBits affiche **Confirmer la modification de validation** avec le type de document et la modification, par exemple _Invoice: Blocage → Désactivé_, et une ligne qui indique ce qui se passe, par exemple « New documents of this type are checked. ».

<figure><img src="../../../../../.gitbook/assets/einvoice-confirm-dialog-20261207-fr.png" alt="La boîte de dialogue Confirmer la modification de validation pour Invoice : Blocage → Désactivé, avec les boutons Annuler et Confirmer la modification"><figcaption><p>Chaque modification demande une confirmation.</p></figcaption></figure>

3. Lisez la remarque : **Les rapports déjà enregistrés restent inchangés.** La modification s'applique uniquement aux nouveaux contrôles, y compris en cas de redémarrage du traitement d'un document.
4. Cliquez sur **Confirmer la modification**, ou sur **Annuler** pour conserver l'ancien paramètre.

Si vous n'avez pas l'autorisation, DocBits affiche un message indiquant qu'un administrateur de l'organisation est requis, et rien ne change.

## Pages associées

* [Validation des factures électroniques](./)
* [Journal des modifications](validation-change-log.md)
* [Configuration de la validation et versions acceptées](validation-setup.md)
* [Rapport de validation](validation-report.md)
* [Activer ou désactiver la validation des factures électroniques](../#activer-ou-desactiver-la-validation-des-factures-electroniques)
