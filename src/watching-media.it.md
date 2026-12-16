# Guardare film e serie: guida utente

Questa guida spiega come **guardare** film e serie su Starfed. Non parla di
richiedere nuovi titoli (quello avviene in Seer, vedi il riferimento nella
sezione 3). Copre i due modi per guardare da **https://watch.sardiniangale.org**,
gli avvisi da leggere prima di usare l'opzione istantanea e come guardare su TV,
telefono o computer con altre app.

Non serve alcuna competenza tecnica. Bloccato/a? Scrivi a **info@starfed.org**
o chiedi in **#help:cadaxity.it** su https://matrix.to/#/#help:cadaxity.it

---

## 1. La porta d'ingresso: watch.sardiniangale.org

Apri **https://watch.sardiniangale.org** in un qualsiasi browser. Atterri su
una pagina che dice "Two ways to watch. Same kitchen." ("Due modi per guardare.
La stessa cucina.") e mostra due grandi pulsanti:

| Pulsante | Cosa significa | Ideale per |
|---|---|---|
| **Dine in** | Guardare dalla **nostra libreria** (Jellyfin, con marchio Odyssey). Richiedi un titolo in anticipo in Seer, viene aggiunto alla libreria, poi lo guardi. | Grande schermo, qualità migliore, scelta più ampia. Costa un po' di attesa. |
| **Fast food** | **Guarda ora** da siti di streaming di terze parti, senza attesa. | Qualcosa proprio in questo momento. |

Pensala come la cucina di un ristorante: dine in è il menu completo cucinato
per te (più lento, migliore, più scelta), fast food è ciò che è subito al banco
(veloce, ma menu limitato e qualità variabile).

---

## 2. Dine in: guardare dalla nostra libreria (Jellyfin / Odyssey)

### 2.1 Cosa ottieni

- La nostra libreria di **Film** e **Serie**, memorizzata sui nostri server.
- Qualità piena e uniforme: tutto è standardizzato su **1080p, H.264, colori
  standard (SDR), file MP4 con file di sottotitoli esterni**. Anche se un film era
  in origine 4K o HDR, teniamo una versione che si riproduce ovunque, su ogni
  dispositivo, senza impostazioni speciali.
- La tua schermata principale mostra **Continua a guardare**, **Prossimo
  episodio** (il prossimo episodio delle serie che segui), **Ultimi film**,
  **Ultime serie** e **I miei media**.
- Il tuo avanzamento, i preferiti e le playlist sono salvati sul tuo account.

### 2.2 Accedere

1. Apri **https://jellyfin.sardiniangale.org**.
2. Clicca il pulsante **Keystone**. Vieni mandato/a a
   **https://keystone.starfed.org/**, dove accedi con il tuo solito nome utente
   Starfed, la password e il codice dell'autenticatore, esattamente come per la chat.
3. Vieni riportato/a su Jellyfin, autenticato/a.

Importante: non c'è **nessun modulo nome utente/password** su Jellyfin per gli
utenti normali, e non funzionerebbe comunque: l'accesso con password è spento e
bloccato ai margini. Il tuo unico accesso è Keystone. Nelle app native (TV,
telefono), usa invece **Quick Connect**, vedi sezione 5.

### 2.3 Cosa significa "qualità" qui, in parole semplici

Memorizziamo una versione standardizzata di ogni titolo così il tuo dispositivo
la riproduce direttamente (si chiama **direct play**). Il tuo dispositivo non
deve convertire nulla, quindi la riproduzione parte veloce e appare uniforme.
Nel raro caso in cui l'audio o il contenitore richiedano un confezionamento
leggero (remux) o il suono debba essere convertito, è comunque consentito. La
**conversione video completa (transcoding) è spenta di proposito**: invece di
convertire lentamente un file durante la riproduzione, il server si rifiuta
semplicemente di farlo, quindi se qualcosa non parte, avvisaci nella stanza di
aiuto invece di aspettare un indicatore di caricamento.

Sottotitoli: i file di sottotitoli esterni (SRT) sono supportati e possono essere
cambiati nel lettore.

### 2.4 Se ti trovi in Australia

Se ti trovi in Australia, il nostro DNS ti manda automaticamente a una seconda
copia della libreria che gira a **Sydney**, così il video parte più velocemente
e usa meno del tuo limite di dati. Ha una cache locale dei titoli più popolari.
Accedi allo stesso modo (Keystone) e vedi la stessa libreria. Non devi fare nulla;
avviene automaticamente in base a dove ti trovi.

---

## 3. Fast food: guarda ora (stream di terze parti)

Fast food è su **https://watch.sardiniangale.org/fast/** (il pulsante nella
pagina di atterraggio dice "Enter the menu").

### 3.1 Cos'è

