# Cadaxity Chat (Matrix) User Guide

Welcome to Cadaxity Chat, the Starfed community chat. This guide explains,
in plain language, how to use the chat: how to log in, how to use the app,
how to make calls, how to connect to IRC, and who controls which data.

No technical background is needed to read this. If anything is unclear,
ask us: email **info@starfed.org** or join the help room at
**https://matrix.to/#/#help:cadaxity.it** (that link opens the room in your
browser).

Quick links:

| What | Address |
|---|---|
| Chat in your web browser | https://chat.cadaxity.it |
| Log in / account management (Keystone) | https://keystone.starfed.org/ |
| Help room | https://matrix.to/#/#help:cadaxity.it |
| Help by email | info@starfed.org |
| Service status page | https://status.starfed.org/ |

---

## 1. Quick start

1. Open **https://chat.cadaxity.it** in your web browser.
2. You are automatically sent to **Keystone** (our single sign-on page at
   keystone.starfed.org). Log in with your usual Starfed username, password,
   and the one-time code from your authenticator app (TOTP).
3. You are sent back to the chat, logged in. The very first time you log
   in, your chat account is created for you automatically. There is nothing
   else to set up and no new password to invent.

On a phone, install **Element X** from the App Store or Play Store, choose
"Sign in with SSO", type `cadaxity.it` as the homeserver, and log in through
Keystone in the browser that opens. Details are in section 3.

---

## 2. What you are using: chat, homeserver, and client

Three words come up a lot. Here is what they mean:

- **Chat / the service**: the whole thing you use to talk with people.
- **Homeserver**: the server your account lives on. It stores your profile,
  your contacts, the rooms hosted on it, message history for our server, and
  uploaded files. Our homeserver is called **cadaxity.it**, and the software
  running it is called Synapse. Its technical address, which apps use to talk
  to it, is **https://matrix.cadaxity.it**.
- **Client**: the app you use to talk to the homeserver. A client can be a
  website, a phone app, or a desktop program. The one we recommend and
  configure is **Element** (Element Web in the browser, Element X on phones).

An analogy: the homeserver is like the post office that holds your mailbox,
and the client is like the mail app on your phone. Your address is tied to the
post office (the homeserver), not to the app. Our post office is `cadaxity.it`,
so your chat address looks like `@yourname:cadaxity.it`.

The chat protocol is called **Matrix**. "Matrix" is the rules that let all
the different servers and apps talk to each other, the same way email servers
all follow common rules.

---

## 3. Your account and how logging in works

### 3.1 One login for everything: Keystone SSO

Cadaxity Chat does not have its own passwords. Instead it uses **Keystone**,
Starfed's single sign-on (SSO) system, at **https://keystone.starfed.org/**.
When you log in to Keystone with your Starfed username, password, and
authenticator code, you are also logged in to chat.

- Your chat account is created **automatically on your first successful
  Keystone login**. There is no registration form, no "sign up" button, and
  no separate Matrix password.
- Your chat address is `@<your Keystone username>:cadaxity.it`. If your
  Keystone username is `exampleuser`, your chat address is
  `@exampleuser:cadaxity.it`.
- If your Keystone account is disabled, your chat access stops with it. Your
  username cannot be changed (see the Keystone guide), so your chat address
  stays the same for the life of your account.

### 3.2 Logging in on the web (Element Web)

1. Go to **https://chat.cadaxity.it**.
2. The site immediately redirects you to Keystone. (This is normal; the chat
   site is preconfigured to sign you in through Keystone automatically.)
3. Enter your Starfed username and password, then your authenticator (TOTP)
   code.
4. Keystone sends you back to the chat, logged in. The web app is branded
   "Starfed Chat" and is preconfigured for our server, so you do not need to
   type any server address.

### 3.3 Logging in on a phone (Element X, iOS or Android)

1. Install **Element X** from the App Store or Google Play.
2. On the welcome screen, choose **"Sign in with SSO"** (also called
   "Continue with single sign-on").
3. When asked for the homeserver, type **`cadaxity.it`** (or the full address
   `https://matrix.cadaxity.it`). The app finds our server automatically.
