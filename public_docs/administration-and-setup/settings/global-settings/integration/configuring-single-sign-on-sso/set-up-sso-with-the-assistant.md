---
description: >-
  Lasciati guidare dal Settings Assistant nella configurazione dell’SSO: valori,
  file, un vero accesso di prova e, se lo desideri, un accesso più rigoroso in seguito.
---

# Configurare l’SSO con il Settings Assistant

Il Settings Assistant ti guida passo dopo passo nel single sign-on (SSO). Mostra i valori di DocBits che ti servono presso il tuo identity provider, controlla il file che ricevi in cambio, attende un vero accesso di prova e poi propone di proteggere l’accesso. Confermi tu ogni passaggio che esegui presso il provider. DocBits non modifica nulla prima del tuo clic.

Preferisci procedere manualmente? Vedi [Configurazione del Single Sign-On (SSO)](README.md).

## Prima di iniziare

* Sei amministratore della tua organizzazione in DocBits.
* Tu, o un collega, avete l’accesso amministrativo all’identity provider: Infor OS Portal V2, Infor Ming.le Portal V1, Microsoft Entra ID o un altro provider SAML 2.0.
* Hai un utente di prova con lo **stesso indirizzo e-mail** in DocBits e presso il provider.

## Avviare la configurazione

Apri il Settings Assistant e chiedi, per esempio:

* «Configura SSO»
* «Come collego l’SSO di Infor?»
* «Gli utenti devono accedere solo con SSO»

Poi fai clic su **Configura SSO passo dopo passo** sotto la risposta.

<figure><img src="../../../../../.gitbook/assets/sso-assistant-chat-20261223-it.png" alt="Risposta del Settings Assistant a una domanda sull’SSO con il pulsante Configura SSO passo dopo passo"><figcaption><p>L’assistente propone la configurazione guidata sotto la sua risposta.</p></figcaption></figure>

Puoi anche aprire **Impostazioni → Sistema e amministrazione → Integrazione e SSO** e fare clic su **Configura SSO con l’assistente**. Il modo più rapido: scrivi `/sso` nella chat e la configurazione si apre subito.

L’assistente ti chiede di confermare ciò che hai fatto presso il provider e contrassegna con un segno di spunta ogni passaggio completato. Fai clic su un passaggio completato per rivederlo. Puoi interrompere in qualsiasi momento: l’assistente riprende dal passaggio in cui ti eri fermato.

{% hint style="info" %}
Se vedi _La configurazione SSO non è ancora disponibile per questa organizzazione_, usa la [guida manuale](README.md).
{% endhint %}

## Esempio: collegare Infor OS Portal V2

In questo esempio Anna è l’amministratrice di un’azienda dimostrativa e Ben è l’utente di prova.

### 1. Scegli il provider

Seleziona **Infor OS Portal V2** e fai clic su **Avanti**. Tutti i passaggi, i nomi dei campi e i percorsi di menu successivi dipendono da questa scelta.

<figure><img src="../../../../../.gitbook/assets/sso-assistant-provider-20261223-it.png" alt="Selezione del provider con Infor OS Portal V2, Infor Ming.le Portal V1, Microsoft Entra ID e Un altro provider SAML"><figcaption><p>Scegli l’identity provider della tua organizzazione.</p></figcaption></figure>

### 2. Ottenere i valori da DocBits

L’assistente mostra l’**ID entità**, l’**URL SSO** e l’**URL SLO** della tua organizzazione e offre il certificato e i metadati come file.

<figure><img src="../../../../../.gitbook/assets/sso-assistant-values-20261223-it.png" alt="Valori di DocBits con ID entità, URL SSO e URL SLO e i link Scarica certificato e Scarica metadati"><figcaption><p>I valori e i file di DocBits per il tuo provider.</p></figcaption></figure>

### 3. Creare DocBits in Infor