Una pagina browser integrata che cerca in un catalogo di **film e serie popolari**
(metadati da TMDB) e li riproduce tramite **siti di streaming di terze parti**
(chiamati vidsrc e vixsrc). Nulla viene aggiunto alla nostra libreria e nulla viene
scaricato sui nostri server; il video arriva da quei siti di terze parti
 direttamente al tuo schermo.

### 3.2 Accedere

La prima volta vieni mandato/a a **Keystone** (keystone.starfed.org) e accedi con
il tuo nome utente Starfed, la password e il codice dell'autenticatore. La sessione
dura **30 giorni** (un mese), poi accedi di nuovo. Dopo di che, "Enter the menu"
entra direttamente.

### 3.3 Avvisi: leggili prima della tua prima visione fast food

- **Non digitare mai la tua password, i dati di pagamento o il login Keystone nel
  lettore video o in qualsiasi pagina che apre.** Il lettore non te li chiederà mai
  legitimamente. L'unico posto in cui inserisci mai il tuo login Starfed è
  **keystone.starfed.org**. Anche la pagina del lettore mostra questo avviso a schermo.
- **Non installare nulla** di cui le pagine del lettore parlano (niente "scarica
  questo lettore", niente estensioni del browser, niente app). Guardare avviene nella
  scheda del browser, non serve nient'altro.
- I siti di terze parti mostrano i **loro annunci e i loro tracker**. Non li
  controlliamo, non li verifichiamo e non li rimuoviamo. Se una pagina di un anuncio
  sembra sospetta, chiudi la scheda e avvisaci nella stanza di aiuto.
- **La selezione è limitata ai titoli popolari.** Se non trovi qualcosa, probabilmente
  non è nel catalogo fast food. Usa Dine in (richiedilo in Seer) per qualsiasi altra cosa.
- **La qualità è incostante**: alcuni titoli sono ottimi, altri sono sfocati o hanno
  l'audio sbagliato. C'è un indicatore di qualità e un selettore di Sorgente (siti
  mirror) nella barra degli strumenti del lettore se una sorgente è cattiva; prova
  un'altra sorgente.
- Lingua audio: l'audio predefinito è in italiano dove disponibile; l'**opzione
  di ultima istanza in nuova scheda (vixsrc)** ti permette di cambiare lingua audio
  (italiano/inglese). Apre in una **nuova scheda di proposito** e usala solo quando
  ti serve una traccia audio diversa.
- Il tuo **Continua a guardare** e la tua **Lista** sono salvati nel tuo browser,
  legati al tuo account Keystone. Cancellare i dati del sito del browser li cancella.

### 3.4 Come guardare qualcosa

1. Apri https://watch.sardiniangale.org e clicca **Enter the menu**
   (accedi con Keystone se richiesto).
2. Sfoglia le righe della home oppure usa la **ricerca** per trovare un film o una serie.
3. Clicca il titolo. Nella pagina del titolo vedi i dettagli e, per le serie,
   l'elenco di stagioni ed episodi.
4. Premi **play**. Il video si carica nel lettore integrato (vidsrc di default).
5. Nel lettore puoi: pausa/play, avanzamento, cambiare la **qualità**, cambiare
   **Sorgente** (mirror), andare in **modalità teatro** (nasconde la pagina intorno
   al video), andare a schermo intero e, con i telecomandi TV, usare indietro/avanti.
6. C'è un interruttore di **modalità compatibilità** se il lettore si comporta male
   nel tuo browser; provalo se i controlli si sovrappongono o il video non parte.
7. Per riprendere dopo: il titolo appare in **Continua a guardare** nella home e
   riprende da dove ti eri fermato/a.
8. Per salvarlo: **La mia lista** (un pulsante più sui titoli). È memorizzata nel
   tuo browser per account.
9. Sul telefono puoi **Aggiungere alla schermata Home**: la pagina si apre poi come
   un'app con l'icona di Odyssey.

### 3.5 Se il lettore non collabora

- Prova il selettore di **Sorgente** (un altro mirror).
- Prova la **modalità compatibilità**.
- Ricarica la pagina. Se una ricerca mostra un errore invece dei risultati, premi
  **Retry** una volta; non continuare a ricaricare.
- Prova l'opzione di ultima istanza in nuova scheda solo per una traccia audio diversa.
- Se continua a non andare, controlla https://status.starfed.org/ e chiedi nella
  stanza di aiuto con il nome del titolo.

---

## 4. Dine in vs fast food: confronto rapido

| | Dine in (libreria Jellyfin) | Fast food (/fast/) |
|---|---|---|
| Dove | https://jellyfin.sardiniangale.org | https://watch.sardiniangale.org/fast/ |
| Cosa guardi | La nostra libreria (Film, Serie) | Titoli popolari da siti di terze parti |
| Tempo di attesa | Il titolo va prima richiesto (Seer) e aggiunto | Istantaneo |
| Qualità | Versione standard 1080p uniforme | Incostante |
| Annunci/tracker | Nessuno da parte nostra | I siti di terze parti mostrano i loro annunci/tracker |
| Accesso | Keystone | Keystone (sessione di 30 giorni) |
| Funziona su | Browser + molte app e TV (sezione 5) | Browser (anche app home del telefono) |
| La tua cronologia | Salvata sul tuo account (lato server) | Salvata nel tuo browser (per account) |
| Password nel lettore | N/D | Non inserirne mai, vedi avvisi |

Regola pratica: **vuoi qualcosa di specifico e di buono? Dine in.** **Vuoi
qualcosa subito e è un titolo popolare? Fast food.**

---

## 5. Guardare su TV, telefono o computer con altre app (client Jellyfin esterni)

La libreria (Dine in) è un server **Jellyfin**, quindi puoi usare qualsiasi buona
app Jellyfin, non solo il browser. Fast food funziona solo nella pagina browser;
non esiste un'app per quello.

### 5.1 L'unica regola: accedi con Quick Connect o SSO, mai con una password

Gli account normali **non hanno una password** sul nostro Jellyfin (l'accesso con
password è disabilitato e bloccato). In un'app, accedi in uno di questi due modi:

- **Quick Connect** (funziona in tutte le app di tipo ufficiale): l'app ti mostra
  un codice breve, e tu lo approvi da un browser già autenticato.
- **Pulsante SSO** (se l'app lo ha): apre Keystone, accedi lì e l'app è autenticata.

Se un'app offre solo una casella nome utente + password, non può farti accedere.

### 5.2 Quick Connect, passo dopo passo

1. Nell'app, scegli **Aggiungi server** (o "Connetti al server") e inserisci
   l'indirizzo: **https://jellyfin.sardiniangale.org**
2. Nella schermata di login dell'app, scegli **Quick Connect**. L'app mostra un
   codice (e a volte un QR code).
3. Su un browser di computer o telefono, apri **https://jellyfin.sardiniangale.org**
   e accedi con il pulsante **Keystone**.
4. In Jellyfin, apri il tuo **menu utente (in alto a destra) -> Quick Connect**
   (chiamato anche "Autorizza Quick Connect"), inserisci il codice dell'app e approva.
5. L'app è ora autenticata come il tuo account. Continua a guardare e impostazioni
   ti seguono.

Se l'app ha invece un pulsante SSO/Keystone, usa quello: apre Keystone, accedi con
nome utente + password + codice dell'autenticatore e torni nell'app, autenticato/a.

### 5.3 Quale app su quale dispositivo

| Dispositivo | App da usare | Accesso |
|---|---|---|
| Qualsiasi computer, browser | Solo https://jellyfin.sardiniangale.org | Pulsante Keystone |
| Telefono/tablet Android | Jellyfin (Google Play / F-Droid) | Quick Connect o SSO |
| Android TV / Fire TV | Jellyfin per Android TV / Fire TV | Quick Connect o SSO |
| iPhone / iPad | Swiftfin, oppure Infuse (a pagamento) | Quick Connect o SSO |
| Apple TV | Swiftfin, oppure Infuse (a pagamento) | Quick Connect o SSO |
| Computer Windows / macOS / Linux | Jellyfin Media Player (app desktop) o il browser | Quick Connect o SSO |
| Kodi | Plugin Jellyfin per Kodi | Quick Connect o SSO |

Note:

- Testiamo di più il browser e le app ufficiali Jellyfin. Altre app (Swiftfin,
  Infuse, Kodi) funzionano generalmente perché supportano Quick Connect/SSO, ma non
  possiamo testarle tutte: se una si comporta male, chiedi nella stanza di aiuto e
  usa intanto il browser.
- Nell'app, punta a **https://jellyfin.sardiniangale.org** (non il portale watch,
  non Seer).
- Una volta autenticato/a, l'app mostra le stesse librerie Film e Serie, il tuo
  Continua a guardare e ti permette di scegliere sottotitoli e tracce audio nel lettore.
- Alcune app offrono download offline. Se offerte, le copie scaricate restano solo
  su quel dispositivo.
- Se un'app chiede un "nome" del server, va bene qualsiasi cosa, es. "Odyssey".

### 5.4 Problemi di riproduzione in un'app

Poiché la transcodifica video è disabilitata lato server (sezione 2.3), un titolo che
non può essere riprodotto direttamente fallisce subito invece di bufferizzare all'infinito.
Se un titolo fallisce in un'app: prova il browser, prova un'altra app, poi dicci quale
titolo e quale app nella stanza di aiuto. Controlla anche https://status.starfed.org/.

---

## 6. Richiedere qualcosa che non è in libreria (solo un puntatore)

Questa guida parla di guardare. Per far aggiungere un titolo alla libreria, usa
**Seer** su **https://seer.sardiniangale.org/** (accedi tramite Jellyfin Quick
Connect, stessa idea della sezione 5.2). Cerca il titolo, richiedilo e, una volta
approvato e scaricato, appare in Jellyfin sotto Dine in.

