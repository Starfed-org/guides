# Guida utente di Cadaxity Chat (Matrix)

Benvenuto/a in Cadaxity Chat, la chat della community Starfed. Questa guida
spiega, in parole semplici, come usare la chat: come accedere, come usare
l'app, come fare chiamate, come collegarsi a IRC e chi controlla quali dati.

Non serve alcuna competenza tecnica per leggerla. Se qualcosa non è chiaro,
chiedi a noi: email **info@starfed.org** oppure entra nella stanza di aiuto
**https://matrix.to/#/#help:cadaxity.it** (questo link apre la stanza nel tuo
browser).

Link rapidi:

| Cosa | Indirizzo |
|---|---|
| Chat nel browser | https://chat.cadaxity.it |
| Accesso / gestione account (Keystone) | https://keystone.starfed.org/ |
| Stanza di aiuto | https://matrix.to/#/#help:cadaxity.it |
| Aiuto via email | info@starfed.org |
| Pagina di stato del servizio | https://status.starfed.org/ |

---

## 1. Avvio rapido

1. Apri **https://chat.cadaxity.it** nel tuo browser.
2. Vieni automaticamente mandato/a a **Keystone** (la nostra pagina di
   accesso unico su keystone.starfed.org). Accedi con il tuo nome utente
   Starfed, la password e il codice monouso della tua app di autenticazione (TOTP).
3. Vieni riportato/a nella chat, già autenticato/a. La prima volta che
   accedi, il tuo account della chat viene creato automaticamente. Non c'è
   nient'altro da configurare e nessuna nuova password da inventare.

Sul telefono, installa **Element X** dall'App Store o dal Play Store, scegli
"Accedi con SSO", inserisci `cadaxity.it` come homeserver e accedi tramite
Keystone nel browser che si apre. I dettagli sono nella sezione 3.

---

## 2. Cosa stai usando: chat, homeserver e client

Tre parole ricorrono spesso. Ecco cosa significano:

- **Chat / il servizio**: l'insieme delle cose che usi per parlare con le persone.
- **Homeserver**: il server su cui vive il tuo account. Conserva il tuo
  profilo, i tuoi contatti, le stanze ospitate su di esso, la cronologia dei
  messaggi del nostro server e i file caricati. Il nostro homeserver si chiama
  **cadaxity.it** e il software che lo esegue si chiama Synapse. Il suo
  indirizzo tecnico, che le app usano per parlargli, è
  **https://matrix.cadaxity.it**.
- **Client**: l'app che usi per parlare con l'homeserver. Un client può essere
  un sito web, un'app per telefono o un programma per computer. Quello che
  consigliamo e configuriamo è **Element** (Element Web nel browser,
  Element X sui telefoni).

Un'analogia: l'homeserver è come l'ufficio postale che conserva la tua
casella di posta, e il client è come l'app di posta sul tuo telefono.
Il tuo indirizzo è legato all'ufficio postale (l'homeserver), non all'app.
Il nostro ufficio postale è `cadaxity.it`, quindi il tuo indirizzo chat
assomiglia a `@tuonome:cadaxity.it`.

Il protocollo della chat si chiama **Matrix**. "Matrix" sono le regole che
permettono a tutti i diversi server e app di parlarsi, allo stesso modo in
cui i server di posta seguono regole comuni.

---

## 3. Il tuo account e come funziona l'accesso

### 3.1 Un solo accesso per tutto: Keystone SSO

Cadaxity Chat non ha password proprie. Usa invece **Keystone**, il sistema
di accesso unico (SSO) di Starfed, su **https://keystone.starfed.org/**.
Quando accedi a Keystone con il tuo nome utente Starfed, la password e il
codice dell'autenticatore, sei anche autenticato/a nella chat.

- Il tuo account della chat viene creato **automaticamente al primo accesso
  Keystone riuscito**. Non c'è un modulo di registrazione, nessun pulsante
  "registrati" e nessuna password Matrix separata.
- Il tuo indirizzo chat è `@<tuo nome utente Keystone>:cadaxity.it`. Se il
  tuo nome utente Keystone è `exampleuser`, il tuo indirizzo chat è
  `@exampleuser:cadaxity.it`.
- Se il tuo account Keystone viene disabilitato, anche il tuo accesso alla
  chat si ferma. Il nome utente non può essere cambiato (vedi la guida
  Keystone), quindi il tuo indirizzo chat resta lo stesso per tutta la vita
  del tuo account.

### 3.2 Accesso dal web (Element Web)

1. Vai su **https://chat.cadaxity.it**.
2. Il sito ti reindirizza subito a Keystone. (È normale; il sito della chat è
   preconfigurato per farti accedere tramite Keystone automaticamente.)
3. Inserisci il tuo nome utente e la password Starfed, poi il codice
   dell'autenticatore (TOTP).
4. Keystone ti riporta nella chat, autenticato/a. L'app web si chiama
   "Starfed Chat" ed è preconfigurata per il nostro server, quindi non devi
   digitare alcun indirizzo del server.

