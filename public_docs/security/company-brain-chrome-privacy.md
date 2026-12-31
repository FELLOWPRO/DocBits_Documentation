# Informativa sulla privacy di DocBits Company Brain per Chrome

In vigore dal 17 dicembre 2026 · Versione 1.2.1

DocBits Company Brain consente di cercare informazioni nella base di conoscenza dell’organizzazione, porre domande e salvare ritagli di pagine web o note dal pannello laterale di Chrome. **L’apertura del pannello non invia a DocBits la pagina che stai visualizzando.** Decidi tu cosa acquisire. Prima di salvare, controlla l’anteprima e l’area di lavoro selezionata.

## Cosa succede quando usi l’estensione

- **Accesso.** Scegli Sandbox (Test), Prod (EU) o Prod (US). Accedi sul sito web di DocBits. L’estensione non riceve la tua password. Chrome restituisce un codice di autorizzazione che l’estensione scambia con un token di accesso tramite OAuth con PKCE. Per mostrarti i contenuti disponibili, DocBits tratta i dati del profilo del tuo account, le informazioni sulle organizzazioni di cui fai parte, le tue autorizzazioni e i nomi e gli identificativi delle aree di lavoro e delle basi di conoscenza.
- **Ricerca e chat.** Quando invii una richiesta, l’estensione la trasmette a DocBits insieme alla selezione dell’area di lavoro e della base di conoscenza. Per le domande invia anche l’identificativo della conversazione e la modalità di risposta. DocBits può utilizzare i messaggi precedenti e i passaggi pertinenti per generare una risposta con le relative fonti. Le conversazioni possono essere memorizzate sul server.
- **Ritagli di pagine web.** Quando richiedi un’acquisizione, l’estensione legge temporaneamente il titolo e l’URL della scheda attiva e, a seconda della tua scelta, il testo selezionato, un’area della pagina o il testo dell’articolo. Rimuove i parametri di query e i frammenti dagli URL acquisiti. Titoli, percorsi e testo possono comunque contenere dati personali. Al salvataggio, DocBits riceve il testo dell’anteprima, il titolo e l’eventuale collegamento alla fonte visualizzato, oppure l’URL selezionato. Per le importazioni da URL, il server di DocBits richiede la pagina al sito web di destinazione. Il gestore del sito riceve il percorso richiesto e l’indirizzo di rete del server.
- **Note.** Quando salvi una nota, il titolo e il testo in Markdown vengono inviati alla base di conoscenza selezionata. Chi vi ha accesso può trovare e leggere le note e i ritagli salvati.
- **Scorciatoie da tastiera.** Chrome trasmette all’estensione il comando attivato per aprire il pannello, avviare una domanda o preparare un ritaglio. L’estensione non monitora la cronologia di navigazione e non registra i tasti premuti sulle pagine web.

## Dove avviene il trattamento

Il filtro facoltativo di IA di Chrome seleziona sul tuo dispositivo i paragrafi dell’anteprima. Non invia il testo a un servizio di IA remoto. DocBits gestisce le ricerche, l’indicizzazione e la chat sui propri server. In base alla configurazione della tua organizzazione, i fornitori di servizi di hosting, indicizzazione e IA incaricati per contratto possono trattare i contenuti necessari per queste funzioni, comprese le domande, gli estratti e il contesto della conversazione.

L’estensione si collega tramite HTTPS ai servizi di autenticazione e API di DocBits per l’ambiente selezionato. Per erogare e proteggere il servizio, questi sistemi ricevono dati di connessione come il tuo indirizzo IP e l’ora della richiesta. DocBits utilizza l’infrastruttura di DigitalOcean a Francoforte per l’ambiente di produzione dell’UE e a San Francisco per quello degli Stati Uniti. Utilizza solo una regione approvata dalla tua organizzazione e dati di esempio in Sandbox. Chiedi all’amministratore informazioni sui fornitori, sui luoghi di trattamento e sulle garanzie previste dal contratto della tua organizzazione per eventuali trasferimenti al di fuori dello Spazio economico europeo.

## Archiviazione ed eliminazione

Chrome memorizza localmente l’ambiente selezionato e l’identificativo pubblico del client OAuth finché non cancelli i dati dell’estensione o la disinstalli. Per le scorciatoie in attesa, lo spazio di archiviazione temporaneo della sessione conserva il comando, gli identificativi della scheda e della finestra e l’ora. L’estensione conserva in memoria i token di accesso e le bozze non salvate. La chiusura del pannello termina la sessione locale. Quando esci dall’account viene richiesta anche la revoca del token.

L’uscita dall’account o la rimozione dell’estensione lascia sul server le chat, le note, i ritagli e gli indici di ricerca. La tua organizzazione ne gestisce la conservazione in base al contratto con DocBits, fatti salvi gli obblighi di legge. Per eliminare i contenuti salvati o le conversazioni, rivolgiti all’amministratore dell’area di lavoro. Le copie di backup scadono secondo il piano di backup applicabile. Per i dettagli su hosting, registri e backup, consulta [Archiviazione, conservazione ed eliminazione dei dati](data-storage-and-retention.md).

## Uso limitato

L’uso e il trasferimento dei dati degli utenti da parte di FELLOWPRO AG, comprese le informazioni ricevute tramite le API di Google, sono conformi alle [norme del Chrome Web Store sui dati degli utenti e ai relativi requisiti di uso limitato](https://developer.chrome.com/docs/webstore/program-policies/limited-use). Utilizziamo i dati solo per fornire, proteggere e migliorare le funzioni qui descritte. Non li vendiamo né li utilizziamo per pubblicità, valutazioni del merito creditizio o concessione di prestiti. Li condividiamo solo nei limiti consentiti dalle norme. Il personale e i fornitori di servizi possono leggere i contenuti solo con il tuo consenso specifico, per ragioni di sicurezza o motivi legali, oppure in forma aggregata e anonimizzata per le operazioni interne consentite.

## Responsabilità, diritti e contatti

L’estensione è fornita da FELLOWPRO AG, Anzinger Straße 21a, 85586 Poing, Germania. La tua organizzazione determina la finalità e la base giuridica del trattamento dei contenuti della propria area di lavoro. Quando FELLOWPRO tratta questi contenuti per conto della tua organizzazione, agiamo in qualità di responsabile del trattamento ai sensi del relativo accordo sul trattamento dei dati. Per le nostre attività di gestione degli account e di sicurezza ci basiamo, ove applicabile, sull’esecuzione di un contratto con te e sul nostro legittimo interesse a prevenire gli abusi e a proteggere l’accesso (articolo 6, paragrafo 1, lettere b e f del GDPR).

A seconda della normativa applicabile, puoi richiedere l’accesso ai dati, la rettifica, la cancellazione, la limitazione del trattamento o la portabilità, opporti al trattamento, revocare il consenso con effetto per il futuro e presentare un reclamo a un’autorità di controllo per la protezione dei dati. Per i dati dell’area di lavoro, rivolgiti alla tua organizzazione. Per assistenza, contatta [FELLOWPRO Compliance](mailto:compliance@fellowpro.com) o il nostro [responsabile della protezione dei dati](mailto:info@datenbeschuetzerin.de). Non inviare password o token di accesso.