---

## 7. La privacy in un paragrafo

Dine in (Jellyfin) tiene la tua visione sui nostri server: il tuo account, l'avanzamento
e i file video restano da noi, e gli spettatori australiani vengono instradati sulla nostra
copia di Sydney della stessa libreria. Fast food è diverso per costruzione: il video e il
lettore vengono da siti di terze parti, che vedono il loro traffico e mostrano i loro
annunci. Non ti chiederemo mai la password nel lettore e le uniche pagine di login che
dovresti mai usare sono **keystone.starfed.org** (il tuo login Starfed) e le pagine dei
servizi Starfed stessi.

---

## 8. Ottenere aiuto

- Stanza di chat: **#help:cadaxity.it**, aprila su
  https://matrix.to/#/#help:cadaxity.it
- Email: **info@starfed.org**
- Stato dei servizi: https://status.starfed.org/

Dicci: quale opzione hai usato (Dine in o Fast food), il titolo esatto, quale
dispositivo/app e cosa è successo. Uno screenshot aiuta (oscura qualsiasi cosa privata).

---

## 9. Riferimento rapido

| Attività | Dove |
|---|---|
| Porta d'ingresso (due modi per guardare) | https://watch.sardiniangale.org |
| Guardare dalla nostra libreria (browser) | https://jellyfin.sardiniangale.org |
| Guarda ora, stream di terze parti | https://watch.sardiniangale.org/fast/ (accesso Keystone) |
| Richiedere un nuovo titolo | https://seer.sardiniangale.org/ |
| Accedere ovunque | Keystone su https://keystone.starfed.org/ (nome utente + password + codice autenticatore) |
| Accedere da app TV/telefono | Server https://jellyfin.sardiniangale.org, poi Quick Connect o SSO |
| Pagina di stato | https://status.starfed.org/ |
| Aiuto | info@starfed.org oppure #help:cadaxity.it (https://matrix.to/#/#help:cadaxity.it) |