4. A browser opens at Keystone. Log in with your Starfed username, password,
   and authenticator code.
5. Return to the app. You are logged in, and your account
   `@<username>:cadaxity.it` is created if this is your first login.

### 3.4 Logging in with other clients: the important rule

You are not locked to Element. Any Matrix client can be used **as long as it
supports OIDC login**. OIDC (OpenID Connect) is the technical name for the
"Sign in with SSO" flow described above; many apps show it as an "SSO",
"Continue with...", or "Log in with single sign-on" button.

What to check before installing or configuring a client:

- The client must offer an **OIDC / SSO login option** that lets you pick an
  identity provider. On our server the provider is named **Keystone**.
- When the client asks for a homeserver, enter **`cadaxity.it`** or
  **`https://matrix.cadaxity.it`**.
- If the client **only offers a username and password form, it cannot log you
  in**. This is not a bug and there is no password to find: accounts on
  cadaxity.it are created through Keystone and have no local Matrix password.
  Registration is also turned off, so "create account" screens in such apps
  will not work either.
- The clients we support and test are **Element Web** (browser) and
  **Element X** (phones). Other clients with OIDC support may work, but they
  are not tested by us; ask in the help room before relying on one.

### 3.5 A warning about call.cadaxity.it

**https://call.cadaxity.it** is not a chat login page. It is the backend that
powers the call interface inside Element. If you open it directly in a
browser, it will ask for a Matrix password, and that login is **not
supported**. Always start calls from the call button inside a room in Element
(see section 6). Do not bookmark it as a way to "log in to chat".

### 3.6 Sessions and devices

Every login creates a session (sometimes shown as a "device"). To see where
you are logged in:

- Element Web: **Settings -> Sessions** (or "Security & Privacy").
- Element X: **Settings -> Sessions**.

You can sign out any session remotely from there. If you lose a phone, sign
out its session immediately, then tell us in the help room or by email.

An **access token** is a long secret string that acts like a password for apps
and admin tools. You can find yours in Element under **Settings -> Help &
About -> Advanced -> Access token**. Never share it with anyone, never paste
it into chat, and never enter it into a website you do not trust. We will
never ask you for it.

---

## 4. All the addresses, and what each one is for

| Address | What it is | Who uses it |
|---|---|---|
| https://chat.cadaxity.it | The chat web app (Element Web, branded Starfed Chat) | Everyone |
| https://matrix.cadaxity.it | The homeserver itself: the technical API clients use, and the federation endpoint other servers use to reach us | Apps, other servers |
| cadaxity.it | The "server name"; your address suffix, and the discovery page that tells apps where matrix.cadaxity.it is | Everyone (typed into apps) |
| https://call.cadaxity.it | Call interface backend used inside Element rooms. Not a login page | Element, automatically |
| https://rtc.cadaxity.it | The call media server (LiveKit) that carries group call audio and video | Call clients, automatically |
| turn.cadaxity.it | The relay (TURN server) that helps one-to-one calls connect when a direct connection is blocked | Call clients, automatically |
| https://keystone.starfed.org/ | Keystone, the single sign-on page where you actually type your username and password | Everyone |

You only ever need to remember **chat.cadaxity.it** (to chat) and
**cadaxity.it** (to type into a mobile app). Everything else happens
automatically.

---

## 5. Using the chat (the Element interface)

This section describes the web app at chat.cadaxity.it. Element X on a phone
has the same concepts with a slightly different layout.

### 5.1 The layout

- **Far left, the space bar**: icons for your spaces (groups of rooms, like
  workspaces). "Home" shows everything.
- **Next column, the room list**: all your rooms and direct messages, with
  unread badges.
- **Top of the room list**: a search field to find rooms, people, and
  messages.
- **Main area**: the room you have open, with the message history and the
  message box at the bottom.
- **Room header (top of the main area)**: the room name, buttons for voice and
  video calls, threads, room info, and notification settings.

### 5.2 Rooms and direct messages

- A **room** is a group chat with a name, like `#general`.
- A **direct message (DM)** is a private conversation with one or more
  specific people. You start one from the "People" section: search for the
  person's full address, e.g. `@friend:matrix.org`, and start a chat.
