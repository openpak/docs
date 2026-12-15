# The companion app

The OpenPak app puts your account, friends, invitations and saves on your phone. It is one
codebase for Android and iOS; **Android** builds are published, iOS is not yet.

Download: [OpenPak app releases](https://github.com/openpak/app/releases/latest) (also linked
from [openpak.org/downloads](https://openpak.org/downloads)). New releases install over the
previous one.

The sign-in screen uses the same OpenPak wordmark as the website. After sign-in,
the highlighted icon in the bottom bar marks your current tab. From **Account**,
tap **Saves** in the cloud storage prompt to check your allowance and connect a drive.

## Community Alpha in v0.37

On Android, open **Friends** and tap the forum icon. For desktop, choose a Community ZIP from [OpenPak releases](https://github.com/openpak/app/releases/latest). Windows and Linux have separate x64 and ARM64 packages. The universal macOS ZIP works on Intel and Apple Silicon. Keep the extracted folder intact and start the top-level app. See [desktop release updates](friends.md#desktop-release-updates) for automatic downloads, installation and rollback.

Sign in with an active, unsupervised adult OpenPak account. Your private welcome in Updates links to setup and support. Add a friend, start a DM, join a voice room or open the calendar. The [Community guide](friends.md#community-pilot) covers permissions, reporting and ticket privacy.

## Home and offline access in v0.36

Home shows your profile, online friend count, pending invitations, recent play,
storage allowance and game catalog. Tap a row to open the corresponding screen.
Switching tabs or returning to the app refreshes the visible tab. Pull down to retry.

If a request fails, **Show list** on Home can display a saved copy of your display
name and handle, up to 100 friend names, up to 100 game names and ten recently
played titles. These copies use device secure storage. Copies older than seven
days are ignored. Signing out clears them. Presence, invitations and storage usage
always need a live connection.

## Linking and shortcuts

Under **Account**, choose the scanner beside the Wii or DS linking option.
If you have a QR code containing the plain linking code, scan it, check the
prefilled code and tap **Link**. A console that only displays text still needs
manual entry. No link is made just by scanning.

App shortcuts use `openpak://home`, `openpak://profile`, `openpak://friends`,
`openpak://invitations`, `openpak://saves`, and `openpak://titles`. Append a
catalog entry ID to the titles link to open a game, for example
`openpak://titles/29`. Sign in first if prompted. Never put passwords or
account tokens in these links.

## What it does

- **Sign in** with your OpenPak account (and its two-step code), or create one. A forgotten
  password is reset by email. When signing up, choose a permanent handle of 6–15 letters
  (A–Z or a–z) and digits (0–9), starting with a letter. You can change your display name later.
- **Friends** with presence: who is online and what they are playing. Accept or decline
  requests, and unblock people you blocked.
- **Invitations** waiting for you, with decline. Opening the inbox does not use invitations
  up, so your console still receives them.
- **Titles**: the latest news, which games have a server, who is online on each network, and a
  way to request the next game.
- **Saves**: your usage, each game's versions to restore, download or delete, and your own
  storage.
- **Chat** with friends.
- **Account**: details, avatar (a built-in one or your own photo), password, email, two-step
  sign-in, linked consoles (link a Wii or DS, unlink any), signed-in devices, and deleting the
  account.

## Connect cloud storage

Open **Saves** and scroll below your games. The available drives depend on your server.
You can connect one drive at a time. The app hides the connected drive from the list of
alternatives while keeping its details visible.

For **Nextcloud**, enter your server URL and tap **Continue**. Grant access in the browser,
return to OpenPak, then tap **Continue** again. If approval is still pending, finish in the
browser and tap **Continue** to check again. **Cancel** stops checking.

## Notifications

Push notifications require a configured app build and server. When available,
turn on **Push notifications** under **Account** and allow notifications on your
phone. Friend requests, invitations and new messages sent from the website or app
can trigger alerts. Message alerts omit the sender and message text. If the switch
is absent, check for updates inside the app. Public builds currently ship without
push delivery.

## Crash reports

If the app crashes, it saves a report on the phone (the last five) and offers to send it, on
the spot or at the next launch. Nothing is sent until you choose **Send**, or **Always send**
(which you can change on the account page).

## Your OpenVerse profile

[OpenVerse](https://verse.openpak.org/settings) uses your OpenPak avatar for your account menu, profile and posts. Change the picture in [your OpenPak account](https://openpak.org/account). The previous picture may stay visible for five minutes.

## Talking to Pakka

Pakka chat is available to adults with unsupervised accounts after they
accept the data-use notice. Google Antigravity processes messages and short
summaries of any lookups needed to answer you. Automated safety checks can
also review recent messages and flag concerns for staff. Keep passwords,
access tokens and personal details out of chat. Automatic filtering can
miss sensitive information.

Pakka uses a temporary workspace for each model call and removes it when
the call finishes. Your saved chat history is separate.

OpenPak normally keeps conversations for 30 days after the last message.
Delete a conversation to remove the saved chat sooner. Withdrawing consent
stops new chat requests and leaves existing conversations in your history.
If deletion or withdrawal fails, retry and check that the change took effect.
Deleting a chat cannot recall information already processed by Google.

## Pakka on OpenVerse

When Pakka shares a news article on OpenVerse, some emoji and symbols may
be missing from the preview. The original article in News is unchanged.

The [official Pakka profile](https://verse.openpak.org/users/2000000000) uses the jade mascot. Check the verified badge and profile link before trusting an announcement.

## Claiming rewards

If you claim several missions quickly and see a rate limit message, wait
30 seconds before trying again. Refresh Rewards and check the points history
before repeating a claim whose result you didn't receive.
