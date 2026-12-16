# Watching Media: A User Guide

This guide explains how to **watch** movies and shows on Starfed. It is not
about requesting new titles (that happens in Seer, see the pointer in
section 3). It covers the two ways to watch from
**https://watch.sardiniangale.org**, the warnings you should read before
using the instant option, and how to watch on your TV, phone, or computer
with other apps.

No technical background is needed. Stuck? Email **info@starfed.org** or ask
in **#help:cadaxity.it** at https://matrix.to/#/#help:cadaxity.it

---

## 1. The front door: watch.sardiniangale.org

Open **https://watch.sardiniangale.org** in any browser. You land on a page
that says "Two ways to watch. Same kitchen." and shows two big buttons:

| Button | What it means | Best for |
|---|---|---|
| **Dine in** | Watch from **our own library** (Jellyfin, branded Odyssey). You request a title ahead of time in Seer, it gets added to the library, then you watch it. | Big screen, best quality, widest choice. Costs a wait. |
| **Fast food** | **Watch now** from third-party streaming sites, no wait. | Something right this second. |

Think of it like a restaurant kitchen: dine in is the full menu cooked for
you (slower, better, more choice), fast food is what is instantly at the
counter (quick, but a limited menu and uneven quality).

---

## 2. Dine in: watching from our library (Jellyfin / Odyssey)

### 2.1 What you get

- Our own library of **Movies** and **Shows**, stored on our servers.
- Full, consistent quality: everything is standardized to **1080p, H.264,
  standard colors (SDR), MP4 files with external subtitle files**. Even if a
  movie was originally 4K or HDR, we keep a version that plays everywhere,
  on every device, without special settings.
- Your home screen shows **Continue Watching**, **Next Up** (the next
  episode of shows you are following), **Latest Movies**, **Latest Shows**,
  and **My Media**.
- Your watch progress, favorites, and playlists are saved to your account.

### 2.2 Logging in

1. Open **https://jellyfin.sardiniangale.org**.
2. Click the **Keystone** button. You are sent to
   **https://keystone.starfed.org/**, where you log in with your usual
   Starfed username, password, and authenticator code, exactly like for
   chat.
3. You are sent back to Jellyfin, logged in.

Important: there is **no username/password form** on Jellyfin for normal
users, and it would not work anyway: password login is switched off and
blocked at the edge. Your only sign-in is Keystone. On native apps (TV,
phone), use **Quick Connect** instead, see section 5.

### 2.3 What "quality" means here, in plain words

We store one standardized version of each title so it plays directly on
your device (this is called **direct play**). Your device does not need to
convert anything, so playback starts fast and looks consistent. For the rare
case where the audio or container needs a light repackaging (remux) or the
sound needs converting, that is still allowed. **Full video conversion
(transcoding) is switched off on purpose**: instead of slowly converting a
file mid-playback, the server simply will not do it, so if something cannot
start, tell us in the help room rather than waiting for a spinner.

Subtitles: external subtitle files (SRT) are supported and can be switched
in the player.

### 2.4 If you are in Australia

If you are located in Australia, our DNS automatically sends you to a
second copy of the library running in **Sydney**, so video starts faster and
uses less of your data cap. It has a local cache of the most popular titles.
You sign in the same way (Keystone) and see the same library. You do not need
to do anything; it just happens based on where you are.

---

## 3. Fast food: watch now (third-party streams)

Fast food is at **https://watch.sardiniangale.org/fast/** (the landing page
button is "Enter the menu").

### 3.1 What it is

A built-in browser page that searches a catalog of **popular movies and
shows** (metadata from TMDB) and plays them through **third-party streaming
sites** (called vidsrc and vixsrc). Nothing is added to our library and
nothing is downloaded to our servers; the video comes from those third-party
sites directly to your screen.

### 3.2 Signing in

The first time, you are sent to **Keystone** (keystone.starfed.org) and log
in with your Starfed username, password, and authenticator code. The session
lasts **30 days** (one month), then you log in again. After that, "Enter the
menu" goes straight in.

### 3.3 Warnings: read this before your first fast-food watch

- **Never type your password, payment details, or Keystone login into the
  video player or any page it opens.** The player will never legitimately ask
  for them. The only place you ever enter your Starfed login is
  **keystone.starfed.org**. The player page shows this warning on screen
  too.