### 3.3 Accesso da telefono (Element X, iOS o Android)

1. Installa **Element X** dall'App Store o da Google Play.
2. Nella schermata di benvenuto, scegli **"Accedi con SSO"** (chiamato anche
   "Continua con single sign-on").
3. Quando ti viene chiesto l'homeserver, digita **`cadaxity.it`** (oppure
   l'indirizzo completo `https://matrix.cadaxity.it`). L'app trova il nostro
   server automaticamente.
4. Si apre un browser su Keystone. Accedi con il tuo nome utente Starfed, la
   password e il codice dell'autenticatore.
5. Torna all'app. Sei autenticato/a, e il tuo account
   `@<nomeutente>:cadaxity.it` viene creato se è il primo accesso.

### 3.4 Accesso con altri client: la regola importante

Non sei vincolato/a a Element. Qualsiasi client Matrix può essere usato
**a condizione che supporti l'accesso OIDC**. OIDC (OpenID Connect) è il
nome tecnico del flusso "Accedi con SSO" descritto sopra; molte app lo
mostrano come un pulsante "SSO", "Continua con..." o "Accedi con single
sign-on".

Cosa controllare prima di installare o configurare un client:

- Il client deve offrire un'opzione di accesso **OIDC / SSO** che ti
  permette di scegliere un provider di identità. Sul nostro server il provider
  si chiama **Keystone**.
- Quando il client chiede un homeserver, inserisci **`cadaxity.it`** oppure
  **`https://matrix.cadaxity.it`**.
- Se il client offre **solo un modulo con nome utente e password, non può farti
  accedere**. Non è un bug e non c'è nessuna password da trovare: gli account
  su cadaxity.it vengono creati tramite Keystone e non hanno una password
  Matrix locale. Anche la registrazione è disattivata, quindi le schermate
  "crea account" in tali app non funzioneranno.
- I client che supportiamo e testiamo sono **Element Web** (browser) ed
  **Element X** (telefoni). Altri client con supporto OIDC possono funzionare,
  ma non sono testati da noi; chiedi nella stanza di aiuto prima di farci affidamento.

### 3.5 Un avvertimento su call.cadaxity.it

**https://call.cadaxity.it** non è una pagina di accesso alla chat. È il
backend che alimenta l'interfaccia di chiamata dentro Element. Se la apri
direttamente in un browser, ti chiederà una password Matrix, e quell'accesso
**non è supportato**. Avvia sempre le chiamate dal pulsante di chiamata
dentro una stanza in Element (vedi sezione 6). Non salvarlo nei segnalibri come
modo per "accedere alla chat".

### 3.6 Sessioni e dispositivi

Ogni accesso crea una sessione (a volte mostrata come un "dispositivo").
Per vedere dove sei autenticato/a:

- Element Web: **Impostazioni -> Sessioni** (o "Sicurezza e privacy").
- Element X: **Impostazioni -> Sessioni**.

Da lì puoi disconnettere qualsiasi sessione da remoto. Se perdi un telefono,
disconnetti subito la sua sessione, poi avvisaci nella stanza di aiuto o via email.

Un **token di accesso** è una lunga stringa segreta che funziona come una
password per app e strumenti di amministrazione. Puoi trovarlo in Element sotto
**Impostazioni -> Aiuto e informazioni -> Avanzate -> Token di accesso**.
Non mostrarlo mai a nessuno, non incollarlo mai nella chat e non inserirlo in un
sito che non conosci. Non te lo chiederemo mai.

---

## 4. Tutti gli indirizzi, e a cosa serve ciascuno

| Indirizzo | Cos'è | Chi lo usa |
|---|---|---|
| https://chat.cadaxity.it | L'app web della chat (Element Web, con marchio Starfed Chat) | Tutti |
| https://matrix.cadaxity.it | L'homeserver stesso: l'API tecnica usata dai client e l'endpoint di federazione che gli altri server usano per raggiungerci | App, altri server |
| cadaxity.it | Il "nome del server"; il suffisso del tuo indirizzo e la pagina di discovery che dice alle app dove si trova matrix.cadaxity.it | Tutti (da digitare nelle app) |
| https://call.cadaxity.it | Backend dell'interfaccia di chiamata usato dentro le stanze di Element. Non è una pagina di accesso | Element, automaticamente |
| https://rtc.cadaxity.it | Il server media delle chiamate (LiveKit) che trasporta audio e video delle chiamate di gruppo | Client di chiamata, automaticamente |
| turn.cadaxity.it | Il relay (server TURN) che aiuta le chiamate uno-a-uno a collegarsi quando una connessione diretta è bloccata | Client di chiamata, automaticamente |
| https://keystone.starfed.org/ | Keystone, la pagina di accesso unico dove digiti effettivamente nome utente e password | Tutti |