- Rooms and DMs appear in the same list. DMs usually show the other person's
  display name.

### 5.3 Creating a room

1. Click the **+** next to "Rooms" (or "Home"), then "Create room".
2. Give it a name and optionally a topic (a one-line description).
3. Choose **Public** (listed in the room directory, anyone can join) or
   **Private** (invite only).
4. Encryption: see section 9. The default is **off**. Turn it on only for
   sensitive private rooms that will never be bridged to IRC.
5. Invite people by their full Matrix address.

### 5.4 Inviting people

- Inside a room, use **Add people** / the invite button, or click the member
  count in the room header.
- You can invite anyone on any Matrix server by their full address:
  `@name:their-server.example`. Federation (section 7) makes this work.
- For a public room, you can also share the room link or its address
  `#room:cadaxity.it`.
- To invite someone who is not on chat yet: they first need a Starfed/Keystone
  account. Send them the invite to https://keystone.starfed.org/ and tell them
  to log in once at https://chat.cadaxity.it; their chat account is then
  created and they can join your room.

### 5.5 Everyday message features

- **Send**: type in the box at the bottom and press Enter. Shift+Enter makes
  a new line.
- **Attachments**: the paperclip button (or drag and drop) sends files,
  images, and videos. Images up to about 32 megapixels are accepted.
- **Emoji**: the smiley button, or type `:smile:` style shortcodes.
- **Reactions**: hover over a message and click the smiley to react.
- **Reply**: hover over a message and choose reply; the message quotes yours.
- **Threads**: use "Reply in thread" to start a side conversation that does
  not clutter the main room. The room header has a threads button to see all
  threads.
- **Edit**: you can edit your own recent messages (the three-dot menu).
- **Delete**: the three-dot menu also lets you remove your own messages.
- **Pin**: room moderators can pin important messages; pinned messages are
  listed in the room info.
- **Formatting**: `*italic*`, `**bold**`, `` `code` ``, and links are
  supported. Pasting a link may show a preview of the page (see section 10
  for what that means for privacy).

### 5.6 Search

Use the search field at the top of the room list to search across your rooms
and messages. Inside a room, the magnifier in the room header searches just
that room.

### 5.7 Notifications

- The bell icon in the room header lets you choose per room: all messages,
  mentions only (`@yourname`), or none.
- Default notification settings are in **Settings -> Notifications**.
- On your phone, allow notifications in the phone's system settings for
  Element X.

### 5.8 Your profile and settings

- Click your avatar (top left) to set your **display name** and **profile
  picture**. Other users see these. Your address `@you:cadaxity.it` stays
  the same.
- **Settings -> Preferences**: theme (light/dark), language, composer
  options, and more.
- Note: the chat site is preconfigured. You cannot switch it to a different
  server from inside the web app (custom server URLs are disabled on purpose),
  and guest access is disabled (see section 6.6).

### 5.9 Security and privacy settings

- **Settings -> Security & Privacy**: here you find your list of sessions
  (logged-in devices), the option to set up a **recovery key** (strongly
  recommended, see section 9), and encryption verification tools.
- Verify important contacts: open a DM with someone, open their profile,
  and use "Verify" to compare emoji/keys, so you know you are really talking
  to them in encrypted rooms.

### 5.10 Spaces

A **space** is a collection of rooms, like a folder or a server in other chat
apps. Starfed has a community space; you can create your own spaces to group
rooms, and join public spaces. Use the space bar on the far left to switch.

---

## 6. Calls and video meetings

There are **two kinds of calls** on cadaxity.it. You usually do not need to
choose; Element picks automatically. But it helps to know the difference when
troubleshooting.

### 6.1 The two types of calls, in plain terms

1. **Legacy calls (mostly one-to-one)**. A classic WebRTC call. Your
   device tries to connect directly to the other person's device. If your
   networks allow it, the audio/video flows directly between you, which is
   the fastest and most private option. If a direct connection is blocked
   (strict Wi-Fi, corporate firewalls, some mobile networks), the media is
   relayed through our **TURN server** at `turn.cadaxity.it` (port 3478,
   UDP and TCP, with relay ports 49152 to 49199 UDP). A relayed call still
   works, it just uses our server's bandwidth and may be slightly less
   smooth.
