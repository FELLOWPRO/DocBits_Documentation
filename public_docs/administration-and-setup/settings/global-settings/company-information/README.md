# Informazioni sulla società

## Video tutorial: Società, abbonamento e controllo

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/company-subscription-audit-admin/v2/it.mp4" %}
Informazioni sulla società, piano di abbonamento e registri di controllo in DocBits
{% endembed %}

Il video mostra le informazioni e le preferenze della società, il piano di abbonamento, l'attività di accesso e i registri di controllo.

<figure><img src="../../../../.gitbook/assets/company-information-page-20261207-it.png" alt="Pagina Informazioni sulla società con le sezioni Informazioni sulla società, Preferenze aziendali, Domini di posta elettronica, Canale di rilascio, Autenticazione a due fattori e Assistenti"><figcaption><p>Impostazioni → Organizzazione e accesso → Informazioni sulla società. Al caricamento della pagina è aperta solo la prima sezione.</p></figcaption></figure>

**Informazioni sulla società** contiene i dati anagrafici della tua organizzazione e alcuni interruttori validi per tutta l'organizzazione: come DocBits ti viene fornito, se è richiesto un secondo fattore di accesso e se gli assistenti sono disponibili. Apri la pagina in **Impostazioni → Organizzazione e accesso → Informazioni sulla società**. Seleziona il titolo di una sezione per espanderla o comprimerla; al caricamento della pagina è aperta solo la prima sezione, e un'icona con il collegamento alla documentazione nell'intestazione di ogni sezione rimanda a questa pagina. Le prime due sezioni sono disponibili a tutti gli utenti che possono aprire la pagina; Domini di posta elettronica, Canale di rilascio, Autenticazione a due fattori e Assistenti sono visibili solo agli amministratori dell'organizzazione. Le sezioni con un modulo (Informazioni sulla società, Preferenze aziendali, Canale di rilascio, Autenticazione a due fattori) hanno un proprio pulsante **Salva**; Domini di posta elettronica e Assistenti salvano ogni azione immediatamente.

Il colore dell'interfaccia (App-Color) e il piano di abbonamento **non** fanno più parte di questa pagina: vedi [Impostazioni correlate](#impostazioni-correlate).

| Sezione | Cosa controlla | Dove è descritta |
|---|---|---|
| Informazioni sulla società | Nome, indirizzo, identificativi legali, dati di contatto | più sotto |
| Preferenze aziendali | Come vengono visualizzati date e importi | [Preferenze aziendali](company-preferences.md) |
| Domini di posta elettronica | Quali accessi vengono assegnati automaticamente a questa organizzazione | più sotto |
| Canale di rilascio | Solo hotfix (Vesta) o nuove funzionalità a ogni rilascio (Nova) | più sotto |
| Autenticazione a due fattori | Richiedere un secondo fattore di accesso a tutti i membri | [Autenticazione a due fattori (Admin)](two-factor-authentication.md) |
| Accesso solo tramite SSO | Limitare i nuovi utenti SSO al single sign-on | [Accesso solo tramite SSO](sso-only-sign-in.md) |
| Assistenti | Interruttori per l'assistente delle impostazioni, l'assistente di convalida e la voce narrante dei video esplicativi | [Settings Assistant](../../settings-assistant/README.md) |

## Informazioni sulla società

Questa sezione contiene i dati principali della tua azienda, raggruppati in quattro aree. Solo **Nome** è obbligatorio; se lo lasci vuoto, viene mostrato «This field is required».

### Identità dell'azienda

* **Nome** *(obbligatorio)*: la ragione sociale della tua azienda.

### Indirizzo

* **Via + numero**: l'indirizzo (via e numero civico) della tua azienda.
* **Codice postale**: il codice postale (CAP).
* **Città**: il nome della città.
* **Paese**: seleziona il tuo paese dal menu a discesa.

Se selezioni **United States**, i campi dell'indirizzo cambiano in **City**, **State** e **Zip Code** al posto di **Codice postale** e **Città**.