Devi solo ricordare **chat.cadaxity.it** (per chattare) e **cadaxity.it**
(da digitare in un'app mobile). Tutto il resto avviene automaticamente.

---

## 5. Usare la chat (l'interfaccia di Element)

Questa sezione descrive l'app web su chat.cadaxity.it. Element X su telefono
ha gli stessi concetti con un layout leggermente diverso.

### 5.1 Il layout

- **All'estrema sinistra, la barra degli spazi**: icone dei tuoi spazi (gruppi
  di stanze, come aree di lavoro). "Home" mostra tutto.
- **Nella colonna successiva, l'elenco delle stanze**: tutte le tue stanze e
  i messaggi diretti, con i badge di non letti.
- **In cima all'elenco delle stanze**: un campo di ricerca per trovare stanze,
  persone e messaggi.
- **Area principale**: la stanza che hai aperto, con la cronologia dei
  messaggi e la casella di scrittura in basso.
- **Intestazione della stanza (in cima all'area principale)**: il nome della
  stanza, i pulsanti per chiamate vocali e video, i thread, le informazioni della
  stanza e le impostazioni di notifica.

### 5.2 Stanze e messaggi diretti

- Una **stanza** è una chat di gruppo con un nome, come `#general`.
- Un **messaggio diretto (DM)** è una conversazione privata con una o più
  persone specifiche. Lo avvi dalla sezione "Persone": cerca l'indirizzo
  completo della persona, es. `@amico:matrix.org`, e avvia una chat.
- Stanze e DM appaiono nello stesso elenco. I DM di solito mostrano il nome
  visualizzato dell'altra persona.

### 5.3 Creare una stanza

1. Clicca il **+** accanto a "Stanze" (o "Home"), poi "Crea stanza".
2. Dalle un nome e facoltativamente un argomento (una descrizione di una riga).
3. Scegli **Pubblica** (elencata nella directory delle stanze, chiunque può
   entrare) o **Privata** (solo su invito).
4. Crittografia: vedi sezione 9. Il valore predefinito è **disattivata**.
   Attivala solo per stanze private sensibili che non saranno mai collegate a IRC.
5. Invita le persone tramite il loro indirizzo Matrix completo.

### 5.4 Invitare persone

- Dentro una stanza, usa **Aggiungi persone** / il pulsante di invito, oppure
  clicca il conteggio dei membri nell'intestazione della stanza.
- Puoi invitare chiunque su qualsiasi server Matrix tramite il suo indirizzo
  completo: `@nome:il-loro-server.example`. La federazione (sezione 7) lo rende possibile.
- Per una stanza pubblica, puoi anche condividere il link della stanza o il suo
  indirizzo `#stanza:cadaxity.it`.
- Per invitare qualcuno che non è ancora su chat: prima deve avere un account
  Starfed/Keystone. Mandagli l'invito a https://keystone.starfed.org/ e digli
  di accedere una volta su https://chat.cadaxity.it; il suo account chat viene
  poi creato e può entrare nella tua stanza.

### 5.5 Funzioni quotidiane dei messaggi

- **Invia**: scrivi nella casella in basso e premi Invio. Maiusc+Invio fa una
  nuova riga.
- **Allegati**: il pulsante a forma di graffetta (o trascina e rilascia) invia
  file, immagini e video. Sono accettate immagini fino a circa 32 megapixel.
- **Emoji**: il pulsante con la faccina sorridente, oppure digita shortcode in
  stile `:smile:`.
- **Reazioni**: passa il mouse su un messaggio e clicca la faccina per reagire.
- **Rispondi**: passa il mouse su un messaggio e scegli rispondi; il messaggio
  cita il tuo.
- **Thread**: usa "Rispondi in thread" per avviare una conversazione laterale
  che non ingombra la stanza principale. L'intestazione della stanza ha un
  pulsante thread per vedere tutti i thread.
- **Modifica**: puoi modificare i tuoi messaggi recenti (menu con tre puntini).
- **Elimina**: il menu con tre puntini permette anche di rimuovere i tuoi messaggi.
- **Fissa**: i moderatori della stanza possono fissare messaggi importanti; i
  messaggi fissati sono elencati nelle informazioni della stanza.
- **Formattazione**: `*corsivo*`, `**grassetto**`, `` `codice` `` e i link sono
  supportati. Incollando un link può apparire un'anteprima della pagina (vedi
  sezione 10 per cosa significa per la privacy).

### 5.6 Ricerca

Usa il campo di ricerca in cima all'elenco delle stanze per cercare tra le tue
stanze e i tuoi messaggi. Dentro una stanza, la lente di ingrandimento
nell'intestazione cerca solo in quella stanza.

### 5.7 Notifiche

- L'icona a forma di campana nell'intestazione della stanza ti permette di
  scegliere per stanza: tutti i messaggi, solo le menzioni (`@tuonome`) o nessuna.
- Le impostazioni di notifica predefinite sono in **Impostazioni -> Notifiche**.
- Sul telefono, consenti le notifiche nelle impostazioni di sistema del telefono
  per Element X.