2. **MatrixRTC group calls ("Matrix calls")**. The modern call system used
   for group calls and by current Element apps. When you start a call in a
   room, Element loads the **Element Call** interface from
   `https://call.cadaxity.it`, and the actual audio/video is carried by our
   own **LiveKit** server at `https://rtc.cadaxity.it`. A LiveKit server is
   an "SFU": it mixes everyone's audio and video and sends each participant
   a personalized stream, which is what makes group calls with many people
   work smoothly. Your login is authorized automatically with your existing
   Keystone session through a component called lk-jwt; there is no separate
   password. If the direct media path is blocked, LiveKit falls back to our
   TURN server.

In short: one-to-one calls usually go direct or through TURN, and group
calls go through Element Call plus our LiveKit server. Both are end-to-end
encrypted when the room is encrypted; for unencrypted rooms the call is
encrypted between you and the servers involved, but not end-to-end.

### 6.2 Starting a call

1. Open a room or DM.
2. Click the **phone icon (voice call)** or **camera icon (video call)** in
   the room header.
3. Element may ask which call type to use; the default (Element Call /
   MatrixRTC) is recommended for group calls. For a one-to-one call either
   works.
4. Allow **microphone and camera** when your browser or phone asks. You can
   click the icons in the address bar to double-check.
5. Others in the room see the call and can join with one click. You can
   also copy the call link and send it to people in the room.

### 6.3 Inside a call

Buttons for: mute/unmute, camera on/off, screen share, raise hand, reactions,
participant list, and hang up. On phones, Element X has the same controls.
Audio and video quality adapt to your connection automatically.

### 6.4 How your call travels (and what we run)

- Element Call interface: `https://call.cadaxity.it` (loaded inside Element).
- Media server: LiveKit at `https://rtc.cadaxity.it` (health check at
  `/healthz`). Media uses UDP ports 50000 to 50050, with TCP port 7881 as a
  fallback.
- Relay for blocked networks: TURN at `turn.cadaxity.it:3478` (UDP and TCP).
- Your call is tied to your chat account; only chat users can join calls in
  our rooms.

### 6.5 Troubleshooting calls

- Chat works but calls do not? In most cases the network is blocking the
  call traffic (some hotel, office, or school Wi-Fi blocks the UDP ports
  calls use). Try a different network, your phone's mobile data, or a VPN.
- Note: TURN over TLS (port 5349) is not enabled yet, so very restrictive
  networks that block all UDP may fail. This is a known limitation.
- Check that the browser has microphone/camera permission, and that no other
  app is using the microphone.
- Reload the page and rejoin the call; if a call gets stuck with "ghost"
  participants, leave and start a fresh call.
- If calls fail for everyone, check https://status.starfed.org/ and ask in
  the help room.

### 6.6 Guests

Guest access is currently **disabled**: everyone in a call (and in our
rooms generally) needs a cadaxity.it account, which means a Starfed/Keystone
login. If you need to include an outsider in a meeting, ask in the help
room; the admins can advise on the current options.

---

## 7. Federation: chatting with people on other servers

### 7.1 What federation is

Our server, cadaxity.it, is connected openly to the rest of the Matrix
network. **Federation** means servers talk to each other over the internet so
that users on different servers can chat, just like you can email someone on a
different email provider. Other servers include big public ones like
matrix.org, and servers run by other communities, companies, and
individuals.

Your address `@you:cadaxity.it` works anywhere in the Matrix network, the
same way an email address works across providers.

### 7.2 What this means in practice

- You can chat one-to-one with anyone on any Matrix server by searching
  their full address, e.g. `@someone:matrix.org`.
- You can join rooms hosted on other servers, and people on other servers
  can join public rooms hosted on cadaxity.it.
- Our public room directory is limited to rooms on cadaxity.it (the web app is
  configured to list only our server), but rooms on other servers are still
  reachable if you have their link or address.
