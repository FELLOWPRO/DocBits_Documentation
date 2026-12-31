# Certificati di analisi nella dashboard COA

Devi controllare i dati di un certificato di analisi (COA)? La dashboard COA raccoglie i certificati della tua organizzazione a cui hai accesso. Se conosci l’ID del documento, puoi trovare subito quello che ti interessa.

## Verificare l’accesso

L’organizzazione deve aver abilitato `COA_DASHBOARD`. Se manca la voce di menu o compare un avviso al posto dell’elenco, chiedi all’amministratore di controllare l’attivazione e le tue autorizzazioni. Se necessario, rivolgiti al [supporto tecnico](technical-support-in-docbits/README.md).

<figure><img src="../../.gitbook/assets/diagnostic-coa-it-20261231.png" alt="Avviso di accesso negato alla dashboard COA"><figcaption><p>Se l’accesso è bloccato, usa il pulsante a sinistra per tornare alla dashboard principale.</p></figcaption></figure>

## Trovare un certificato

1. Inserisci l’ID del documento. L’elenco si aggiorna mentre digiti. Ogni nuova ricerca riparte dalla prima pagina.
2. Per filtrare per stato, seleziona l’icona con i cursori accanto alla ricerca. Per vedere di nuovo tutti i certificati, rimuovi i filtri nello stesso menu o seleziona il totale sopra l’elenco.
3. Il pulsante di aggiornamento accanto alle impostazioni delle colonne ricarica i dati mantenendo i filtri. Sotto la tabella puoi cambiare pagina e visualizzare 10, 20, 25 o 50 documenti alla volta.

## Leggere le colonne

La tabella usa **dati di esempio**. I nomi dei campi identificano le colonne corrispondenti.

| Campo | Significato | Esempio |
| --- | --- | --- |
| `Document_id` | Identificativo univoco del certificato | COA-001 |
| `Status` | Stato di elaborazione indicato da un’etichetta colorata | In verifica |
| `Filename` | Nome del file caricato | Campione-001.pdf |
| `Created_on` | Data e ora di creazione | 12/10/2026 alle 09:30 |
| `Sub_org_name` | Sotto-organizzazione di appartenenza | Laboratorio Nord |

Usa le frecce nelle intestazioni per ordinare l’elenco. Trascina le colonne per spostarle. DocBits memorizza la disposizione per il tuo account. L’icona delle colonne accanto alla ricerca consente di [mostrare o nascondere le colonne](dashboard/change-document-columns.md).

## Verificare i dati

Seleziona la riga del certificato. Nella [schermata di validazione](validation-screen/README.md) all’indirizzo `/certificate-of-analysis/:id` puoi controllare i valori estratti, associare i codici a barre ai campi e salvare o esportare il documento.

Consulta anche la [panoramica della dashboard](dashboard/README.md) e la guida ai [filtri per i documenti](dashboard/filtering-documents.md).