### Informazioni legali

* **ID azienda**: un identificativo interno della tua azienda (la descrizione del simbolo **?** indica «Internal company identifier»).
* **Codice fiscale**: il tuo numero di identificazione fiscale.
* **ID del registro commerciale**: il tuo numero di iscrizione al registro commerciale.

### Contatto

* **Numero di telefono ufficiale dell'azienda**: il numero di telefono principale della tua azienda.
* **Posta elettronica**: l'indirizzo e-mail principale usato per le comunicazioni ufficiali. DocBits controlla il formato e mostra «Email is invalid» se l'indirizzo non sembra un indirizzo e-mail.

Dopo aver inserito o aggiornato i campi, fai clic su **Salva** per applicare le modifiche. Un messaggio conferma «Company information updated successfully». Le icone **?** accanto agli identificativi legali mostrano brevi indicazioni sul campo.

## Domini di posta elettronica

Gli amministratori dell'organizzazione possono aprire **Impostazioni → Organizzazione e accesso → Informazioni sulla società → Domini di posta elettronica** per gestire i domini usati per l'assegnazione automatica all'organizzazione. Quando una persona accede con Microsoft o Google e non è ancora membro di un'organizzazione, DocBits può assegnarla a questa organizzazione se il suo indirizzo e-mail utilizza uno dei domini elencati. Un dominio può appartenere a una sola organizzazione.

<figure><img src="../../../../.gitbook/assets/company_email_domains_en.png" alt="Sezione Domini di posta elettronica espansa con elenco dei domini vuoto, campo di inserimento e pulsante Aggiungi dominio"><figcaption><p>La sezione Domini di posta elettronica (interfaccia in inglese) prima dell'aggiunta di un dominio. Inserisci un dominio aziendale, quindi seleziona Aggiungi dominio.</p></figcaption></figure>

Inserisci solo il dominio, ad esempio `example.com`, nel campo e seleziona **Aggiungi dominio** oppure premi Invio. Il primo dominio che aggiungi diventa il dominio primario (contrassegnato dal badge **Primario**). Se sono elencati più domini, usa **Rendere primario** su un'altra riga per cambiarlo, oppure l'icona del cestino (**Rimuovi dominio**) per rimuovere un dominio. Non c'è alcun pulsante Salva: ogni aggiunta, modifica e rimozione ha effetto immediato. Gli errori compaiono sotto il campo: «This is not a valid domain.», «Public e-mail domains (e.g. gmail.com) cannot be assigned.» e «This domain is already assigned to an organisation.». **Nessun dominio ancora assegnato** significa che questa organizzazione non ha alcuna regola di dominio.

Prima di aggiungere un dominio, verifica quale organizzazione deve ricevere i nuovi accessi. Per gestire le appartenenze esistenti, continua con [Utenti](../groups-users-and-permissions/users/README.md).

## Canale di rilascio