- Profile lookup over federation is allowed, so you can find and see the
  profiles of users on other servers.
- Technical detail, in case an app asks: our "well-known" discovery page at
  `https://cadaxity.it/.well-known/matrix/server` points other servers to
  `matrix.cadaxity.it:443`.

### 7.3 What we control, and what we do not

This is important to understand. In short: for traffic that stays inside our
homeserver we are responsible for your data; outside of our homeserver, we do
not control data and messages once they are sent to other homeservers.

**We control only our own homeserver.** On cadaxity.it we can manage
accounts, remove content from our server, suspend abusive accounts, and
block abusive remote servers. Your account, your login, the rooms hosted on
cadaxity.it, and files uploaded to our server are stored on our machines and
backed up nightly (see section 10).

**Once a message leaves our server, we no longer control it.** Concretely:

- Any message you send into a room that has members on other servers is
  copied to those servers. Their admins can read, log, moderate, retain, or
  delete their copies according to their own rules. We cannot reach into
  their servers to remove anything.
- Public rooms are, as the name says, public: anyone on the internet can read
  them, including search engines and archive services.
- Rooms bridged to IRC (section 8) are copied onto IRC networks, whose
  operators and channel owners may keep logs. Assume IRC channels are fully
  public.
- Deleting a message sends a "redaction" to servers that received it, and
  well-behaved servers remove it. But we cannot guarantee removal of copies
  that were already cached, backed up, screenshotted, or quoted by someone.
- Link previews: when you paste a URL in a room, our server fetches that
  page to generate the preview. The website you link to will see a request
  from our server (they see an IP address of our infrastructure, not your
  chat address, but the site can log the request).

**Practical rules that follow from this:** treat anything you post in a
public, federated, or IRC-bridged room as permanently public. For sensitive
conversations, use a private room with encryption turned on (section 9) and
only invite people you trust. Never share passwords, keys, or personal
documents in chat at all; chat is not a secrets vault.

---

## 8. The IRC bridge (Heisenbridge)

The chat can connect to **IRC**, the older chat protocol still used by many
open-source communities (for example Libera.Chat at `irc.libera.chat`).
The bridge is a bot called **Heisenbridge**, with the address
**@heisenbridge:cadaxity.it**.

Key thing to understand: this is a **personal bouncer**, not a shared relay.
Every user gets their own IRC connection and their own IRC nickname. There
is no shared "cadaxity bot" that relays channels for everyone; what you
connect to is yours.

### 8.1 Setting up your IRC connection

1. In the chat, start a **direct message with @heisenbridge:cadaxity.it**
   (search for the address in the People section).
2. Send `help` to see the full command list for your version.
3. Add a network, for example Libera.Chat:
   ```
   ADDNETWORK libera
   ADDSERVER libera irc.libera.chat 6697 --tls
   OPEN libera
   CONNECT
   ```
4. Join a channel: `JOIN #your-channel`.
5. To log into your IRC nickname (NickServ) or use SASL, open the network
   room the bridge creates and follow its instructions there. Your IRC
   credentials are stored in **your own Matrix account data**, not in the
   server configuration, and they are included in the nightly backup of your
   account data.

### 8.2 Bridging a Matrix room to an IRC channel

1. Make sure the Matrix room is **not encrypted** (see 8.3).
2. Invite **@heisenbridge:cadaxity.it** into the room.
3. From the bridge's network room, use the `PLUMB` command (send `help` in the
   bridge room for the exact syntax) to connect the Matrix room to an IRC
   channel.
4. Messages then flow both ways: what you type in the Matrix room appears in
   the IRC channel, and IRC messages appear in the Matrix room. IRC users
   show up in the Matrix room with bridged names.

There is also an optional shared room `#irc:cadaxity.it` for coordinated
bridging; it must stay unencrypted as well.

### 8.3 The encryption rule for bridged rooms

IRC has no end-to-end encryption, so the bridge cannot read encrypted
rooms. **Any room connected to IRC must be unencrypted.** Since room
encryption is off by default on our server, a normal new room is fine; just
never enable encryption on a room you plumb to IRC. Private rooms that are
only on Matrix can be encrypted normally (section 9).