L’assistente indica il percorso di menu in Infor ed elenca ogni campo con il suo valore. Copia ogni valore nel campo con lo stesso nome e usa il certificato scaricato come **Signing Certificate**. Quando il service provider è salvato in Infor, fai clic su **Sì, creato**.

<figure><img src="../../../../../.gitbook/assets/sso-assistant-register-20261223-it.png" alt="Tabella con i campi di Infor, il valore di DocBits per ogni campo e i pulsanti di copia, con il testo di aiuto aperto"><figcaption><p>Ogni campo di Infor con il suo valore di DocBits. <strong>Ho bisogno di aiuto</strong> apre una spiegazione.</p></figcaption></figure>

{% hint style="info" %}
I nomi dei campi e i percorsi di menu sono mostrati in inglese, come li usa il provider. Sotto ogni campo puoi leggere che cosa significa.
{% endhint %}

### 4. Esportare i metadati in Infor

In Infor apri il service provider salvato e scegli **View → Export SAML Metadata**. Salva il file e fai clic su **Sì, esportato**.

### 5. Carica i metadati in DocBits

Inserisci l’**ID tenant** e scegli il file del passaggio 4. DocBits controlla il file e mostra l’emittente, l’indirizzo di accesso e la data di scadenza del certificato. Fai clic su **Salva metadati** quando sono corretti.

<figure><img src="../../../../../.gitbook/assets/sso-assistant-upload-20261223-it.png" alt="Risultato del controllo del file con emittente, indirizzo di accesso e data di scadenza del certificato, e il pulsante Salva metadati"><figcaption><p>DocBits controlla il file prima che tu lo salvi.</p></figcaption></figure>

Se scegli il file sbagliato, l’assistente te lo segnala. Lo scambio più comune riguarda il file di DocBits del passaggio 2:

<figure><img src="../../../../../.gitbook/assets/sso-assistant-wrong-file-20261223-it.png" alt="Messaggio che indica che il file scelto è il file di DocBits del passaggio 2 e che servono i metadati del provider"><figcaption><p>È stato scelto il file di DocBits invece del file di Infor.</p></figcaption></figure>

Puoi annullare il caricamento per 15 minuti con **Annulla modifica**.

### 6. Dominio SSO

Il dominio SSO è la parte degli indirizzi e-mail dei tuoi utenti dopo la @, per esempio _azienda.com_. **DocBits lo inserisce e lo conferma**, quindi questo passaggio non ti blocca. Se il dominio manca, contatta il supporto DocBits.

### 7. Assegna l’utente di prova

Dai a Ben l’accesso a DocBits in Infor e fai clic su **Sì, assegnato**.

### 8. Provare l’accesso

Copia il link di accesso e aprilo in una **finestra privata**, in modo che la tua sessione resti aperta. Ben accede con le credenziali aziendali. L’assistente rileva l’accesso da solo.

<figure><img src="../../../../../.gitbook/assets/sso-assistant-test-20261223-it.png" alt="Passaggio di prova con il link di accesso e il messaggio che l’assistente attende l’accesso di prova"><figcaption><p>L’assistente attende un vero accesso.</p></figcaption></figure>