La sezione **Canale di rilascio** (solo per gli amministratori dell'organizzazione) controlla come questa organizzazione riceve gli aggiornamenti di DocBits. In alto mostra la versione attualmente in uso dalla tua organizzazione («This organisation currently runs API v…») insieme al badge del canale.

<figure><img src="../../../../.gitbook/assets/company-release-channel-20261207-it.png" alt="Sezione Canale di rilascio espansa con il banner della versione e le opzioni Vesta e Nova"><figcaption><p>La sezione Canale di rilascio con il banner della versione. Vesta fornisce solo hotfix, Nova fornisce nuove funzionalità a ogni rilascio.</p></figcaption></figure>

| Canale | Cosa ricevi | Scegli questo canale quando |
|---|---|---|
| **Vesta** | Solo hotfix | L'organizzazione deve rimanere su una versione collaudata per la massima stabilità |
| **Nova** | Nuove funzionalità a ogni rilascio | Desideri nuove funzionalità a ogni rilascio |

Seleziona un canale e fai clic su **Salva**. La modifica ha effetto entro un minuto e DocBits ricarica l'applicazione (comprese le altre schede aperte) in modo che utilizzi il nuovo canale. La scelta vale per l'intera organizzazione: concordala quindi con le persone che gestiscono i tuoi processi DocBits prima di modificarla. Consulta le [Note di rilascio](../../../../overview-and-basics/release-notes/README.md) per il contenuto di ogni rilascio.

{% hint style="warning" %}
In alcuni ambienti il canale è bloccato. Entrambe le opzioni sono quindi disattivate, **Salva** è disabilitato e la sezione mostra «The release channel is locked for this environment right now. Contact support if you need to switch.» In tal caso contatta il supporto DocBits.
{% endhint %}

Alcune funzioni di Appearance (temi dell'organizzazione) sono disponibili solo sul canale Nova; vedi [Appearance](../../appearance.md).

## Autenticazione a due fattori

La sezione **Autenticazione a due fattori** consente a un amministratore dell'organizzazione di richiedere a ogni membro di confermare l'accesso con password tramite un secondo fattore. Gli accessi con single sign-on (SSO) sono esclusi, perché l'identity provider applica già l'MFA. Il pannello **Adozione del MFA** mostra quanti membri utilizzano già un secondo fattore. Attivando il requisito, gli accessi con password dei membri senza secondo fattore vengono bloccati finché non lo hanno configurato; al successivo accesso vengono guidati nella registrazione. Leggi prima [Autenticazione a due fattori (Admin)](two-factor-authentication.md).

## Assistenti

La sezione **Assistenti** (solo per gli amministratori dell'organizzazione) contiene tre interruttori. Ogni interruttore salva immediatamente quando lo modifichi e mostra un messaggio di conferma; non c'è alcun pulsante Salva.

| Interruttore | Cosa fa | Predefinito |
|---|---|---|
| **Assistente impostazioni** (*Attiva l'assistente delle impostazioni*) | Una chat nell'area delle impostazioni che legge la configurazione della tua organizzazione e risponde alle domande al riguardo. Una modifica viene eseguita solo dopo che un amministratore ha confermato un'anteprima. | Disattivato |
| **Assistente di convalida** (*Attiva l'assistente di convalida*) | Una chat nella convalida dei documenti che spiega quali campi bloccano il documento aperto e perché. Può usarla ogni utente che può aprire un documento; non può modificare impostazioni o valori. | Disattivato |
| **Voce narrante dei video esplicativi** | Consente alle spiegazioni dell'assistente di convalida di riprodurre una narrazione parlata. Se disattivata, le spiegazioni vengono riprodotte in silenzio con i sottotitoli. | Attivata, ma l'interruttore può essere modificato solo mentre l'assistente di convalida è attivo («Enable the validation assistant to change this preference.») |

Vedi [Settings Assistant](../../settings-assistant/README.md).

<figure><img src="../../../../.gitbook/assets/company-assistants-20261207-it.png" alt="Sezione Assistenti espansa con gli interruttori Assistente impostazioni, Assistente di convalida e Voce narrante dei video esplicativi"><figcaption><p>La sezione Assistenti con i suoi tre interruttori.</p></figcaption></figure>

## Impostazioni correlate

* **Preferenze aziendali** (modello di data e formato degli importi): [Preferenze aziendali](company-preferences.md).
* **App-Color** (il colore principale dell'interfaccia) fa parte di **Impostazioni → Organizzazione e accesso → Appearance**: [Definire l'App-Color](defining-app-color-in-company-settings.md) e [Appearance](../../appearance.md).
* **Piano di abbonamento e utilizzo** hanno una pagina propria in **Impostazioni → Piano di abbonamento** (`/settings/subscriptions`): [Piano di abbonamento](../subscription-plan/README.md).

**Quale organizzazione è attiva?** · [Gestione e consegna](../../../../practice/50-cases.md#set-9)
