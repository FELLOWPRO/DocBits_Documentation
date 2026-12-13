# Appearance

**Appearance** consente a un amministratore di dare alla copia di DocBits dell'organizzazione un aspetto proprio: il colore principale dell'app, un tema di colori per la modalità chiara e scura, raggio degli angoli, densità, ombre e carattere. Tutti i membri dell'organizzazione vedono il risultato dopo il successivo caricamento della pagina. Non cambia mai il layout né ciò che fa una funzione, solo come viene disegnata.

> **Accesso:** Appearance è una pagina riservata agli amministratori. Apri **Impostazioni → Organizzazione e accesso → Aspetto**.

## Chi può modificarlo

Solo gli amministratori dell'organizzazione possono aprire la pagina e salvare o reimpostare un tema. Tutti gli altri membri dell'organizzazione vedono solo il risultato.

## Struttura della pagina

La barra superiore in alto a destra contiene quattro pulsanti che valgono per l'intera pagina:

| Pulsante | Cosa fa |
|---|---|
| **Import JSON** | Carica un file di tema (`.json`) nell'editor. Nulla viene salvato finché non fai clic su **Save**. |
| **Export** | Scarica come file `.json` il tema attualmente mostrato nell'editor. Disattivato finché il tema contiene un errore (per esempio una riga di override non valida). |
| **Reset theme** | Dopo una conferma, rimuove il tema salvato dell'organizzazione. Disattivato finché per l'organizzazione non è stato salvato alcun tema. |
| **Save** | Salva la pagina: l'App-Color e il tema in un unico passaggio. Disattivato finché non è cambiato qualcosa. |

Sotto la barra la pagina mostra queste schede, dall'alto in basso. Sugli schermi larghi (1280 px e oltre) sono in una colonna a sinistra e la **Preview** resta visibile a destra; sugli schermi più stretti l'anteprima passa sotto le schede.

| Scheda | Cosa contiene |
|---|---|
| **Templates** | Tre temi di partenza già pronti (DocBits Default, Christmas, Purple Glossy). **Apply** ne carica uno nell'editor (non ancora salvato); **Download** salva il suo file `.json`. |
| **App-Color** | Il colore principale dell'interfaccia, usato per esempio per distinguere gli ambienti di test, sandbox e produzione. Vedi [Definire l'App-Color](global-settings/company-information/defining-app-color-in-company-settings.md). |
| **General** | Nome del tema (fino a 64 caratteri), **Font**, **Corner radius**, **Density** e **Shadow**. |
| **Colours** | Schede **Light** e **Dark** con un campo colore per ogni colore, raggruppati in Surfaces, Brand, Neutrals, Status, Charts e, se presente, Other. Un elenco **Derived colours** ripiegato e in sola lettura mostra i colori che DocBits calcola a partire dai precedenti (stati hover, anelli di focus e simili). |
| **Advanced overrides** | Una riga `--token: value` per voce, per il caso raro in cui i controlli qui sopra non bastino. |

Un solo **Save** copre tutte le schede. Non esiste un salvataggio separato per l'App-Color.

<figure><img src="../../.gitbook/assets/appearance-page-20261207-it.png" alt="Pagina Aspetto con la barra superiore, le schede Modelli, Colore dell'app, Generale e Colori e il pannello Anteprima"><figcaption><p>La pagina Aspetto: barra superiore con Importa JSON, Esportazione, Reimposta il tema e Salva, le schede a sinistra e l'Anteprima a destra.</p></figcaption></figure>

{% hint style="warning" %}
**Organisation themes are not available for this organisation.** Se la pagina mostra questo avviso, il servizio dei temi non risponde per la tua organizzazione, cosa che accade quando l'organizzazione non è sul canale di rilascio Nova (vedi [Company Information](global-settings/company-information/README.md)). Applicare i template, salvare e reimpostare il tema sono quindi disattivati e resta attivo il tema predefinito di DocBits. La scheda App-Color continua a funzionare e può ancora essere salvata.
{% endhint %}

### Modificare i colori

Ogni colore ha un campione (cliccalo per aprire il selettore di colore del browser) e accanto un campo esadecimale in cui puoi digitare o incollare. Lascia un colore vuoto per mantenere il valore predefinito di DocBits per quel colore: il campo mostra il valore predefinito come segnaposto e il campione ha un bordo tratteggiato finché è vuoto. Il pulsante di cancellazione accanto a un campo lo svuota di nuovo. Passa tra le schede **Light** / **Dark** per impostare l'altra modalità; un colore che non imposti per la modalità scura mantiene il proprio valore predefinito DocBits per lo scuro e non copia il valore chiaro.

<figure><img src="../../.gitbook/assets/appearance-colours-dark-20261207-it.png" alt="Scheda Colori con la modalità Buio selezionata accanto all'Anteprima"><figcaption><p>La scheda Colori con la modalità Buio (Leggero / Buio). L'Anteprima mostra il risultato in modalità scura.</p></figcaption></figure>

{% hint style="info" %}
I colori si inseriscono in esadecimale: `#rrggbb` oppure `#rrggbbaa` (con alfa). Nomi di colore e valori `rgb()` non sono accettati, anche se il messaggio di errore del campo cita `rgb()`.
{% endhint %}

### Raggio degli angoli, densità, ombra e carattere

* **Corner radius**: `None`, `Small`, `Medium` (predefinito), `Large` o `Extra large`. Controlla quanto sono arrotondati schede, pulsanti, campi di input e finestre di dialogo, in tutta l'app.
* **Density**: `Compact`, `Comfortable` (predefinito) o `Spacious`. Controlla l'altezza di pulsanti, campi di input e righe di tabella e la dimensione di testo di base.
* **Shadow**: `None`, `Subtle`, `Default` o `Strong`. Controlla quanto sono marcate le ombre degli elementi in rilievo.
* **Font**: un breve elenco di caratteri inclusi (Geist è quello predefinito di DocBits; anche Inter, Roboto, IBM Plex Sans, Source Sans 3, Nunito Sans, Manrope, Kanit oppure **System**, il carattere di sistema del visitatore). Ogni carattere è già incluso, non c'è nulla da caricare.

