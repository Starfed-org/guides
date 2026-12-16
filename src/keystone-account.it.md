# Keystone: il tuo account Starfed, l'accesso e la sicurezza

Keystone è la **porta d'ingresso** di Starfed. È il nostro sistema di accesso
unico (single sign-on): un nome utente, una password e un codice
dell'autenticatore ti fanno accedere a chat, media, email e tutto il resto.
Questa guida spiega cos'è Keystone, come il tuo nome utente passa negli altri
servizi, come funziona l'accesso in due passaggi, come difenderti dal phishing
e come richiedere la cancellazione dei tuoi dati.

Non serve alcuna competenza tecnica. Bloccato/a? Scrivi a **info@starfed.org**
o chiedi in **#help:cadaxity.it** su https://matrix.to/#/#help:cadaxity.it

---

## 1. Cos'è Keystone

- Keystone è il nostro sistema di login (tecnicamente un "identity provider",
  basato su Keycloak). La sua pagina di accesso è
  **https://keystone.starfed.org/** ed è l'**unica** pagina in cui digiti mai
  la tua password Starfed.
- Il tuo account vive in un "realm" chiamato **starfed** (pensa a un realm
  come alla directory della nostra organizzazione).
- Non c'è **nessuna registrazione pubblica**. Gli account vengono creati dallo
  staff. Quando il tuo account viene creato, ricevi un'email da
  **keystone@starfed.org** con un link per impostare la prima password; il link
  scade dopo 24 ore.
- Puoi accedere con il tuo **nome utente** oppure con il tuo **indirizzo email**.

### 1.1 La regola d'oro degli indirizzi

**L'unica pagina di login legittima è https://keystone.starfed.org/**.
Controlla sempre la barra degli indirizzi prima di digitare la password. Ogni
servizio Starfed (chat, media, email, il portale watch) ti reindirizza
automaticamente a quell'indirizzo esatto; se una pagina ti chiede la password
ovunque altro, è falsa. Chiudila e avvisaci nella stanza di aiuto.

---

## 2. Il tuo nome utente ti segue in ogni servizio

Una delle comodità di Keystone è che il tuo nome utente è lo stesso ovunque.
Ecco esattamente dove appare:

| Servizio | Indirizzo | La tua identità lì |
|---|---|---|
| Keystone (il login stesso) | https://keystone.starfed.org/ | Nome utente, password, autenticatore |
| Chat (Matrix) | https://chat.cadaxity.it | `@<nomeutente>:cadaxity.it`, creato automaticamente al primo accesso Keystone. Il tuo nome visualizzato arriva dal tuo nome Keystone. |
| Libreria media (Jellyfin / Odyssey) | https://jellyfin.sardiniangale.org/ | Un utente Jellyfin con lo stesso nome utente |
| Richieste (Seer) | https://seer.sardiniangale.org/ | Accesso tramite il tuo account Jellyfin |
| Guarda ora (fast food) | https://watch.sardiniangale.org/fast/ | La tua email Keystone identifica la tua lista salvata |
| Email (webmail / lettore di caselle) | https://webmail.starfed.org/ e https://mailbox.starfed.org/ | Accesso con Keystone; l'indirizzo della casella è separato (vedi sotto) |
| Repository di codice (git) | https://git.dyno.cx/ | Accesso con Keystone |

Cosa significa in pratica:

- Se il tuo nome utente Keystone è `exampleuser`, il tuo indirizzo chat è
  `@exampleuser:cadaxity.it` e il tuo nome utente Jellyfin è `exampleuser`.
- Il tuo **indirizzo email** in Keystone serve per le email di recupero password
  e di notifica. Non è la stessa cosa del nome utente.
- **Il tuo nome utente non può essere cambiato.** È permanente: è legato al tuo
  indirizzo chat e ai tuoi account su ogni servizio. Se ti serve davvero un nome
  utente diverso, scrivi a info@starfed.org e ti aiuteremo da lì.
- Quando accedi a un servizio, Keystone condivide solo ciò che quel servizio
  necesita: di solito nome utente, nome visualizzato e indirizzo email. I servizi
  non vedono mai la tua password né i tuoi codici dell'autenticatore.

---

## 3. Accedere: password più codice monouso (due passaggi)

Ogni accesso ha due passaggi:

1. **Qualcosa che sai**: nome utente (o email) e password.
2. **Qualcosa che hai**: un codice monouso (OTP) dall'app di autenticazione,
   oppure una passkey.

### 3.1 Configurazione alla prima volta

1. Vai su https://keystone.starfed.org/ e accedi con la configurazione
   temporanea dall'email di creazione account (o con la tua password attuale).