Se entro cinque minuti non arriva alcun accesso, l’assistente elenca le cause più comuni. Vedi [Se il test non funziona](#se-il-test-non-funziona).

### 9. Aggiungere il riquadro del portale (facoltativo)

Solo per Infor OS Portal V2: aggiungi DocBits come riquadro. Usa il normale indirizzo di DocBits, non l’URL SSO. Se non ti serve un riquadro, fai clic su **Continua (aggiunto o non necessario)**.

### 10. Confermare il risultato

L’assistente mostra chi ha effettuato l’accesso e quando. Se è corretto, fai clic su **Sì, è corretto**. L’SSO è ora configurato.

<figure><img src="../../../../../.gitbook/assets/sso-assistant-confirm-20261223-it.png" alt="Conferma che l’SSO funziona, con il nome dell’utente di prova e l’ora dell’accesso"><figcaption><p>L’accesso di prova è arrivato.</p></figcaption></figure>

## Proteggi l’accesso

Dopo la conferma, l’assistente propone quattro punti. Ognuno è facoltativo.

| Punto | Che cosa fa |
|---|---|
| **Amministratori di emergenza** | Mostra quali amministratori possono ancora accedere con la password. Ne deve restare almeno uno, così potrai raggiungere DocBits se il tuo provider non è disponibile. |
| **Solo SSO** | Gli utenti selezionati non possono più usare una password. |
| **Nuovi utenti** | I nuovi utenti che accedono tramite SSO possono usare solo l’SSO fin dall’inizio. |
| **Obbligo dei due fattori** | Gli utenti devono configurare l’accesso a due fattori. |

**Esempio.** Anna vuole che tutti, tranne gli amministratori di emergenza, usino solo l’SSO:

1. Sotto **Solo SSO** fa clic su **Passa a SSO**. Gli amministratori di emergenza sono già selezionati: un segno di spunta significa che l’utente **mantiene** la password.
2. Fa clic su **Anteprima**. L’assistente elenca ogni utente che verrà modificato e spiega perché un utente non può essere modificato, per esempio perché appartiene anche a un’altra organizzazione.
3. Fa clic su **Sì, esegui**.

<figure><img src="../../../../../.gitbook/assets/sso-assistant-secure-20261223-it.png" alt="I quattro punti per un accesso sicuro con un’anteprima che porta due utenti a Solo SSO"><figcaption><p>L’anteprima nomina ogni utente prima che qualcosa cambi.</p></figcaption></figure>

{% hint style="warning" %}
Gli utenti che porti a «Solo SSO» vengono disconnessi subito. Poi accedono tramite il tuo identity provider.
{% endhint %}

Puoi ripristinare la modifica per 15 minuti con **Annulla modifica**. Dopo, modifica i singoli utenti come descritto in [Accesso solo tramite SSO](../../company-information/sso-only-sign-in.md).

Alla fine l’assistente mostra un riepilogo di ciò che è attivo e di ciò che resta da fare.

<figure><img src="../../../../../.gitbook/assets/sso-assistant-summary-20261223-it.png" alt="Riepilogo SSO con il numero di utenti con Solo SSO, gli amministratori di emergenza e l’impostazione per i nuovi utenti"><figcaption><p>Il riepilogo alla fine della configurazione.</p></figcaption></figure>

## Differenze per altri provider

| Provider | Che cosa cambia |
|---|---|
| Infor Ming.le Portal V1 | Il percorso di menu nel passaggio 3 è **User Management → Security Administration → Service Provider**. Non c’è il passaggio del riquadro. |
| Microsoft Entra ID | Crea un’applicazione aziendale con accesso SAML. Nel passaggio 4 scarica **Federation Metadata XML**. Non c’è il passaggio del riquadro. |
| Un altro provider SAML | I nomi dei campi possono essere diversi. Cerca «IdP metadata» o «SAML metadata» per ottenere il file del passaggio 5. |

## Se il test non funziona

| Causa | Che cosa fare |
|---|---|
| L’URL SSO e l’URL SLO sono invertiti | Confronta entrambi i campi presso il provider con il passaggio 3. |
| È stato caricato il file sbagliato | Fai clic su **Carica un altro file di metadati** e scegli il file del provider. |
| L’indirizzo e-mail è diverso | Usa lo stesso indirizzo per l’utente in DocBits e presso il provider. |
| L’utente non è assegnato | Dai all’utente l’accesso a DocBits presso il provider. |

## Pagine correlate

* [Configurazione del Single Sign-On (SSO)](README.md)
* [Accesso solo tramite SSO](../../company-information/sso-only-sign-in.md)
* [Settings Assistant: cosa può fare la chat](../../../settings-assistant/settings-assistant-chat.md)