### Advanced overrides

Per un design token che i controlli qui sopra non espongono direttamente (ad esempio un'altezza specifica di una riga di tabella), aggiungi una riga sotto **Advanced overrides**:

```
--table-row-h: 30px
```

Un override per riga, `--token: value`, al massimo 100 righe, ogni valore fino a 64 caratteri. Una riga non valida (sintassi errata, token duplicato, token sconosciuto, token che non può essere personalizzato, valore vietato o troppo lungo, oppure valore che non corrisponde a ciò che il token si aspetta) viene elencata come errore sotto il riquadro. **Finché una riga è non valida, il tema non può essere salvato né esportato**: correggi o elimina prima la riga. Un'App-Color modificata può comunque essere salvata nel frattempo.

<figure><img src="../../.gitbook/assets/appearance-overrides-error-20261207-it.png" alt="Campo Sovrascritture avanzate con una riga non valida, il messaggio di errore e il pulsante Salva disattivato"><figcaption><p>Una riga di override non valida mostra un errore («Riga 1: scrivi un --token: valore per riga.») e mantiene disattivato Salva.</p></figcaption></figure>

## Anteprima

Le modifiche al tema aggiornano subito il pannello **Preview**, senza influire su ciò che vedono gli altri. L'anteprima ha schede proprie (Overview, Buttons, Forms, Surfaces, Indicators), così puoi controllare contrasto e leggibilità nelle parti dell'interfaccia più sensibili al colore. Se una modifica rende il tema non valido, l'anteprima continua a mostrare l'ultima versione valida.

L'unica eccezione è l'**App-Color**: mentre digiti o scegli un colore, DocBits lo applica dal vivo all'applicazione reale nella tua sessione del browser (intestazione, pulsanti, schede), non solo all'anteprima. Gli altri utenti non vedono nulla finché non fai clic su **Save**. Se lasci la pagina senza salvare, viene ripristinato il colore precedente.

## Salvare e reimpostare

* **Save** scrive l'App-Color e il tema per tutta l'organizzazione. È disattivato finché non è cambiato qualcosa. La parte del tema viene salvata solo se è valida e i temi dell'organizzazione sono disponibili. Dopo un salvataggio riuscito, tutti vedono la modifica dopo il successivo caricamento della pagina.
* **Reset theme** chiede conferma («Remove the organisation theme and return to the default look?»), poi rimuove il tema salvato dell'organizzazione e riporta tutti al tema predefinito di DocBits. **Non** cambia l'App-Color; per quella usa il pulsante **Reset** della scheda App-Color. Una reimpostazione non può essere annullata dalla pagina: i colori vanno reinseriti o reimportati.
* Un salvataggio o una reimpostazione che fallisce elenca il problema sopra l'editor e lascia la pagina com'era.

<figure><img src="../../.gitbook/assets/appearance-reset-dialog-20261207-it.png" alt="Finestra di conferma per rimuovere il tema dell'organizzazione"><figcaption><p>La finestra di conferma Reimposta il tema. Annulla lascia invariato il tema salvato.</p></figcaption></figure>

Non ci sono controlli di contrasto prima del salvataggio; vedi [Suggerimenti](#suggerimenti).

## Esportare e importare

* **Export** scarica il tema attualmente mostrato nell'editor (salvato o no) come file `.json` con il nome del tema. Il file contiene solo i colori che hai impostato più raggio, densità, carattere e, se modificati, ombra e override. **Non** è una palette completa. Per ottenere un file o uno stato dell'editor con la palette completa, applica prima il template **DocBits Default**.
* **Import JSON** legge un file di tema `.json` e lo carica nell'editor. Deve comunque essere rivisto e salvato per avere effetto. Un file non valido, o più grande di 32 KB, viene rifiutato con un errore e nulla cambia. L'App-Color non fa parte del file del tema.

L'export è un modo comodo per salvare un tema prima di sperimentare, o per copiare l'aspetto di un'organizzazione in un'altra.

## Cosa vedono gli utenti

Una volta salvato, il tema si applica all'intera applicazione, ogni pagina in modalità chiara e scura, per ogni membro dell'organizzazione dopo il successivo caricamento della pagina (non subito per le sessioni già aperte). Le sub-organizzazioni e gli account fornitore ereditano il tema dell'organizzazione principale. La reimpostazione riporta tutti all'aspetto predefinito di DocBits al successivo caricamento della pagina, come se non fosse mai stato impostato un tema dell'organizzazione.

## Suggerimenti

* **Controlla il contrasto in entrambe le modalità.** L'editor non avvisa delle combinazioni a basso contrasto (per esempio un colore di brand chiaro con testo chiaro). Usa le schede Light e Dark dell'anteprima per verificare che il testo resti leggibile prima di salvare.
* **Non toccare i colori di stato se non hai un motivo per cambiarli.** I colori di errore, successo, avviso e informazione mantengono il loro significato in tutta l'applicazione; cambiarli può far sembrare un errore un successo a prima vista.
* **Parti da una palette completa.** Applica il template **DocBits Default** per avere un valore da cui modificare per ogni colore di base, invece di indovinare quali colori esistono.
* **Un cambio di tema riguarda ogni utente dell'organizzazione al successivo caricamento della pagina.** Non esiste un'anteprima per un sottoinsieme di utenti; prova tu stesso il risultato in modalità chiara e scura prima di dire al team che è pronto.