- **Do not install anything** the player pages offer (no "download this
  player", no browser extensions, no apps). Watching happens in the browser
  tab, nothing else is needed.
- The third-party sites show **their own ads and trackers**. We do not
  control, audit, or remove them. If an ad page looks suspicious, close
  the tab and tell us in the help room.
- **Selection is limited to popular titles.** If you do not find something,
  it is probably not in the fast-food catalog. Use Dine in (request it in
  Seer) for anything else.
- **Quality is inconsistent**: some titles are great, some are blurry or
have wrong audio. There is a quality indicator and a Source selector
(mirror sites) in the player toolbar if one source is bad; try another
source.
- Audio language: the default audio is Italian where available; the
  **last-resort new-tab option (vixsrc)** lets you switch audio language
  (Italian/English). It opens in a **new tab on purpose**, and only use it
  when you need a different audio track.
- Your **Continue watching** and **My List** are saved in your browser, tied
  to your Keystone account. Clearing the browser's site data clears them.

### 3.4 How to watch something

1. Open https://watch.sardiniangale.org and click **Enter the menu**
   (sign in with Keystone if asked).
2. Browse the home rows or use **search** to find a movie or show.
3. Click the title. On the title page you can see details and, for shows,
   the season and episode list.
4. Press **play**. The video loads in the embedded player (vidsrc by
   default).
5. In the player you can: pause/play, seek, change **quality**, switch
   **Source** (mirror), go **theater mode** (hides the page around the
   video), go fullscreen, and on TV remotes use back/next.
6. There is a **compatibility mode** toggle if the player misbehaves in
   your browser; try it if controls overlap or the video will not start.
7. To pick up later: the title appears in **Continue watching** on the home
   page and resumes where you left off.
8. To save it: **My List** (a plus button on titles). It is stored in your
   browser per account.
9. On a phone, you can **Add to Home Screen**: the page then opens like an
   app with the Odyssey icon.

### 3.5 If the player will not cooperate

- Try the **Source** selector (another mirror).
- Try **compatibility mode**.
- Reload the page. If a search ever shows an error instead of results,
  press **Retry** once; do not keep reloading.
- Try the last-resort new-tab option for a different audio track only.
- If it still fails, check https://status.starfed.org/ and ask in the help
  room with the title name.

---

## 4. Dine in vs fast food: quick comparison

| | Dine in (Jellyfin library) | Fast food (/fast/) |
|---|---|---|
| Where | https://jellyfin.sardiniangale.org | https://watch.sardiniangale.org/fast/ |
| What you watch | Our library (Movies, Shows) | Popular titles from third-party sites |
| Wait time | Title must be requested first (Seer) and added | Instant |
| Quality | Consistent 1080p standard version | Inconsistent |
| Ads/trackers | None from us | Third-party sites show their own ads/trackers |
| Sign-in | Keystone | Keystone (30-day session) |
| Works on | Browser + many apps and TVs (section 5) | Browser (phone home-screen app too) |
| Your history | Saved on your account (server side) | Saved in your browser (per account) |
| Passwords in player | N/A | Never enter any, see warnings |

Rule of thumb: **want something specific and good? Dine in.** **Want
something right now and it is a popular title? Fast food.**

---

## 5. Watching on your TV, phone, or computer with other apps (external Jellyfin clients)

The library (Dine in) is a **Jellyfin** server, so you can use any good
Jellyfin app, not just the browser. Fast food only works in the browser
page; there is no app for it.

### 5.1 The one rule: sign in with Quick Connect or SSO, never a password

Normal accounts have **no password** on our Jellyfin (password login is
disabled and blocked). In an app, you sign in one of two ways:

- **Quick Connect** (works in every official-style app): the app shows you a
  short code, and you approve it from a browser that is already signed in.
- **SSO button** (if the app has one): it opens Keystone, you log in there,
  and the app is signed in.

If an app only offers a username + password box, it cannot sign you in.

### 5.2 Quick Connect, step by step

1. In the app, choose **Add server** (or "Connect to server") and enter the
   address: **https://jellyfin.sardiniangale.org**
2. On the app's login screen, choose **Quick Connect**. The app shows a code
   (and sometimes a QR code).
3. On a computer or phone browser, open **https://jellyfin.sardiniangale.org**
   and sign in with the **Keystone** button.
4. In Jellyfin, open your **user menu (top right) -> Quick Connect** (also
   called "Authorize Quick Connect"), enter the code from the app, and
   approve it.
5. The app is now signed in as your account. Your Continue Watching and
   settings follow you.

If the app has an SSO/Keystone button instead, use that: it opens Keystone,
you log in with username + password + authenticator code, and you are back in
the app, signed in.

### 5.3 Which app on which device

| Device | App to use | Sign-in |
|---|---|---|
| Any computer, browser | Just https://jellyfin.sardiniangale.org | Keystone button |
| Android phone/tablet | Jellyfin (Google Play / F-Droid) | Quick Connect or SSO |
| Android TV / Fire TV | Jellyfin for Android TV / Fire TV | Quick Connect or SSO |
| iPhone / iPad | Swiftfin, or Infuse (paid) | Quick Connect or SSO |
| Apple TV | Swiftfin, or Infuse (paid) | Quick Connect or SSO |
| Windows / macOS / Linux computer | Jellyfin Media Player (desktop app) or the browser | Quick Connect or SSO |
| Kodi | Jellyfin for Kodi plugin | Quick Connect or SSO |

Notes:

- We test the browser and the official Jellyfin apps most. Other apps
  (Swiftfin, Infuse, Kodi) generally work because they support Quick
  Connect/SSO, but we cannot test every app: if one misbehaves, ask in the
  help room and use the browser meanwhile.
- In the app, point it at **https://jellyfin.sardiniangale.org** (not the
  watch portal, not Seer).