### 5.8 Il tuo profilo e le impostazioni

- Clicca il tuo avatar (in alto a sinistra) per impostare **nome visualizzato**
  e **foto del profilo**. Gli altri utenti li vedono. Il tuo indirizzo
  `@tu:cadaxity.it` resta lo stesso.
- **Impostazioni -> Preferenze**: tema (chiaro/scuro), lingua, opzioni del
  compositore e altro.
- Nota: il sito della chat è preconfigurato. Non puoi cambiarlo con un altro
  server dall'interno dell'app web (gli URL server personalizzati sono
  disabilitati di proposito) e l'accesso come ospite è disabilitato (vedi
  sezione 6.6).

### 5.9 Impostazioni di sicurezza e privacy

- **Impostazioni -> Sicurezza e privacy**: qui trovi l'elenco delle tue
  sessioni (dispositivi autenticati), l'opzione per configurare una **chiave di
  recupero** (fortemente consigliata, vedi sezione 9) e gli strumenti di
  verifica della crittografia.
- Verifica i contatti importanti: apri un DM con qualcuno, apri il suo profilo e
  usa "Verifica" per confrontare emoji/chiavi, così sai di stare davvero parlando
  con quella persona nelle stanze crittografate.

### 5.10 Spazi

Uno **spazio** è una raccolta di stanze, come una cartella o un server in altre
app di chat. Starfed ha uno spazio comunitario; puoi creare i tuoi spazi per
raggruppare le stanze e unirti a spazi pubblici. Usa la barra degli spazi
all'estrema sinistra per cambiare.

---

## 6. Chiamate e riunioni video

Ci sono **due tipi di chiamate** su cadaxity.it. Di solito non devi scegliere;
Element sceglie automaticamente. Ma aiuta conoscerne la differenza quando fai
risoluzione dei problemi.

### 6.1 I due tipi di chiamata, in parole semplici

1. **Chiamate legacy (soprattutto uno-a-uno)**. Una classica chiamata WebRTC.
   Il tuo dispositivo prova a collegarsi direttamente al dispositivo dell'altra
   persona. Se le tue reti lo permettono, audio e video fluiscono direttamente
   tra di voi, che è l'opzione più veloce e più privata. Se una connessione
   diretta è bloccata (Wi-Fi restrittivo, firewall aziendali, alcune reti mobili),
   i media vengono ritrasmessi tramite il nostro server **TURN** su
   `turn.cadaxity.it` (porta 3478, UDP e TCP, con porte di relay da 49152 a 49199
   UDP). Una chiamata ritrasmessa funziona comunque, usa solo la banda del nostro
   server e può essere leggermente meno fluida.
2. **Chiamate di gruppo MatrixRTC ("chiamate Matrix")**. Il sistema di chiamata
   moderno usato per le chiamate di gruppo e dalle app Element attuali. Quando
   avvii una chiamata in una stanza, Element carica l'interfaccia **Element Call**
   da `https://call.cadaxity.it`, e l'audio/video effettivo è trasportato dal
   nostro server **LiveKit** su `https://rtc.cadaxity.it`. Un server LiveKit è
   un "SFU": mixa audio e video di tutti e manda a ogni partecipante un flusso
   personalizzato, ed è ciò che rende fluite le chiamate di gruppo con molte
   persone. Il tuo accesso è autorizzato automaticamente con la tua sessione
   Keystone esistente tramite un componente chiamato lk-jwt; non c'è una
   password separata. Se il percorso media diretto è bloccato, LiveKit torna al
   nostro server TURN.

In breve: le chiamate uno-a-uno vanno di solito dirette o tramite TURN, e le
chiamate di gruppo passano per Element Call più il nostro server LiveKit. Entrambe
sono crittografate end-to-end quando la stanza è crittografata; per le stanze non
crittografate la chiamata è crittografata tra te e i server coinvolti, ma non end-to-end.

### 6.2 Avviare una chiamata

1. Apri una stanza o un DM.
2. Clicca l'icona del **telefono (chiamata vocale)** o della **fotocamera
   (videochiamata)** nell'intestazione della stanza.
3. Element può chiedere quale tipo di chiamata usare; il predefinito (Element
   Call / MatrixRTC) è consigliato per le chiamate di gruppo. Per una chiamata
   uno-a-uno vanno bene entrambe.
4. Consenti **microfono e fotocamera** quando il browser o il telefono lo chiedono.
   Puoi cliccare le icone nella barra degli indirizzi per ricontrollare.
5. Gli altri nella stanza vedono la chiamata e possono unirsi con un clic. Puoi
   anche copiare il link della chiamata e inviarlo alle persone nella stanza.

### 6.3 Dentro una chiamata

Pulsanti per: muto/smuto, fotocamera on/off, condivisione schermo, alza la mano,
reazioni, elenco partecipanti e riaggancia. Su telefono, Element X ha gli stessi controlli.
La qualità di audio e video si adatta automaticamente alla tua connessione.