### 8.4 Notes

- The bridge owner is the admin account `@admin:cadaxity.it`; server admins
  authorize users and manage the bridge's control room. As a user you do
  not need to do anything there.
- If you remove a network or disconnect, your IRC nick may stay "in use" on
  the IRC network for a short while; reconnect with `CONNECT` in the network
  room.

---

## 9. Encryption and keeping your history safe

### 9.1 What end-to-end encryption (E2EE) means

In an encrypted room, messages are scrambled on your device and only
unscrambled on the devices of the room members. **The server cannot read
encrypted rooms.** It stores and forwards the scrambled text, nothing more.

### 9.2 How cadaxity.it is set up

- Room encryption is **off by default** on our server. This is deliberate: it
  is what allows the IRC bridge to read the rooms you connect, and it keeps
  things simple for casual rooms. The tradeoff is that unencrypted rooms are
  stored in readable form on our server (server admins can technically read
  them, the same way a post office can open unsealed letters).
- You can **enable encryption manually** when creating a private room, or in
  an existing room's settings (if the room has no IRC bridge attached).
- For sensitive one-to-one chats, always use encryption.

### 9.3 The recovery key: do not lose it

When you enable encryption, Element offers a **recovery key** (also called a
security key). It is the only way to get back your encrypted message history
on a new device or after logging out everywhere. The server cannot recover
encrypted history for you.

- Save the recovery key somewhere safe (a password manager, or printed and
  stored securely). Do not paste it into chat.
- In Element: **Settings -> Security & Privacy** shows your recovery status
  and lets you reset it if needed.
- When a new device logs in, "verify" it from an already trusted device so
  encrypted rooms work there too.

---

## 10. Your data: where it lives, backups, and what leaves our hands

### 10.1 What stays on our servers

- Your account (`@you:cadaxity.it`), profile, and login (via Keystone).
- Rooms hosted on cadaxity.it, their message history (in unencrypted form
  unless the room is encrypted), and uploaded files/media.
- Your settings and, for the IRC bridge, your per-user IRC configuration.

### 10.2 Backups

- Every night at **02:47 UTC** we take a full database dump of the chat server
  plus a mirror of the media/files, and store them in encrypted
  S3-compatible storage (the `kluster` bucket). Database backups are kept for
  **14 days**; media is kept as a mirror.
- If the server is ever rebuilt from scratch, the backups are restored
  automatically.
- If you accidentally delete something important on our server, ask quickly in
  the help room or by email: the sooner we know, the more likely a recent
  nightly backup can help.

### 10.3 What leaves our hands (summary)

Everything described in section 7.3 and 8: federated messages, public rooms,
IRC-bridged rooms, and link previews. Remember the rule: **internal chat on
our server is ours to protect and back up; anything that travels to another
server, network, or website is outside our control from that point on.**

Also note: other participants can always screenshot, forward, or copy
messages. Encryption protects against servers and outsiders reading the
room, not against the people you invited into it.

### 10.4 A fresh start

Cadaxity Chat started with a **completely fresh database**. Nothing was
imported from the old sardiniangale.org server: no old accounts, rooms,
history, or files. Your account here is new even if you used the old server
under the same nickname.

---

## 11. Staying safe: moderation, reporting, and blocking

- **In a room**: the room's moderators are listed in the room info (member
  list shows roles). Use the three-dot menu on a message to **report** it. The
  report goes to the room's moderators and to the private
  `#moderation:cadaxity.it` room.
- **Blocking and muting**: you can ignore a user from their profile or from a
  message's menu.
- **Server-level problems** (spam accounts, abuse, broken federation): the
  server admins are `@sardiniangale:cadaxity.it`, `@ludosir:cadaxity.it`,
  and `@dynobytes:cadaxity.it`. You can also email **info@starfed.org**.
- Admins can suspend accounts, delete content from our server, and block
  abusive remote servers.