2. Keystone ti chiederà di **configurare un autenticatore** (è obbligatorio).
   Apri una qualsiasi app di autenticazione sul telefono e scansiona il QR code,
   oppure digita manualmente la chiave di configurazione. Qualsiasi app
   TOTP standard va bene, per esempio: Google Authenticator, Microsoft
   Authenticator, Aegis, 2FAS, Ente Auth, Bitwarden o un'altra app TOTP.
3. Inserisci il codice a 6 cifre che l'app mostra, per confermare che sia configurata.
4. Facoltativamente, Keystone offre anche una **passkey** (WebAuthn): Face ID,
   Touch ID, Windows Hello o una chiave di sicurezza hardware come una YubiKey.
   Una passkey può essere aggiunta come metodo di accesso aggiuntivo; non
   sostituisce l'app di autenticazione.
5. Keystone ti chiederà anche di verificare il tuo indirizzo email (un codice
   viene inviato lì).

### 3.2 Accesso quotidiano

1. Apri un qualsiasi servizio Starfed, oppure https://keystone.starfed.org/
   direttamente.
2. Inserisci nome utente (o email) e password.
3. Inserisci il codice a 6 cifre attuale dalla tua app di autenticazione.
4. Sei autenticato/a e il servizio da cui eri partito riprende.

### 3.3 A proposito di quei codici (OTP)

- Il codice cambia ogni **30 secondi** e funziona una **sola volta**.
- Il codice dimostra "qualcosa che hai" (il tuo telefono). È per questo che una
  password rubata da sola non basta per entrare nel tuo account.
- **Non condividere mai la tua password né alcun codice monouso con chicchessia.**
  Non con lo staff, non con il "supporto", non in chat, non via email, non al
  telefono. Lo staff di Starfed **non ti chiederà mai** la password o un codice.
- Se qualcuno ti scrive chiedendo un codice "per sistemare il tuo account", è
  un attacco. Non rispondere con alcun codice; segnala il messaggio (vedi sezione 6).

### 3.4 Se perdi il telefono o l'autenticatore

Scrivi a **info@starfed.org** dall'indirizzo email del tuo account. Verificheremo
la tua identità e reimposteremo l'autenticatore così potrai configurarne uno nuovo.
Non creare un nuovo account; recupereremo quello esistente.

### 3.5 Hai perso l'email o la password - o pensi che il tuo account sia stato rubato?

Se non riesci più ad accedere all'indirizzo email del tuo account, oppure credi
che qualcun altro sia entrato nel tuo account:

1. Scrivi a **info@starfed.org** (da qualsiasi indirizzo email hai ora) oppure
   chiedi in **#help:cadaxity.it**, e dillo chiaramente: "Ho perso l'accesso al
   mio account" oppure "Penso che il mio account sia stato rubato".
2. **Sospendiamo subito l'account.** Finché verifichiamo chi è il vero
   proprietario, l'account resta sospeso e nessuno può accedervi.
3. Per verificarti ti chiederemo cose che solo il vero proprietario conosce o ha
   (per esempio dettagli sull'account, i tuoi dispositivi, o una chiamata con un
   contatto noto). Non mandare mai password o codici monouso.
4. Una volta verificato, ti aiutiamo a impostare una nuova password, un nuovo
   indirizzo email se serve e un nuovo autenticatore - e l'account viene riattivato.

Se hai solo dimenticato la password e hai ancora accesso alla tua email, usa il
normale flusso "Password dimenticata?" nella sezione 4.2.

---

## 4. Password ed email di recupero password

### 4.1 Regole per la password

La tua password deve essere di almeno **12 caratteri** e non deve contenere il
tuo nome utente né il tuo indirizzo email. Usa una passphrase o un gestore di password.

### 4.2 Reimpostare una password dimenticata

- Nella pagina di login di Keystone, usa il link **"Password dimenticata?"** e
  inserisci il tuo nome utente o la tua email.
- L'email di reimpostazione viene inviata **solo da keystone@starfed.org**
  (nome visualizzato "Keystone"). È l'**unico** indirizzo da cui arriva mai
  un'email di reimpostazione genuina.
- Se ricevi un'email di reimpostazione password da **qualsiasi altro indirizzo**,
  è un tentativo di phishing. Non cliccare alcun link, non inserire nulla e
  inoltrala a info@starfed.org oppure cancellala.
- Il link di reimpostazione è a tempo limitato. Se scade, richiedine uno nuovo.

### 4.3 La stessa regola per gli account ufficiali