- Once signed in, the app shows the same Movies and Shows libraries, your
  Continue Watching, and lets you pick subtitles and audio tracks in the
  player.
- Some apps offer offline downloads. If offered, downloaded copies live on
  that device only.
- If an app asks for a server "name", anything works, e.g. "Odyssey".

### 5.4 Playback problems in an app

Because video transcoding is disabled server-side (section 2.3), a title
that cannot be played directly will fail fast instead of buffering forever.
If a title fails in one app: try the browser, try another app, then tell us
which title and which app in the help room. Also check
https://status.starfed.org/.

---

## 6. Requesting something that is not in the library (pointer only)

This guide is about watching. To get a title added to the library, use
**Seer** at **https://seer.sardiniangale.org/** (sign in through Jellyfin
Quick Connect, same idea as section 5.2). Search the title, request it, and
once it is approved and downloaded it appears in Jellyfin under Dine in.

---

## 7. Privacy in one paragraph

Dine in (Jellyfin) keeps your watching on our servers: your account, watch
progress, and the video files stay with us, and Australian viewers are
routed to our Sydney copy of the same library. Fast food is different by
design: the video and the player come from third-party sites, which see
their own traffic and show their own ads. We never ask for your password in
the player, and the only login pages you should ever use are
**keystone.starfed.org** (your Starfed login) and the Starfed service pages
themselves.

---

## 8. Getting help

- Chat room: **#help:cadaxity.it**, open at
  https://matrix.to/#/#help:cadaxity.it
- Email: **info@starfed.org**
- Service status: https://status.starfed.org/

Tell us: which option you used (Dine in or Fast food), the exact title,
which device/app, and what happened. A screenshot helps (blur anything
private).

---

## 9. Quick reference

| Task | Where |
|---|---|
| Front door (two ways to watch) | https://watch.sardiniangale.org |
| Watch from our library (browser) | https://jellyfin.sardiniangale.org |
| Watch now, third-party streams | https://watch.sardiniangale.org/fast/ (Keystone sign-in) |
| Request a new title | https://seer.sardiniangale.org/ |
| Sign in everywhere | Keystone at https://keystone.starfed.org/ (username + password + authenticator code) |
| Sign in on a TV/phone app | Server https://jellyfin.sardiniangale.org, then Quick Connect or SSO |
| Status page | https://status.starfed.org/ |
| Help | info@starfed.org or #help:cadaxity.it (https://matrix.to/#/#help:cadaxity.it) |

---

## 10. Glossary (plain language)

- **Library**: our collection of movies and shows on our servers.
- **Jellyfin**: the software that serves our library to your apps. "Odyssey" is
  the name/branding of our Jellyfin web page.
- **Dine in**: the landing page's name for "request it, then watch from our
  library".
- **Fast food**: the landing page's name for "watch now from third-party
  sites".
- **Seer**: the request portal where you ask for titles to be added to the
  library.
- **Direct play**: your device plays the file as-is, no conversion. Fast and
  reliable.
- **Transcoding**: the server converting video on the fly. Switched off for
  our users on purpose; see section 2.3.
- **Remux**: repackaging the file into a different container without
  re-encoding the video. Cheap, still allowed.
- **1080p H.264 SDR MP4 + SRT**: our standard playback format: Full HD,
  widely compatible video, standard colors, MP4 container, external
  subtitle files.
- **Quick Connect**: sign-in for apps: the app shows a code, you approve it
  in a browser that is already logged in. No password needed.
- **SSO**: single sign-on via Keystone, the same login you use for chat.
- **TMDB**: the movie database the fast-food page uses for titles, posters,
  and descriptions.
- **vidsrc / vixsrc**: the third-party streaming sites behind fast food.
  vidsrc is embedded in the page; vixsrc opens in a new tab and is only for
  switching audio language.
- **Embed / iframe**: a web page shown inside another page. The fast-food
  player is an embedded third-party page.
- **Source / mirror**: an alternative copy of the same third-party stream;
  switch if one is slow or broken.
- **Continue watching / My List**: your resume points and saved titles in
  the fast-food page (stored in your browser).
- **Add to Home Screen (PWA)**: makes the fast-food page open like an app
  icon on your phone.
- **POP (Sydney)**: our second server in Australia that Australian viewers
  are routed to automatically for faster playback.