### 6.4 Come viaggia la tua chiamata (e cosa gestiamo noi)

- Interfaccia Element Call: `https://call.cadaxity.it` (caricata dentro Element).
- Server media: LiveKit su `https://rtc.cadaxity.it` (health check su `/healthz`).
  I media usano le porte UDP da 50000 a 50050, con la porta TCP 7881 come fallback.
- Relay per reti bloccate: TURN su `turn.cadaxity.it:3478` (UDP e TCP).
- La tua chiamata è legata al tuo account chat; solo gli utenti della chat
  possono unirsi alle chiamate nelle nostre stanze.

### 6.5 Risoluzione dei problemi delle chiamate

- La chat funziona ma le chiamate no? Nella maggior parte dei casi è la rete che
  blocca il traffico delle chiamate (alcuni Wi-Fi di hotel, ufficio o scuola
  bloccano le porte UDP che le chiamate usano). Prova una rete diversa, i dati
  mobili del telefono o una VPN.
- Nota: TURN su TLS (porta 5349) non è ancora abilitato, quindi reti molto
  restrittive che bloccano tutto l'UDP possono fallire. È una limitazione nota.
- Controlla che il browser abbia i permessi per microfono e fotocamera, e che
  nessun'altra app stia usando il microfono.
- Ricarica la pagina e rientra nella chiamata; se una chiamata resta bloccata
  con partecipanti "fantasma", esci e avvia una chiamata nuova.
- Se le chiamate falliscono per tutti, controlla https://status.starfed.org/ e
  chiedi nella stanza di aiuto.

### 6.6 Ospiti

L'accesso degli ospiti è attualmente **disabilitato**: tutti in una chiamata
(e nelle nostre stanze in generale) hanno bisogno di un account cadaxity.it, il
che significa un accesso Starfed/Keystone. Se devi includere un esterno in una
riunione, chiedi nella stanza di aiuto; gli amministratori possono consigliare
le opzioni attuali.

---

## 7. Federazione: chattare con persone su altri server

### 7.1 Cos'è la federazione

Il nostro server, cadaxity.it, è connesso apertamente al resto della rete
Matrix. **Federazione** significa che i server parlano tra loro su internet
così che gli utenti su server diversi possano chattare, proprio come puoi
inviare un'email a qualcuno con un altro provider di posta.

Il tuo indirizzo `@tu:cadaxity.it` funziona ovunque nella rete Matrix, allo
stesso modo in cui un indirizzo email funziona tra provider diversi.

### 7.2 Cosa significa in pratica

- Puoi chattare uno-a-uno con chiunque su qualsiasi server Matrix cercando
  il suo indirizzo completo, es. `@qualcuno:matrix.org`.
- Puoi unirti a stanze ospitate su altri server, e le persone su altri server
  possono unirsi alle stanze pubbliche ospitate su cadaxity.it.