- Lo staff ufficiale di Starfed ti contatta solo da indirizzi **@starfed.org**
  (per esempio info@starfed.org, o la casella @starfed.org di un membro dello
  staff). In chat, gli amministratori del server sono quelli elencati nella
  guida della chat: `@sardiniangale:cadaxity.it`, `@ludosir:cadaxity.it` e
  `@dynobytes:cadaxity.it`.
- Se un account o un'email che **non** è da @starfed.org (e non è uno degli
  admin chat elencati) si spaccia per staff, chiede la tua password, i tuoi
  codici monouso o il tuo token di accesso della chat, è falso. Non condividere
  mai la password, i codici OTP o il token di accesso della chat con nessuno.

---

## 5. Gestire il tuo account: la console account

Su https://keystone.starfed.org/ , dopo aver accederuto, apri **Account**
in alto a destra per gestire:

- **Informazioni personali**: nome e indirizzo email.
- **Password**: cambia la password quando vuoi.
- **Autenticatore / chiavi di sicurezza**: riaggiungi o rimuovi la tua app di
  autenticazione o la passkey (ti verrà chiesto un codice recente per confermare).
- **Sessioni / dispositivi**: vedi ogni posto in cui sei attualmente autenticato
  (browser, telefono, app) con posizione e ora approssimative. Puoi **disconnettere**
  le singole sessioni o **tutte le sessioni** insieme. Fallo subito se vedi una
  sessione che non riconosci, poi cambia la password e scrivi a info@starfed.org.
- **Account / applicazioni collegate**: i servizi che possono usare il tuo login Keystone.

### 5.1 Quanto dura una sessione

Keystone ti tiene autenticato per comodità: una sessione attiva dura fino a
**30 giorni**, e le sessioni inattive scadono dopo **7 giorni**. Alcuni servizi
aggiungono i loro limiti (per esempio il portale watch ti fa accedere di nuovo
ogni 30 giorni). Disconnettersi dappertutto è sempre possibile dalla console account.

---

## 6. Restare al sicuro: checklist anti-phishing e contro le imitazioni

- Digita la password **solo** su https://keystone.starfed.org/ . Controlla la
  barra degli indirizzi ogni volta.
- Le email di recupero password e account arrivano **solo** da
  **keystone@starfed.org**.
- Lo staff ufficiale sono gli indirizzi **@starfed.org** e, in chat, i tre admin
  elencati. Chiunque altro non è staff, qualsiasi cosa dica.
- **Non** condividere mai la tua password, i tuoi codici monouso o il token di
  accesso della chat, con nessuno, per nessun motivo. Lo staff non te li chiederà mai.
- Se una pagina, un'email o un messaggio ti mette fretta ("urgente", "il tuo
  account verrà eliminato", "verifica ora"), è quasi sicuramente falsa. Fermati
  e chiedi in #help:cadaxity.it prima di fare qualsiasi cosa.
- Se pensi di aver inserito la password o un codice in una pagina falsa: cambia
  subito la password su keystone.starfed.org, disconnetti tutte le sessioni dalla
  console account e scrivi a info@starfed.org. Segnalare presto limita i danni.

---

## 7. I tuoi dati e la privacy (GDPR)

### 7.1 Cosa memorizziamo di te

Il tuo account Keystone contiene: nome utente, indirizzo email, nome
visualizzato, la tua password (memorizzata solo come hash sicuro), la
registrazione del tuo autenticatore/passkey e gli eventi di accesso.
I dati di identità vengono salvati
ogni notte (02:17 UTC) in uno storage crittografato.

### 7.2 Cosa vedono i servizi

Quando accedi a un servizio, Keystone gli comunica il tuo nome utente, il nome
visualizzato e l'indirizzo email. La tua password e i segreti dell'autenticatore
non vengono mai condivisi con alcun servizio.

### 7.3 Cancellare il tuo account e i tuoi dati (diritto all'oblio)

Per richiedere la cancellazione del tuo account e dei dati associati (diritto
GDPR alla cancellazione), scrivi a **info@starfed.org** dall'indirizzo email
presente sul tuo account, specificando che vuoi che il tuo account venga
eliminato. Cosa succede poi:

1. Verifichiamo che la richiesta arrivi dall'email del tuo account.
2. Il tuo login Keystone viene disabilitato e poi eliminato, il che revoca tutte
   le sessioni e blocca l'accesso a ogni servizio collegato: chat, media
   (Jellyfin/Seer/watch) ed email.
3. Gli account associati vengono disattivati o rimossi: il tuo account chat
   (`@nomeutente:cadaxity.it`) viene disattivato, il tuo utente media viene
   rimosso, la tua casella è gestita secondo la policy sulla posta.
4. I backup restano solo fino alla loro finestra di conservazione (per esempio,
   i backup della chat sono conservati 14 giorni) e poi vengono sovrascritti;
   dopo di che nessuna copia resta sui nostri sistemi.

