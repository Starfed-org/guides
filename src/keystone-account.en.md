# Keystone: Your Starfed Account, Sign-In, and Security Guide

Keystone is the **front door** of Starfed. It is our single sign-on system:
one username, one password, and one authenticator code log you into chat,
media, email, and everything else. This guide explains what Keystone is,
how your username travels into the other services, how the two-step sign-in
works, how to stay safe from phishing, and how to request deletion of your
data.

No technical background is needed. Stuck? Email **info@starfed.org** or ask
in **#help:cadaxity.it** at https://matrix.to/#/#help:cadaxity.it

---

## 1. What Keystone is

- Keystone is our login system (technically a "identity provider", running
  Keycloak). Its login page is **https://keystone.starfed.org/** and it is
  the **only** page where you ever type your Starfed password.
- Your account lives in a "realm" called **starfed** (think of a realm as
  our organization's directory).
- There is **no public sign-up**. Accounts are created by staff. When your
  account is created, you receive an email from **keystone@starfed.org**
  with a link to set your first password; that link expires after 24 hours.
- You can log in with either your **username** or your **email address**.

### 1.1 The golden rule of addresses

**The only legitimate login page is https://keystone.starfed.org/**. Always
check the address bar before typing your password. Every Starfed service
(chat, media, email, the watch portal) will redirect you to that exact
address automatically; if a page asks for your password anywhere else, it is
fake. Close it and tell us in the help room.

---

## 2. Your username follows you into every service

One of the conveniences of Keystone is that your username is the same
everywhere. Here is exactly where it appears:

| Service | Address | Your identity there |
|---|---|---|
| Keystone (the login itself) | https://keystone.starfed.org/ | Your username, password, authenticator |
| Chat (Matrix) | https://chat.cadaxity.it | `@<username>:cadaxity.it`, created automatically on your first Keystone login. Your display name comes from your Keystone name. |
| Media library (Jellyfin / Odyssey) | https://jellyfin.sardiniangale.org/ | A Jellyfin user with the same username |
| Requests (Seer) | https://seer.sardiniangale.org/ | Signs in through your Jellyfin account |
| Watch now (fast food) | https://watch.sardiniangale.org/fast/ | Your Keystone email identifies your saved list |
| Email (webmail / mailbox reader) | https://webmail.starfed.org/ and https://mailbox.starfed.org/ | Signs in with Keystone; your mailbox address is separate (see below) |
| Code repository (git) | https://git.dyno.cx/ | Signs in with Keystone |

What this means in practice:

- If your Keystone username is `exampleuser`, your chat address is
  `@exampleuser:cadaxity.it` and your Jellyfin username is `exampleuser`.
- Your **email address** in Keystone is used for password-reset and
  notification emails. It is not the same as your username.
- **Your username cannot be changed.** It is permanent: it is tied to your
  chat address and to your accounts on every service. If you really need a
  different username, email info@starfed.org and we will help you from there.
- When you log in to a service, Keystone shares only what that service needs:
  usually your username, display name, and email address. Services never see
  your password or your authenticator codes.

---

## 3. Signing in: password plus one-time code (two steps)

Every sign-in has two steps:

1. **Something you know**: your username (or email) and password.
2. **Something you have**: a one-time code (OTP) from your authenticator
   app, or a passkey.

### 3.1 Setting up for the first time

1. Go to https://keystone.starfed.org/ and log in with the temporary setup
   from the account-creation email (or your current password).
2. Keystone will ask you to **set up an authenticator** (this is mandatory).
   Open any authenticator app on your phone and scan the QR code, or type
   the setup key manually. Any standard authenticator app works, for example:
   Google Authenticator, Microsoft Authenticator, Aegis, 2FAS, Ente Auth,
   Bitwarden, or any other TOTP app.
3. Enter the 6-digit code the app shows you, to confirm it is set up.
4. Optionally, Keystone also offers a **passkey** (WebAuthn): Face ID,
   Touch ID, Windows Hello, or a hardware security key such as a YubiKey.
   A passkey can be added as an additional sign-in method; it does not
   replace the authenticator app.
5. Keystone will also ask you to verify your email address (a code is sent
   to it).

### 3.2 Everyday sign-in

1. Open any Starfed service, or https://keystone.starfed.org/ directly.
2. Enter username (or email) and password.
3. Enter the current 6-digit code from your authenticator app.
4. You are signed in, and the service you started from resumes.

### 3.3 About those codes (OTP)

- The code changes every **30 seconds** and works only **once**.
- The code proves "something you have" (your phone). That is why a stolen
  password alone is not enough to get into your account.
- **NEVER share your password or any one-time code with anyone.** Not with
  staff, not with "support", not in chat, not by email, not on a phone
  call. Starfed staff will **never** ask you for your password or a code.
- If someone messages you asking for a code "to fix your account", that
  is an attack. Do not reply with any code; report the message (see
  section 6).

### 3.4 If you lose your phone or authenticator

Email **info@starfed.org** from your account email address. We will verify
your identity and reset the authenticator so you can set up a new one. Do
not create a new account; we will recover the existing one.

### 3.5 Lost your email or password - or think your account was stolen?

If you can no longer access the email address on your account, or you believe
someone else has gotten into your account:

1. Email **info@starfed.org** (from any email address you currently have) or
   ask in **#help:cadaxity.it**, and say clearly: "I lost access to my
   account" or "I think my account has been stolen".
2. **We suspend the account immediately.** While we verify who the real
   owner is, the account stays suspended and nobody can sign in with it.
3. To verify you, we will ask for things only the real owner would know or
   have (for example details about your account, your devices, or a call with
   a contact we know). Never send passwords or one-time codes.
4. Once you are verified, we help you set a new password, a new email address
   if needed, and a fresh authenticator - and the account is reactivated.

If you only forgot your password and still have access to your email, use the
normal "Forgot password?" flow in section 4.2 instead.

---

## 4. Passwords and password reset emails

### 4.1 Password rules

Your password must be at least **12 characters** and must not contain your
username or your email address. Use a passphrase or a password manager.

### 4.2 Resetting a forgotten password

- On the Keystone login page, use the **"Forgot password?"** link and enter
  your username or email.
- The reset email is sent **only from keystone@starfed.org** (display name
  "Keystone"). That is the **only** address a genuine reset email ever
  comes from.
- If you receive a password-reset email from **any other address**, it is
  a phishing attempt. Do not click any links in it, do not enter anything,
  and forward it to info@starfed.org or just delete it.
- The reset link is time-limited. If it expires, request a new one.

### 4.3 The same rule for official accounts

- Official Starfed staff contact you only from **@starfed.org** addresses
  (for example info@starfed.org, or a staff member's own @starfed.org
  mailbox). In chat, the server admins are the ones listed in the chat
  guide: `@sardiniangale:cadaxity.it`, `@ludosir:cadaxity.it`, and
  `@dynobytes:cadaxity.it`.
- If an account or email that is **not** from @starfed.org (and not one of
  the listed chat admins) claims to be staff, asks for your password, your
  one-time code, or your chat access token, it is fake. Never share your
  password, your OTP codes, or your chat access token with anyone.

---

## 5. Managing your account: the account console

At https://keystone.starfed.org/ , after signing in, open **Account**
(top right) to manage:

- **Personal info**: your name and email address.
- **Password**: change your password any time.
- **Authenticator / security keys**: re-add or remove your authenticator
  app or passkey (you will be asked for a fresh code to confirm).
- **Sessions / devices**: see every place you are currently signed in
  (browser, phone, apps) with approximate location and time. You can
  **sign out** individual sessions or **all sessions** at once. Do this
  immediately if you see a session you do not recognize, then change your
  password and email info@starfed.org.
- **Connected accounts / applications**: the services that can use
  your Keystone login.

### 5.1 How long you stay signed in

Keystone keeps you signed in for convenience: an active session lasts up
to **30 days**, and idle sessions time out after **7 days**. Some services
add their own limits on top (for example, the watch portal asks you to sign
in again every 30 days). Signing out everywhere is always possible from the
account console.

---

## 6. Staying safe: phishing and impersonation checklist

- Type your password **only** at https://keystone.starfed.org/ . Check the
  address bar every time.
- Password-reset and account emails come **only** from
  **keystone@starfed.org**.
- Official staff are **@starfed.org** addresses and, in chat, the three
  listed admins. Everyone else is not staff, no matter what they claim.
- **Never** share your password, your one-time codes, or your chat access
  token, with anyone, for any reason. Staff will never ask for them.
- If a page, email, or message pressures you ("urgent", "your account will
  be deleted", "verify now"), it is almost certainly fake. Stop and ask in
  #help:cadaxity.it before doing anything.
- If you think you entered your password or a code on a fake page: change
  your password immediately at keystone.starfed.org, sign out all sessions
  in the account console, and email info@starfed.org. Fast reporting limits
  the damage.

---

## 7. Your data and privacy (GDPR)

### 7.1 What we store about you

Your Keystone account holds: your username, email address, display name,
your password (stored only as a secure hash), your authenticator/passkey
registration, and sign-in events.
Identity data is backed up nightly (02:17 UTC) into encrypted storage.

### 7.2 What services see

When you sign in to a service, Keystone tells that service your username,
display name, and email address. Your password and authenticator secrets are
never shared with any service.

### 7.3 Deleting your account and data (right to erasure)

To request deletion of your account and associated data (GDPR right to
erasure), email **info@starfed.org** from the email address on your account,
stating that you want your account deleted. What then happens:

1. We verify the request comes from your account email.
2. Your Keystone login is disabled and then deleted, which revokes all
   sessions and stops access to every connected service: chat, media
   (Jellyfin/Seer/watch), and email.
3. Associated accounts are deactivated or removed: your chat account
   (`@username:cadaxity.it`) is deactivated, your media user is removed,
   your mailbox is handled per mail policy.
4. Backups are kept only up to their retention window (for example, chat
   backups are kept 14 days) and are then overwritten; after that no copy
   remains on our systems.

Two honest limits: (a) anything you sent to **other servers** (federated
chat rooms, IRC channels, public rooms) was copied there at the time and
is outside our control; we cannot delete other people's copies; (b) during
the retention window, backup copies may still exist until they expire.

You can also ask for a copy of your data (right of access) or to correct it
(right to rectification) via the same email. You can correct your own name
and email yourself in the account console.

---

## 8. Which services use Keystone

| Service | What you use it for |
|---|---|
| Chat (Matrix / Element) | Creates `@<username>:cadaxity.it` on first login |
| Media library (Jellyfin) | SSO button on the web; Quick Connect on apps |
| Requests (Seer) | Signs in via your Jellyfin account |
| Watch now (/fast/) | Keystone sign-in, 30-day session |
| Email webmail + mailbox reader | Keystone sign-in, TOTP enforced |
| Code repository (git.dyno.cx) | Keystone sign-in |

---

## 9. Getting help

- Chat room: **#help:cadaxity.it**, open at
  https://matrix.to/#/#help:cadaxity.it
- Email: **info@starfed.org**
- Service status: https://status.starfed.org/

Tell us your username (not your password, never your code) and what you
were doing when the problem happened.

---

## 10. Quick reference

| Task | Where / how |
|---|---|
| Sign in | https://keystone.starfed.org/ (username or email + password + 6-digit code) |
| Manage account, password, sessions, authenticators | Sign in, then Account (top right) at keystone.starfed.org |
| Forgot password | "Forgot password?" on the login page; email arrives only from keystone@starfed.org |
| Set up authenticator | First login forces it; any TOTP app works (QR code or setup key) |
| Add a passkey | Account console, security keys (Face ID / Touch ID / Windows Hello / YubiKey) |
| Sign out everywhere | Account console -> sessions -> sign out all |
| Lost your phone | Email info@starfed.org from your account email |
| Lost email access / account stolen | Email info@starfed.org - the account is suspended until we verify the real owner |
| Request data deletion (GDPR) | Email info@starfed.org from your account email |
| Report phishing / suspicious messages | info@starfed.org or #help:cadaxity.it |
| Status page | https://status.starfed.org/ |

---

## 11. Glossary (plain language)

- **Keystone**: our single sign-on system; the only place your Starfed
  password is entered.
- **Realm**: the "starfed" directory inside Keystone that holds all our
  accounts.
- **SSO (single sign-on)**: logging in once at Keystone and being signed
  in to all connected services.
- **OIDC (OpenID Connect)**: the standard that lets services verify your
  Keystone login without ever seeing your password.
- **Password hash**: a scrambled, one-way version of your password. We can
  verify your password from it but cannot recover the password itself.
- **TOTP / authenticator app**: an app that generates a new 6-digit code
  every 30 seconds. Mandatory on your account.
- **OTP (one-time code)**: those 6-digit codes. Single use, expire fast,
  never share them.
- **Passkey / WebAuthn**: a modern sign-in using your device's biometrics or
  a hardware key (YubiKey). Optional extra on your account.
- **Session**: a signed-in state on a device. Keystone sessions last up to
  30 days (idle timeout 7 days); some services add shorter limits.
- **Required action**: something Keystone makes you do at next login,
  like setting up the authenticator or verifying your email.
- **GDPR / right to erasure**: your right to have your personal data
  deleted; request it by emailing info@starfed.org from your account email.
- **Phishing**: fake pages or messages that try to trick you into giving
  away your password or codes.
