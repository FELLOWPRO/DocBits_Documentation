# Gruppi, Utenti e Autorizzazioni

Queste tre aree rispondono a tre domande diverse: **chi** può accedere (Utenti), **in quale unità aziendale** lavora (Sotto-organizzazioni) e **che cosa** può fare e vedere (Gruppi e autorizzazioni). Tutte si trovano in **Impostazioni → Organizzazione e accesso**.

| Se devi… | Apri… |
| --- | --- |
| Aggiungere o modificare l'account di una persona, concedere o togliere i diritti di amministratore | **Impostazioni → Organizzazione e accesso → Utenti**; poi leggi [Utenti](users/README.md). |
| Separare persone e documenti per unità aziendale | **Impostazioni → Organizzazione e accesso → Sotto-organizzazioni**; poi leggi [Sotto-organizzazioni](sub-organizations/README.md). |
| Controllare che cosa può vedere e fare un team, per tipo di documento e per campo | **Impostazioni → Organizzazione e accesso → Gruppi e autorizzazioni**; poi leggi [Gruppi e Autorizzazioni](groups-and-permissions/README.md). |

## Video: creare un gruppo e verificare l'accesso ai documenti

Con le autorizzazioni di gruppo già attive, il video crea un gruppo di revisione isolato e aggiunge un utente di prova senza diritti di amministratore. Il gruppo può elencare, visualizzare e modificare le fatture assegnate; eliminazione, modifiche massive e approvazioni restano non disponibili. Dopo aver salvato e riaperto le impostazioni, l'utente normale vede la fattura assegnata e non vede il documento di controllo non assegnato.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/groups-permissions-admin/v1/it.mp4" %}

[Guarda con i sottotitoli](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/groups-permissions-admin/v1/it.html)

## Se un utente non riesce a vedere un documento o un'azione

Controlla prima l'account dell'utente e la sua organizzazione. Poi controlla le autorizzazioni di gruppo dell'utente: vedi [Controllo degli accessi](groups-and-permissions/access-control.md) e [Risoluzione dei problemi](groups-and-permissions/troubleshooting.md). Usa un account di test non amministratore per verificare l'accesso che avrà realmente un utente normale prima di modificare un'organizzazione in produzione, perché gli amministratori non sono mai limitati dalle autorizzazioni di gruppo. L'attivazione o disattivazione dell'intero sistema di autorizzazioni è descritta in [Attivazione delle autorizzazioni](groups-and-permissions/activating-permissions.md).