---

## 10. Glossario (in parole semplici)

- **Libreria**: la nostra raccolta di film e serie sui nostri server.
- **Jellyfin**: il software che serve la nostra libreria alle tue app. "Odyssey" è il
  nome/marchio della nostra pagina web Jellyfin.
- **Dine in**: il nome della pagina di atterraggio per "richiedilo, poi guardalo dalla
  nostra libreria".
- **Fast food**: il nome della pagina di atterraggio per "guarda ora da siti di terze parti".
- **Seer**: il portale delle richieste dove chiedi che i titoli vengano aggiunti alla libreria.
- **Direct play**: il tuo dispositivo riproduce il file così com'è, senza conversioni.
  Veloce e affidabile.
- **Transcodifica**: il server che converte il video al volo. Spenta di proposito per i
  nostri utenti; vedi sezione 2.3.
- **Remux**: riconfezionare il file in un contenitore diverso senza ricodificare il video.
  Economico, ancora consentito.
- **1080p H.264 SDR MP4 + SRT**: il nostro formato di riproduzione standard: Full HD,
  video ovunque compatibile, colori standard, contenitore MP4, file di sottotitoli esterni.
- **Quick Connect**: accesso per le app: l'app mostra un codice, tu lo approvi in un browser
  già autenticato. Nessuna password necessaria.
- **SSO**: single sign-on tramite Keystone, lo stesso login che usi per la chat.
- **TMDB**: il database di film che la pagina fast food usa per titoli, poster e descrizioni.
- **vidsrc / vixsrc**: i siti di streaming di terze parti dietro fast food. vidsrc è integrato
  nella pagina; vixsrc apre in una nuova scheda ed è solo per cambiare lingua audio.
- **Embed / iframe**: una pagina web mostrata dentro un'altra pagina. Il lettore fast food
  è una pagina di terze parti integrata.
- **Sorgente / mirror**: una copia alternativa dello stesso stream di terze parti; cambiala
  se una è lenta o rotta.
- **Continua a guardare / La mia lista**: i tuoi punti di ripresa e i titoli salvati nella
  pagina fast food (memorizzati nel tuo browser).
- **Aggiungi alla schermata Home (PWA)**: fa aprire la pagina fast food come un'icona app
  sul tuo telefono.
- **POP (Sydney)**: il nostro secondo server in Australia a cui gli spettatori australiani
  vengono instradati automaticamente per una riproduzione più veloce.