Due limiti onesti: (a) qualsiasi cosa tu abbia inviato a **altri server**
(stanze chat federate, canali IRC, stanza pubbliche) è stata copiata lì al
momento e è fuori dal nostro controllo; non possiamo eliminare le copie degli
altri; (b) durante la finestra di conservazione, copie di backup possono
ancora esistere finché non scadono.

Puoi anche chiedere una copia dei tuoi dati (diritto di accesso) o la loro
correzione (diritto di rettifica) tramite la stessa email. Puoi correggere da
te nome ed email nella console account.

---

## 8. Quali servizi usano Keystone

| Servizio | A cosa lo usi |
|---|---|
| Chat (Matrix / Element) | Crea `@<nomeutente>:cadaxity.it` al primo accesso |
| Libreria media (Jellyfin) | Pulsante SSO sul web; Quick Connect nelle app |
| Richieste (Seer) | Accesso tramite il tuo account Jellyfin |
| Guarda ora (/fast/) | Accesso Keystone, sessione di 30 giorni |
| Webmail email + lettore di caselle | Accesso Keystone, TOTP obbligatorio |
| Repository di codice (git.dyno.cx) | Accesso Keystone |

---

## 9. Ottenere aiuto

- Stanza di chat: **#help:cadaxity.it**, aprila su
  https://matrix.to/#/#help:cadaxity.it
- Email: **info@starfed.org**
- Stato dei servizi: https://status.starfed.org/

Dicci il tuo nome utente (non la password, mai il codice) e cosa stavi facendo
quando è successo il problema.

---

## 10. Riferimento rapido

| Attività | Dove / come |
|---|---|
| Accedere | https://keystone.starfed.org/ (nome utente o email + password + codice a 6 cifre) |
| Gestire account, password, sessioni, autenticatori | Accedi, poi Account (in alto a destra) su keystone.starfed.org |
| Password dimenticata | "Password dimenticata?" nella pagina di login; l'email arriva solo da keystone@starfed.org |
| Configurare l'autenticatore | Obbligatorio al primo accesso; qualsiasi app TOTP va bene (QR code o chiave di configurazione) |
| Aggiungere una passkey | Console account, chiavi di sicurezza (Face ID / Touch ID / Windows Hello / YubiKey) |
| Disconnettersi dappertutto | Console account -> sessioni -> disconnetti tutto |
| Perso il telefono | Scrivi a info@starfed.org dall'email del tuo account |
| Email persa / account rubato | Scrivi a info@starfed.org - l'account viene sospeso finché non verifichiamo il vero proprietario |
| Richiedere la cancellazione dei dati (GDPR) | Scrivi a info@starfed.org dall'email del tuo account |
| Segnalare phishing / messaggi sospetti | info@starfed.org oppure #help:cadaxity.it |
| Pagina di stato | https://status.starfed.org/ |

---

## 11. Glossario (in parole semplici)

- **Keystone**: il nostro sistema di accesso unico; l'unico posto in cui inserisci
  la tua password Starfed.
- **Realm**: la directory "starfed" dentro Keystone che contiene tutti i nostri account.
- **SSO (single sign-on)**: accesso unico. Accedi una volta a Keystone e sei
  autenticato in tutti i servizi collegati.
- **OIDC (OpenID Connect)**: lo standard che permette ai servizi di verificare il
  tuo login Keystone senza vedere mai la tua password.
- **Hash della password**: una versione cifrata e unidirezionale della tua
  password. Possiamo verificare la password da esso ma non recuperarla.
- **TOTP / app di autenticazione**: un'app che genera un nuovo codice a 6 cifre
  ogni 30 secondi. Obbligatoria sul tuo account.
- **OTP (codice monouso)**: quei codici a 6 cifre. Uso singolo, scadono in fretta,
  non condividerli mai.
- **Passkey / WebAuthn**: un accesso moderno che usa la biometria del dispositivo
  o una chiave hardware (YubiKey). Extra opzionale sul tuo account.
- **Sessione**: uno stato di autenticazione su un dispositivo. Le sessioni Keystone
  durano fino a 30 giorni (timeout di inattività 7 giorni); alcuni servizi aggiungono
  limiti più brevi.
- **Azione richiesta**: qualcosa che Keystone ti fa fare al prossimo accesso, come
  configurare l'autenticatore o verificare l'email.
- **GDPR / diritto all'oblio**: il tuo diritto a far eliminare i tuoi dati personali;
  richiedilo scrivendo a info@starfed.org dall'email del tuo account.
- **Phishing**: pagine o messaggi falsi che cercano di farti dare la password o i codici.
