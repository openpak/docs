# Privacy, usage and support disclosures

This page summarises what data OpenPak actually handles, who processes it, how deletion and
retention work, how crash/diagnostic uploads behave, and what you can (and cannot) expect from
moderation, parental controls and support during **public alpha**.

The authoritative legal texts on the service itself are the
[Privacy policy](https://openpak.org/privacy) and the [Terms](https://openpak.org/terms).

## Operator and contact

OpenPak is an independent, community-run replacement online network operated by **the OpenPak
project**, reachable at [contact@openpak.org](mailto:contact@openpak.org).

- **Not affiliated:** OpenPak is not affiliated with, endorsed by or sponsored by Nintendo,
  Microsoft or Sony. All trademarks belong to their owners.
- **Free software, no paid advantage:** OpenPak is free to use. Donations, if ever offered, are
  voluntary and change nothing about play; no paid tier or priority access exists or is planned.
- **Supplied content:** OpenPak never distributes games, firmware, keys or copyrighted console
  data. You must own the consoles you connect and the games you play, and dump any files an
  emulator needs from your own hardware.
- **Copyright or takedown notices:** use [openpak.org/legal#takedown](https://openpak.org/legal#takedown)
  or write to [contact@openpak.org](mailto:contact@openpak.org).

## Alpha instability and support policy

- **Public alpha, "as is":** Features are incomplete, things will break, services may go down
  without notice, and accounts, friend lists, console links and cloud saves may be reset or lost.
  Always keep your own local backups of save files you care about.
- **Best-effort volunteer support:** OpenPak is run by volunteers with **no staffed support
  window, no on-call rotation and no promised response time or uptime SLA**.
- **Where to get help:**
  - Outages: [status.openpak.org](https://status.openpak.org)
  - Pre-login troubleshooting, downloads and recovery: [Start here](start-here.md) and
    [Troubleshooting](troubleshooting.md)
  - Account help, player reports and suspension appeals (signed in):
    [openpak.org/help](https://openpak.org/help)
  - Public software bugs and game reports (no OpenPak login required): repository Issues under
    [github.com/openpak](https://github.com/openpak) (see [Reporting bugs](../contributors/reporting.md))
  - Community chat: [OpenPak Discord](https://discord.gg/dmztkueT5u)
  - Account lockouts, data requests or Code of Conduct reports:
    [contact@openpak.org](mailto:contact@openpak.org)
  - Security vulnerabilities (private only): [SECURITY.md](https://github.com/openpak/.github/blob/main/SECURITY.md)

## What OpenPak collects and why

OpenPak collects only what is needed to run the network and diagnose failures. It uses **no
analytics, advertising or tracking**, and never sells or shares personal data for marketing.

- **Account registration:** email address (sign-in, confirmation, password reset, email change),
  password (stored securely hashed so OpenPak cannot read it), permanent handle,
  optional display name, plus country and date of birth (required by console linking flows and
  used to enforce the minimum age of **16**).
- **Security and sessions:** if you enable two-step sign-in, an encrypted authenticator secret and
  hashed recovery codes; active browser/app/device session records so you can inspect and revoke
  them (without storing IP addresses or browser fingerprints alongside sessions).
- **Profile and social:** avatar picture, bio, motto, linked console/emulator user IDs and derived
  friend codes, friend requests, friends, blocks, game invitations and friends-only chat messages.
  Your handle, display name, avatar and presence are visible to other players.
- **Presence and play history:** online status, current game and console/emulator, and play
  session start/end timestamps (used for friend presence, player counts and compatibility tracking).
- **Cloud saves:** uploaded save files, sizes, checksums and source device (newest two versions
  plus pinned saves within your 25 MB OpenPak allowance). If you connect a personal cloud drive
  (Google Drive, Dropbox, Nextcloud, OneDrive, or pCloud), OpenPak stores an encrypted credential
  (or app password), encrypts save files before writing them to your drive, and
  removes migrated copies from OpenPak's servers once verified.
- **Parental controls:** if you pair a console, the settings and device records exchanged with
  OpenPak (see limits below).
- **Help requests and moderation:** support tickets and attachments you submit (up to 10 MB per
  attachment), moderation reports filed by or about your account, and suspension records with
  their reason.
- **Companion Home:** the phone keeps a limited offline copy of your display name,
  handle, friend names, game names and recent play in device secure storage.
  Sign out to remove it. Only copies from the past seven days are displayed.
- **App notifications:** if you allow notifications in the companion app, a device push token.
- **Votes and compatibility reports:** title requests, votes and compatibility submissions on
  `openpak.org/titles`.
- **Network data and peer-to-peer IPs:** every connection carries your IP address. The website
  keeps IP addresses only in memory for rate limiting (up to about an hour) and omits IP addresses
  and emails from web logs. Game servers need your IP address to matchmake, and in direct
  peer-to-peer games **other players in your session can see your IP address**, just as on the
  original console networks.

## Diagnostic and crash report uploads

Crash and failure reports from OpenPak Switch Patcher, Harbor and the companion app are
**opt-in** — clients ask before uploading (**Send** / **Don't send** / **Always** / **Never**,
changeable in settings):

- **What a report contains:** software version, OS or console firmware version, game ID (if
  applicable), error code/message, device ID and any attached log. A report is tied to your
  account only if you were signed in.
- **What never belongs in a report:** passwords, session cookies, auth tokens, `prod.keys`,
  `PRODINFO`, firmware, game files or raw unredacted captures. Review and redact logs before
  attaching them to a ticket or GitHub issue.

## Infrastructure and third-party processors

| Provider / party | Role and data seen |
| --- | --- |
| **Cloudflare** | DNS, web proxy and bot protection for `openpak.org`; sees web traffic and IP addresses. Turnstile (human check), when enabled, runs only on signup and password-reset forms. |
| **Oracle Cloud** | Hosts servers holding account and network data. |
| **Zoho Mail** | Delivers email confirmation, password-reset and email-change messages (receives email address and message). |
| **Google Firebase Cloud Messaging** | Delivers companion-app notifications (push token and short notification text) only if you opt in. |
| **GitHub** | Serves public releases and downloads under GitHub's own terms and privacy statement. |
| **Your external save storage** | Google Drive, Dropbox, Nextcloud, OneDrive, or pCloud receives your encrypted saves only if you connect it. |
| **Regional federation node operators** | When approved and active, relay game rooms and see player IP addresses and game traffic for those rooms only — never account data. *Public volunteer node hosting stays closed during public alpha until onboarding drills pass.* |
| **Other players** | See your handle, display name, avatar, presence and — in direct P2P games — your IP address. |

Some providers operate outside the European Economic Area; transfers rely on provider standard
contractual clauses or adequacy decisions.

## Essential cookies

`openpak.org` sets essential cookies only — there are no analytics or advertising cookies:

- `opak_session`: keeps you signed in (up to 30 days; cleared on sign-out).
- `lang`: remembers your chosen interface language (1 year; set only when you pick a language).

## Parental controls and moderation limits

- **Switch parental controls** let you [pair a Switch, manage its PIN and review play time](app.md#switch-parental-controls).
  The console applies the settings it last received. An alarm lets play continue.
  Choose **Suspend software** if you want play to pause at the limit, then confirm
  the change on the Switch. These controls do not restrict Discord or OpenPak
  Community chat. The minimum age for an OpenPak account is **16**.
- **Discord Suggestions forum:** Staff receive public post titles, links, vote totals and status changes. The suggestions queue does not store a list of voters.
- **Discord Bugs forum:** Posts are public. Pakka sends the post title, Discord user ID and a link to the post to the staff queue. Use [private support](https://openpak.org/help) for personal information.
- **Discord chat:** See [warnings, timeouts and appeals](chat-rules.md). Pakka screens message text, edits and attachment filenames across Discord server channels and threads in any language, may automatically delete confirmed piracy or high-severity posts, and may issue automatic warnings, timeouts or piracy server bans (affecting Discord only). Staff alerts, moderation review channels and private ticket threads are screened for human review only. For support in **#help**, **#ayuda**, **#ajuda** and **#bugs**, Pakka may send your question, recent channel context and screenshots to a support model to help diagnose the problem. A matching guide can answer a known question directly. Server moderation does not screen private DMs or listen to voice calls. Open new tickets in the Community app or on the website. For an active ticket originally opened on Discord, a private reply starting with its ticket number can still include a file. Leave passwords, login codes, and personal details out of screenshots.
- **Reporting players and appealing bans:** There is no separate in-game report button and no
  separate appeal form. Use [openpak.org/help](https://openpak.org/help) (signed in) or
  [contact@openpak.org](mailto:contact@openpak.org) to report abuse or appeal a suspension. Every
  moderation action is logged with its reason in an operator audit trail.
- **Blocks:** Blocking a user is directional and immediate. Blocked users cannot send friend
  requests, chat messages or invitations, disappear from friend lists, and are evicted from active
  voice rooms on the next heartbeat.
- **Bans:** A banned account is refused login across every console and emulator, active sessions
  drop within a minute, and presence/tokens are revoked.
- **Private files** are stored with the message. The service re-encodes images and keeps text files as sent. Downloads require current messaging access and, in groups, membership when the message was sent and continuous access since joining. A block stops new downloads. The message and filename may remain in DM history. Deleting the message clears the stored file. Copies already saved by recipients remain on their devices.
- **Private groups** store the title, invitations, membership, join point, read position, mute choice and messages. An invitation shows the title and inviter. After acceptance, participants can see who joined and read messages sent since they joined. Group messages can include a reply reference, a shared pin and emoji reactions. The service stores who reacted and returns totals plus your own choices. Deleting a message clears its text and reactions and keeps a marker to prevent duplicate delivery. The owner can see outstanding invitations, remove a participant or transfer ownership to a joined member. Leaving or being removed deletes your group posts and membership. Closing a group removes its entire history. Account deletion removes groups you own and your contributions to other groups. Copies saved by other people may remain.
- **Direct message changes** replace the stored text. Deleting a text clears its body and both reactions. A marker with the message ID, participants, time and retry information remains to prevent duplicate delivery. Quoted excerpts are separate messages.
- **Typing indicators** show a friend when you are typing in a direct message. The app sends a temporary signal with your account ID and no draft text. Invisible suppresses delivery.
- **Screen sharing** starts local capture for a private preview. Only **Start sharing** makes the picture available to current and future room members. Window titles and source IDs stay on your computer, but anything visible in the captured area, including notifications, can appear in the video. Check the preview and hide sensitive content first. Muting the microphone does not stop screen sharing.
- **Camera sharing** starts only after you confirm. On desktop, selecting a camera opens a local preview. Only **Share camera** makes video available to others. On a phone, switching cameras while live immediately changes what viewers see. Current and future room members can request a live stream. The app uses a separate live video connection per viewer and sends no camera footage to the chat history. Other participants can record what they see. The camera stays active while you navigate within the app. Use the red camera button to stop sharing before moving to a private space.
- **Conversation calls** are unlisted and require mutual messaging access for DMs or joined membership for groups. Sharing a call ID does not grant access. The service rechecks permissions periodically, so disconnection after a block or removal can take several seconds. Answering starts microphone access. Cameras and screen sharing remain off until enabled separately.
- **Incoming call alerts** use the push registration on opted-in phones. The provider receives a generic alert and call type without caller identity, group, audio or join codes. Alerts already delivered may remain visible after a call ends.
- **Mentions** store your account ID, the author’s ID, the destination, post, thread or private message references, time and read state for 30 days. The inbox fetches previews from the original conversation. Blocking either way hides the entry. Only the original conversation members can be tagged privately. Leaving a group hides those mentions. No private message text is copied into the mention index.
- **Call history** stores your account, the other account or group ID, start time, outcome and seconds spent connected with others. It contains no audio, video or room codes. Records expire after 30 days and are purged hourly. Clear your own history under **DMs → Call history**.

- **Voice devices** keeps microphone and speaker selections in memory on your computer. Changing your microphone during a call takes effect immediately. Mute first if you need to check which input you chose.
- **Push to talk** controls what other participants can hear. Joining still requests microphone access and your system may show its recording indicator while you listen. Release the key or switch windows to stop transmitting. Leave the call to release the microphone.
- **Voice chat:** Switching pages inside the app keeps the call and microphone active. Use the call strip to mute or leave. Closing the desktop window to the tray mutes the microphone. Only explicitly public rooms appear in the Community directory, with a code and participant count. Participants can see your handle when you join a public room. Invite-code rooms and game rooms are unlisted. Voice audio is peer-to-peer with no server-side audio recording and no
  moderator voice-kick tool beyond standard block and ban enforcement.

## Retention and account deletion

### While your account is active

- Sign-in sessions expire after **30 days**; email confirmation, password-reset and email-change
  links expire after **24 hours**; 2FA challenges expire after **10 minutes** (expired items are not
  yet cleared automatically).
- Cloud saves keep the newest two versions of each save plus any you pin, within your allowance.
- Active account data, friends, play history, chat messages, help requests and crash reports stay
  stored while your account exists unless you delete your account.

### OpenPak Community messages

Closing your OpenPak account also removes your access to Community. Messages
and attachments you sent can remain visible to other people. This includes
Community direct messages you sent through Companion or OpenPak Chat on Switch.
If you want specific messages removed, delete them in Community before closing
your account or contact [contact@openpak.org](mailto:contact@openpak.org) for help.
Other people may still have copies they saved.

### How to delete your account

1. Sign in and open your [OpenPak account page](https://openpak.org/account).
   In OpenPak Community on Android, **Settings → Security & login → Delete account**
   opens the account page in your browser. Check which account is signed in before continuing.
2. Choose **Delete account**, tick the confirmation, and confirm with your password (and two-step
   or recovery code, if enabled).

What happens next:

1. **When you close your account**, OpenPak signs you out and blocks new sign-ins.
   OpenPak Community checks access separately, so a connected device may take
   longer to disconnect or stop receiving notifications.
2. **30-day undo window:** For 30 days nothing is erased; signing back in with your email and
   password offers to restore the account as it was (or you can email
   [contact@openpak.org](mailto:contact@openpak.org)).
3. **After 30 days (automatic erasure):** Without anyone needing to intervene, automatic deletion
   removes data from your account, saves, older OpenPak chat, mods, website and linked console services
   (retrying hourly if any service is unreachable):
   - **Erased:** email, password hash, display name, country, date of birth, bio, motto, avatar,
     sessions, 2FA data, push tokens, console links, presence, play history, friends, requests,
     blocks, invitations (both sides), older OpenPak chat messages (both sides), cloud saves and stored
     external-storage credentials (files stored in your own cloud drive remain yours), help requests
     with attachments, linked crash reports, votes and compatibility reports.
   - **Retained without personal data:** an anonymised placeholder record holds your handle for **90 days** so
     nobody can impersonate you immediately, and existing moderation/safety audit records point
     only at that anonymised placeholder record. Mods you published remain available credited to "deleted user"
     (unpublished/rejected submissions and mod favourites are erased).
4. **Database backups:** Backups are kept for up to **14 days**; an erased account drops out of
   backups within 14 days and is never restored from them.

## Your rights and requests

You can manage your profile, revoke console links, sign out devices, disconnect external save
storage, toggle app notifications and delete your account directly from
[openpak.org/account](https://openpak.org/account). For data access/export, correction, deletion
help or privacy questions, email [contact@openpak.org](mailto:contact@openpak.org).

## Optional Discord account link

Linking connects your Discord user ID and username to your OpenPak account. In the pilot, other server members can see your Verified Player role and any console or game roles you choose. Pakka checks active links to keep roles up to date. It records which roles it added so it can remove them when you unlink. Authorized moderators reviewing a reported Discord message can see the linked account and recent moderation actions when the link predates the report. A report alone does not impose an account penalty.

Rewards keeps a hashed Discord identifier with your account to prevent repeat link bonuses. This record survives unlinking and is erased with your Rewards account data. You can [manage the link](https://openpak.org/account#devices) without losing access to online play.

## Community pilot

The optional pilot stores membership, roles, posts, room membership, reactions,
read positions, mutes and reports. Policy tests also store private warnings and appeals. Staff actions leave an audit record. Room
expiry hides the listing but does not erase the post. Channel participants can
see the author's account identifier. Staff may change a private channel's audience.

Community player cards show your handle and avatar to eligible players. If both accounts qualify for the Community pilot, the card includes up to five recently played catalogue games, networks and cumulative minutes per game. It omits real names, session times, contact information and friend codes. Removing a friend revokes the friend-only details. Blocking prevents access to the player card. Invisible hides friend activity and your identity in public lobby lists from friends. It does not hide you inside a game. The service stores your selected presence, idle flag, public role group, game visibility and expiry. Eligible Community members can see your handle, avatar, role group, availability and current game and console or emulator while you use the desktop app or a connected console. Blocked accounts and Invisible players are excluded from the list. Rich game presence is shared with **Everyone on OpenPak** by default. Opt out or change the audience (**Friends only** or **Nobody (Opt out)**) in **Preferences → Privacy & Presence** or on `/account#privacy`. Choosing **Nobody** also hides your identity in friend lobby listings when you hide your current game. Live app presence expires after 90 seconds without a refresh. OpenVerse profile cards do not look up friends by name.

Opening the channel list creates a basic membership automatically for eligible accounts. The public lobby directory excludes private rooms. The Updates feed mirrors Pakka’s own public announcements, including supported artwork. Private conversations and staff alerts stay out of this feed.

Opening a public channel or game feed signs you into OpenVerse with your linked OpenPak identity. Posts and replies you submit there are public. Local channel messages and votes are never copied into OpenVerse posts.

Channel attachments are stored with their post. Members with history access can save files. Removing a post clears the stored attachment. Copies already saved by other people remain on their devices. Pakka screens message text and attachment filenames only, not the file contents. Report harmful files using the post’s **Report** action.

Pakka sends Community post text, recent channel context (with temporary speaker labels) and attachment filenames to its moderation model for screening, including posts in private channels. A flag can lead to human review, and when automated enforcement is enabled, confirmed piracy or high-severity posts may be removed automatically and distributing or repeat piracy accounts may be restricted in Community (appealable to a different moderator). Friend messages and private assistant conversations do not enter this Community screening queue. The pilot does not mirror these posts to Discord. Assistant consent is separate from channel moderation.

Public availability depends on approved retention rules, moderation coverage and testing of account deletion.

A shared channel message stores a post reference and your optional note. The preview
requires access to the original and disappears on refresh if access is lost or
the post is removed. Everyone in the destination can read your note.
The Community **Lobbies** dashboard shows game names, occupancy and whether
a session is private. Friends who can see your game activity may see your
name in a session, including private rooms on supported games. Other members
see counts only. No passwords, join codes or full rosters are shown.
Use **Invisible** or set your game activity audience to **Nobody** to hide
your name. This does not remove your seat from the count.

Public Community lobbies show membership, host and player counts to eligible
readers of the source channel. Joining exposes your membership to those readers.

Staff can ask Pakka for a suggested reply or escalate a ticket to the engineering team.
A draft stays private until a staff member sends it. Generating one leaves your ticket open or closed as it was.
Suggested replies and initial ticket triage use
the ticket subject, player-visible discussion, attachment filenames, and player-visible image attachments (never internal staff notes or internal attachments).
Staff-confirmed escalation or follow-up to the engineering team includes the player-visible
ticket discussion and player-visible ticket attachments (images, logs, and
files) so engineering can investigate, while internal staff notes and internal
note attachments remain excluded.

### Optional Discord account link

Linking connects your Discord user ID and username to your OpenPak account. In the pilot, other server members can see your Verified Player role and any console or game roles you choose. Pakka checks active links to keep roles up to date. It records which roles it added so it can remove them when you unlink. Authorized moderators reviewing a reported Discord message can see the linked account and recent moderation actions when the link predates the report. A report alone does not impose an account penalty.

Rewards keeps a hashed Discord identifier with your account to prevent repeat link bonuses. This record survives unlinking and is erased with your Rewards account data. You can [manage the link](https://openpak.org/account#devices) without losing access to online play.

## Community pilot preferences

Following a channel stores the channel and your account together. Unfollow
to remove the preference. A game reminder stores your account, the event ID
and its expiry. Remove it from the event card or let it expire. Chat checks
the game feeds on its own schedule without sending your identity. Drafts
pending a retry stay in the current client session. Closing the session
can discard them. Account erasure removes follows and reminders.

### Microphone checks

**Test microphone** opens the microphone for up to 15 seconds before joining a call. Your device tests your microphone locally without sending audio over the internet. The check does not join a room, send audio to other users or save a recording. Select **Stop test** to end it early.

### OpenVerse drafts

Saving a draft keeps its text, destination, attachment and spoiler choice in memory in the native app. Other players cannot see it. Anyone using your active session can open your drafts. Signing out, replacing the session or quitting clears the draft list. Publishing sends the draft to OpenVerse.

### OpenVerse emoji reactions

Readers see emoji counts and their own selections. The reaction buttons do not list other players. OpenVerse stores a hashed account reference for each additional emoji so you can remove it from either client. Account erasure removes these selections on the connected service.

### OpenVerse video

A clip on a public post or reply is public, including its sound. A spoiler hides the player until revealed but anyone with the clip link can watch it. Removing the post stops playback through OpenVerse. People may already have saved copies.

OpenVerse image attachments and links are public too. Link previews use the URL itself. Opening a link takes you to the external site, which can see your visit.