- Be careful with links and files from strangers: do not open unexpected
  executables, and do not enter your Keystone password on any page that is
  not `keystone.starfed.org`. Phishing is the most common way accounts get
  stolen. Our login page is always under starfed.org; the chat is always
  under cadaxity.it.

---

## 12. Getting help

- **Help room**: `#help:cadaxity.it`, open it at
  **https://matrix.to/#/#help:cadaxity.it** (opens the chat in your browser;
  log in with Keystone first if needed).
- **Email**: **info@starfed.org**.
- When asking for help, include: your Matrix address (`@you:cadaxity.it`),
  which app and device you are using (browser, Element X on Android/iOS,
  etc.), what you tried, what happened instead, the approximate time, and a
  screenshot if possible (blur anything sensitive). The more detail, the
  faster we can help.
- For outages, check **https://status.starfed.org/** first.

---

## 13. Quick reference

| Task | How |
|---|---|
| Open chat in a browser | https://chat.cadaxity.it (logs in via Keystone) |
| Log in on a phone | Element X, "Sign in with SSO", homeserver `cadaxity.it` |
| Your chat address | `@<keystone username>:cadaxity.it` |
| Start a call | Phone/video icon in the room header |
| Group call backend | call.cadaxity.it (inside Element only; not a login page) |
| Group call media | rtc.cadaxity.it (LiveKit) |
| Call relay for blocked networks | turn.cadaxity.it (TURN, port 3478) |
| Chat with someone on another server | Search their full address `@name:their-server` |
| Connect to IRC | DM @heisenbridge:cadaxity.it, send `help` |
| Bridge a room to IRC | Invite the bot, PLUMB from the network room, keep the room unencrypted |
| Enable encryption | When creating a private room (off by default) |
| Save your recovery key | Settings -> Security & Privacy (do this once) |
| See logged-in devices | Settings -> Sessions |
| Report a message | Three-dot menu on the message -> Report |
| Get help | #help:cadaxity.it (https://matrix.to/#/#help:cadaxity.it) or info@starfed.org |

---

## 14. Glossary (plain language)

- **Matrix**: the open protocol (set of rules) that chat servers and apps use
  to talk to each other.
- **Homeserver**: the server your account lives on. Ours is `cadaxity.it`,
  reachable technically at `matrix.cadaxity.it`, running the Synapse software.
- **Server name**: the part after the `@` and `:` in a Matrix address. Ours is
  `cadaxity.it`.
- **Client**: the app you use (Element Web, Element X, ...).
- **SSO / OIDC (OpenID Connect)**: "single sign-on". Logging in once at
  Keystone logs you into chat too. Every client you use must support OIDC;
  password-only clients cannot sign in to cadaxity.it.
- **Federation**: servers talking to each other so users on different servers
  can chat.
- **Room**: a chat channel. Can be public (listed, anyone can join) or private
  (invite only).
- **DM (direct message)**: a private conversation with specific people.
- **Space**: a collection of rooms, like a folder.
- **Bridge**: a bot that copies messages between Matrix and another system.
  Ours is Heisenbridge, connecting to IRC, one personal connection per user.
- **E2EE (end-to-end encryption)**: messages scrambled on your device so only
  room members can read them; the server cannot.
- **Recovery key**: the only backup of your encrypted history; store it
  safely.
- **TURN**: a relay server that helps calls connect when a direct connection
  between two users is blocked by a firewall or router. Ours is
  `turn.cadaxity.it`.
- **SFU (LiveKit)**: a server that mixes group call audio/video and sends
  each participant their own stream. Ours is `rtc.cadaxity.it`.
- **Legacy call**: the older WebRTC call type, used mainly for one-to-one
  calls, direct or via TURN.
- **MatrixRTC / Matrix call**: the newer call system (Element Call +
  LiveKit) used for group calls. Started from the call button in a room.
- **Element Call widget**: the call interface loaded from `call.cadaxity.it`
  inside Element.
- **Well-known**: small public files at `cadaxity.it/.well-known/matrix/...`
  that tell other servers and apps how to find and reach our homeserver.
- **Redaction**: message deletion. Propagates to servers that received the
  message, but copies elsewhere (caches, screenshots, IRC logs) cannot be
  recalled.