- La nostra directory delle stanze pubbliche è limitata alle stanza su
  cadaxity.it (l'app web è configurata per elencare solo il nostro server), ma
  le stanza su altri server sono comunque raggiungibili se hai il loro link o
  indirizzo.
- La ricerca dei profili in federazione è consentita, quindi puoi trovare e
  vedere i profili degli utenti su altri server.
- Dettaglio tecnico, nel caso un'app lo chieda: la nostra pagina di discovery
  "well-known" su `https://cadaxity.it/.well-known/matrix/server` indica agli
  altri server `matrix.cadaxity.it:443`.

### 7.3 Cosa controlliamo e cosa no

È importante capirlo. In breve: per il traffico che resta dentro il nostro
homeserver siamo responsabili noi dei tuoi dati; al di fuori del nostro
homeserver, non controlliamo più dati e messaggi una volta inviati ad altri
homeserver.

**Controlliamo solo il nostro homeserver.** Su cadaxity.it possiamo gestire
account, rimuovere contenuti dal nostro server, sospendere account abusivi e
bloccare server remoti abusivi. Il tuo account, il tuo accesso, le stanze
ospitate su cadaxity.it e i file caricati sul nostro server sono conservati
sulle nostre macchine e salvati ogni notte (vedi sezione 10).

**Una volta che un messaggio lascia il nostro server, non lo controlliamo più.**
In concreto:

- Ogni messaggio che scrivi in una stanza che ha membri su altri server viene
  copiato su quei server. I loro amministratori possono leggere, registrare,
  moderare, conservare o eliminare le loro copie secondo le loro regole. Non
  possiamo entrare nei loro server per rimuovere nulla.
- Le stanze pubbliche sono, come dice il nome, pubbliche: chiunque su internet
  può leggerle, inclusi motori di ricerca e servizi di archiviazione.
- Le stanze collegate a IRC (sezione 8) vengono copiate sulle reti IRC, i cui
  operatori e proprietari dei canali possono mantenere log. Considera i canali
  IRC completamente pubblici.
- Eliminare un messaggio invia una "redazione" ai server che lo hanno ricevuto,
  e i server ben comportati lo rimuovono. Ma non possiamo garantire la rimozione
  di copie già memorizzate in cache, backup, screenshot o citate da qualcuno.
- Anteprime dei link: quando incolli un URL in una stanza, il nostro server
  scarica quella pagina per generare l'anteprima. Il sito che hai collegato vedrà
  una richiesta dal nostro server (vedono un indirizzo IP della nostra
  infrastruttura, non il tuo indirizzo chat, ma il sito può registrare la richiesta).

**Regole pratiche che ne derivano:** tratta qualsiasi cosa pubblichi in una
stanza pubblica, federata o collegata a IRC come permanentemente pubblica. Per le
conversazioni sensibili, usa una stanza privata con la crittografia attivata
(sezione 9) e invita solo persone di fiducia. Non condividere mai password,
chiavi o documenti personali nella chat; la chat non è un caveau di segreti.

---

## 8. Il bridge IRC (Heisenbridge)

La chat può collegarsi a **IRC**, il vecchio protocollo di chat ancora usato da
molte community open source (per esempio Libera.Chat su `irc.libera.chat`).
Il bridge è un bot chiamato **Heisenbridge**, con indirizzo
**@heisenbridge:cadaxity.it**.

La cosa importante da capire: è un **bouncer personale**, non un relay condiviso.
Ogni utente ha la propria connessione IRC e il proprio nickname IRC. Non c'è
un "bot cadaxity" condiviso che ritrasmette i canali per tutti; ciò a cui ti
colleghi è tuo.

### 8.1 Configurare la tua connessione IRC

1. Nella chat, avvia un **messaggio diretto con @heisenbridge:cadaxity.it**
   (cerca l'indirizzo nella sezione Persone).
2. Invia `help` per vedere l'elenco completo dei comandi della tua versione.
3. Aggiungi una rete, per esempio Libera.Chat:
   ```
   ADDNETWORK libera
   ADDSERVER libera irc.libera.chat 6697 --tls
   OPEN libera
   CONNECT
   ```
4. Entra in un canale: `JOIN #il-tuo-canale`.
5. Per accedere al tuo nickname IRC (NickServ) o usare SASL, apri la stanza
   della rete che il bridge crea e segui le istruzioni lì. Le tue credenziali
   IRC sono memorizzate nei **dati del tuo account Matrix**, non nella
   configurazione del server, e sono incluse nel backup notturno dei dati del
   tuo account.

### 8.2 Collegare una stanza Matrix a un canale IRC

1. Assicurati che la stanza Matrix **non sia crittografata** (vedi 8.3).
2. Invita **@heisenbridge:cadaxity.it** nella stanza.
3. Dalla stanza della rete del bridge, usa il comando `PLUMB` (invia `help` nella
   stanza del bridge per la sintassi esatta) per collegare la stanza Matrix a un
   canale IRC.
4. I messaggi scorrono poi in entrambe le direzioni: ciò che scrivi nella stanza
   Matrix appare nel canale IRC, e i messaggi IRC appaiono nella stanza Matrix.
   Gli utenti IRC appaiono nella stanza Matrix con nomi collegati.

C'è anche una stanza condivisa opzionale `#irc:cadaxity.it` per il
collegamento coordinato; deve restare anch'essa non crittografata.

### 8.3 La regola di crittografia per le stanza collegate

IRC non ha crittografia end-to-end, quindi il bridge non può leggere le stanza
crittografate. **Ogni stanza collegata a IRC deve essere non crittografata.**
Dato che la crittografia delle stanza è disattivata per impostazione predefinita
sul nostro server, una nuova stanza normale va bene; basta non attivare mai la
crittografia su una stanza che colleghi a IRC. Le stanze private che sono solo
su Matrix possono essere crittografate normalmente (sezione 9).

### 8.4 Note

- Il proprietario del bridge è l'account admin `@admin:cadaxity.it`; gli
  amministratori del server autorizzano gli utenti e gestiscono la stanza di
  controllo del bridge. Come utente non devi fare nulla lì.
- Se rimuovi una rete o ti disconnetti, il tuo nickname IRC può restare "in uso"
  sulla rete IRC per un po'; riconnettiti con `CONNECT` nella stanza della rete.

---

## 9. Crittografia e mantenere al sicuro la tua cronologia

### 9.1 Cosa significa crittografia end-to-end (E2EE)

In una stanza crittografata, i messaggi vengono cifrati sul tuo dispositivo e
decifrati solo sui dispositivi dei membri della stanza. **Il server non può
leggere le stanza crittografate.** Memorizza e inoltra il testo cifrato, nient'altro.

### 9.2 Come è configurato cadaxity.it

- La crittografia delle stanza è **disattivata per impostazione predefinita**
  sul nostro server. È una scelta deliberata: è ciò che permette al bridge IRC
  di leggere le stanze che colleghi, e mantiene le cose semplici per le stanza
  informali. Il compromesso è che le stanza non crittografate sono conservate in
  forma leggibile sul nostro server (gli amministratori del server possono
  tecnicamente leggerle, come un ufficio postale può aprire le lettere non
  sigillate).
- Puoi **attivare manualmente la crittografia** quando crei una stanza privata,
  o nelle impostazioni di una stanza esistente (se la stanza non ha un bridge
  IRC collegato).
- Per le chat uno-a-uno sensibili, usa sempre la crittografia.

### 9.3 La chiave di recupero: non perderla

Quando attivi la crittografia, Element offre una **chiave di recupero** (chiamata
anche chiave di sicurezza). È l'unico modo per recuperare la cronologia dei
messaggi crittografati su un nuovo dispositivo o dopo esserti disconnesso/a
dappertutto. Il server non può recuperare per te la cronologia crittografata.

- Salva la chiave di recupero in un posto sicuro (un gestore di password, oppure
  stampata e conservata in modo sicuro). Non incollarla nella chat.
- In Element: **Impostazioni -> Sicurezza e privacy** mostra lo stato del tuo
  recupero e ti permette di reimpostarlo se necessario.
- Quando un nuovo dispositivo accede, "verificalo" da un dispositivo già
  fidato così le stanza crittografate funzionano anche lì.

---

## 10. I tuoi dati: dove vivono, i backup e cosa esce dalle nostre mani

### 10.1 Cosa resta sui nostri server

- Il tuo account (`@tu:cadaxity.it`), il profilo e l'accesso (via Keystone).
- Le stanze ospitate su cadaxity.it, la loro cronologia dei messaggi (in forma
  non crittografata a meno che la stanza non sia crittografata) e i file/media caricati.
- Le tue impostazioni e, per il bridge IRC, la tua configurazione IRC personale.

### 10.2 Backup

- Ogni notte alle **02:47 UTC** facciamo un dump completo del database del server
  della chat più uno mirror dei media/file, e li conserviamo in uno storage
  compatibile S3 crittografato (il bucket `kluster`). I backup del database sono
  conservati per **14 giorni**; i media sono conservati come mirror.
- Se il server venisse ricostruito da zero, i backup vengono ripristinati
  automaticamente.
- Se cancelli per errore qualcosa di importante sul nostro server, chiedi
  subito nella stanza di aiuto o via email: più presto lo sappiamo, più è
  probabile che un backup notturno recente possa aiutare.

### 10.3 Cosa esce dalle nostre mani (riepilogo)

Tutto ciò che è descritto nelle sezioni 7.3 e 8: messaggi federati, stanza
pubbliche, stanza collegate a IRC e anteprime dei link. Ricorda la regola:
**la chat interna sul nostro server è nostra da proteggere e salvare; qualsiasi
cosa che viaggia verso un altro server, rete o sito web è fuori dal nostro
controllo da quel momento in poi.**

Nota anche: gli altri partecipanti possono sempre fare screenshot, inoltrare o
copiare i messaggi. La crittografia protegge dai server e dagli estranei che
leggono la stanza, non dalle persone che hai invitato.

### 10.4 Un nuovo inizio

Cadaxity Chat è partito con un **database completamente nuovo**. Non è stato
importato nulla dal vecchio server sardiniangale.org: nessun vecchio account,
stanza, cronologia o file. Il tuo account qui è nuovo anche se usavi il vecchio
server con lo stesso nickname.

---

## 11. Restare al sicuro: moderazione, segnalazioni e blocco

- **In una stanza**: i moderatori della stanza sono elencati nelle informazioni
  della stanza (l'elenco dei membri mostra i ruoli). Usa il menu con tre
  puntini su un messaggio per **segnalarlo**. La segnalazione va ai moderatori
  della stanza e alla stanza privata `#moderation:cadaxity.it`.
- **Blocco e muto**: puoi ignorare un utente dal suo profilo o dal menu di un
  messaggio.
- **Problemi a livello di server** (account spam, abusi, federazione rotta): gli
  amministratori del server sono `@sardiniangale:cadaxity.it`,
  `@ludosir:cadaxity.it` e `@dynobytes:cadaxity.it`. Puoi anche scrivere a
  **info@starfed.org**.
- Gli amministratori possono sospendere account, eliminare contenuti dal
  nostro server e bloccare server remoti abusivi.
- Fai attenzione a link e file degli sconosciuti: non aprire eseguibili
  inattesi e non inserire la tua password Keystone su nessuna pagina che non sia
  `keystone.starfed.org`. Il phishing è il modo più comune con cui vengono rubati
  gli account. La nostra pagina di accesso è sempre sotto starfed.org; la chat
  è sempre sotto cadaxity.it.

---

## 12. Ottenere aiuto

- **Stanza di aiuto**: `#help:cadaxity.it`, aprila su
  **https://matrix.to/#/#help:cadaxity.it** (apre la chat nel tuo browser;
  accedi prima con Keystone se necessario).
- **Email**: **info@starfed.org**.
- Quando chiedi aiuto, includi: il tuo indirizzo Matrix (`@tu:cadaxity.it`),
  quale app e dispositivo stai usando (browser, Element X su Android/iOS,
  ecc.), cosa hai provato, cosa è successo invece, l'ora approssimativa e uno
  screenshot se possibile (oscura qualsiasi cosa sensibile). Più dettagli dai,
  più velocemente possiamo aiutarti.
- Per i disservizi, controlla prima **https://status.starfed.org/**.

---

## 13. Riferimento rapido

| Attività | Come si fa |
|---|---|
| Aprire la chat in un browser | https://chat.cadaxity.it (accesso via Keystone) |
| Accedere da telefono | Element X, "Accedi con SSO", homeserver `cadaxity.it` |
| Il tuo indirizzo chat | `@<nomeutente keystone>:cadaxity.it` |
| Avviare una chiamata | Icona telefono/video nell'intestazione della stanza |
| Backend chiamate di gruppo | call.cadaxity.it (solo dentro Element; non è una pagina di accesso) |
| Media delle chiamate di gruppo | rtc.cadaxity.it (LiveKit) |
| Relay per reti bloccate | turn.cadaxity.it (TURN, porta 3478) |
| Chattare con qualcuno su un altro server | Cerca il suo indirizzo completo `@nome:il-loro-server` |
| Collegarsi a IRC | DM a @heisenbridge:cadaxity.it, invia `help` |
| Collegare una stanza a IRC | Invita il bot, PLUMB dalla stanza della rete, tieni la stanza non crittografata |
| Attivare la crittografia | Quando crei una stanza privata (disattivata per impostazione predefinita) |
| Salvare la chiave di recupero | Impostazioni -> Sicurezza e privacy (fallo una volta) |
| Vedere i dispositivi autenticati | Impostazioni -> Sessioni |
| Segnalare un messaggio | Menu con tre puntini sul messaggio -> Segnala |
| Ottenere aiuto | #help:cadaxity.it (https://matrix.to/#/#help:cadaxity.it) o info@starfed.org |

---

## 14. Glossario (in parole semplici)

- **Matrix**: il protocollo aperto (insieme di regole) che server e app di chat
  usano per parlarsi.
- **Homeserver**: il server su cui vive il tuo account. Il nostro è
  `cadaxity.it`, raggiungibile tecnicamente a `matrix.cadaxity.it`, con il
  software Synapse.
- **Nome del server**: la parte dopo la `@` e i `:` in un indirizzo Matrix.
  Il nostro è `cadaxity.it`.
- **Client**: l'app che usi (Element Web, Element X, ...).
- **SSO / OIDC (OpenID Connect)**: "single sign-on", accesso unico. Accedere una
  volta a Keystone ti fa accedere anche alla chat. Ogni client che usi deve
  supportare OIDC; i client solo-password non possono accedere a cadaxity.it.
- **Federazione**: i server che parlano tra loro così gli utenti su server
  diversi possono chattare.
- **Stanza**: un canale di chat. Può essere pubblica (elencata, chiunque può
  entrare) o privata (solo su invito).
- **DM (messaggio diretto)**: una conversazione privata con persone specifiche.
- **Spazio**: una raccolta di stanze, come una cartella.
- **Bridge**: un bot che copia i messaggi tra Matrix e un altro sistema. Il
  nostro è Heisenbridge, che si collega a IRC, una connessione personale per utente.
- **E2EE (crittografia end-to-end)**: messaggi cifrati sul tuo dispositivo così
  solo i membri della stanza possono leggerli; il server non può.
- **Chiave di recupero**: l'unico backup della tua cronologia crittografata;
  conservala al sicuro.
- **TURN**: un server relay che aiuta le chiamate a collegarsi quando una
  connessione diretta tra due utenti è bloccata da un firewall o un router.
  Il nostro è `turn.cadaxity.it`.
- **SFU (LiveKit)**: un server che mixa audio e video delle chiamate di gruppo
  e manda a ogni partecipante il proprio flusso. Il nostro è `rtc.cadaxity.it`.
- **Chiamata legacy**: il vecchio tipo di chiamata WebRTC, usata soprattutto
  per le chiamate uno-a-uno, dirette o via TURN.
- **MatrixRTC / chiamata Matrix**: il sistema di chiamata più recente (Element
  Call + LiveKit) usato per le chiamate di gruppo. Si avvia dal pulsante di
  chiamata in una stanza.
- **Widget Element Call**: l'interfaccia di chiamata caricata da
  `call.cadaxity.it` dentro Element.
- **Well-known**: piccoli file pubblici su `cadaxity.it/.well-known/matrix/...`
  che dicono agli altri server e app come trovare e raggiungere il nostro homeserver.
- **Redazione**: eliminazione di un messaggio. Si propaga ai server che hanno
  ricevuto il messaggio, ma le copie altrove (cache, screenshot, log IRC) non
  possono essere revocate.
