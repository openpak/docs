# The companion app

New OpenPak app builds are for **Android** and **iPhone**. The app brings
your account, friends, invitations and saves together. Existing desktop
downloads remain on the [older releases](https://github.com/openpak/app/releases).

On Android, look for the OpenPak logo to open **Companion**. If you also have
the newer test apps, **Community** has two speech bubbles and **Staff** has
a shield with a star. Themed icons may change their colors.

## Install and update

For Android, [download the signed Companion APK](https://staff.openpak.org/api/v1/mobile/app/apk).
This direct download gets new builds as they pass the Android checks. Open
Companion to check for updates. When the download finishes, tap **Install**
and confirm in Android. If Android asks for permission, allow updates from
Companion, return to the app and tap **Install** again. You can turn off
automatic downloads in **Preferences → App updates**.

If you installed an older test APK and Android reports a signature conflict,
save any local drafts and confirm your sign-in details before removing that
test build. Removing it clears local app data. If you installed through
Google Play, stay with Google Play for updates.

On iPhone, use the App Store or TestFlight for automatic updates when you
have access. An unsigned iPhone download from GitHub needs manual signing
and installation. [Earlier releases](https://github.com/openpak/app/releases)
remain available.

The sign-in screen uses the same OpenPak wordmark as the website. After sign-in,
the highlighted icon in the bottom bar marks your current tab. From **Account**,
tap **Saves** in the cloud storage prompt to check your allowance and connect a drive.

### If Companion opens to a blank screen on Android

Update Android System WebView or Chrome through your device’s app store.
Close Companion completely and reopen it. If your device no longer receives
browser updates, try a newer device.

## Getting around Companion

On Android and iPhone, Companion opens on **Home** even if you previously
chose Community. Public game chats are on [Discord](start-here.md#find-games-and-videos-on-discord).
There’s no layout switcher in the mobile app.

- **Home** shows recent games and shortcuts to Lobbies, Invitations and Events.
- **Friends** brings friend requests and game invitations together. Opening the list leaves your console invitations in place.
- **Titles** shows each game’s full cover beside its name, console and status. Tap a game to open its details.
- **Saves** lists one game per row with its latest backup date, backup count and total size. Tap a game to see its backup history.
- **Account** has your profile, privacy settings and parental controls.

Use the speech bubbles at the top for private and group messages and the
bell for mentions. Use the back arrow to leave these screens.

Under **Account**, choose **Preview profile** to check your name, avatar and
equipped items. The preview leaves out private codes, email, birthday, devices
and play activity. Use **Privacy & presence** to choose who can see your game.

Open **Account → Private details** to reveal or copy one email address or
friend code at a time. Close the section or leave the app to hide the details.
Staff keeps its own colors. If you have more than five Staff tools, the first four stay on the bottom bar. Tap **More** for the rest.

In the new Companion update, use **OpenPak Rewards** on Switch or the
[OpenPak website](https://openpak.org/account/rewards) to check your
balance, claim missions or spend points. Your existing points and items stay
on your account. You can still check achievements and recent games in Companion.

### Lobbies and achievements

Open **Home → Lobbies** to find active rooms. Choose **With friends** or
**Public spots** to narrow the list. You can also open a game under **Titles**
and tap **Lobbies** to search for that game. Join from your console.

Open **Account → Achievements** for your recorded unlocks and progress,
or tap **Achievements** on a game page. Only games that report progress
appear (including live Switch titles such as Minecraft, Minecraft Dungeons,
Minecraft Dungeons II, Minecraft Legends, Grounded, Crash Team Racing
Nitro-Fueled, and ASTRONEER as you unlock milestones online). A game may report
an unlock before its name or description is available.
On mobile, **PS3 trophies** appears inside **Achievements** when you have synced
trophies. Expand the summary to see grades and games. Use the menu above the
Friends list to switch between all friends, online, pending, invitations and blocked.

**Account → Parental controls** adds weekday schedules and
the last reported console sync time. On mobile, use your device lock to verify
your identity. Viewing or changing a PIN requires a fresh check.

Discord is optional. [Choose game chats or find help videos](start-here.md#find-games-and-videos-on-discord)
without changing your in-game friends or invitations.

## Switch parental controls

In OpenPak Community v0.49.0, open **Preferences → Parental Controls** and
confirm your OpenPak password. You can use these controls in the regular
Community layout.

1. Choose **Mint pairing code** to generate a temporary code. Enter it in the
   parental controls setup on your Switch. If the code expires, generate a new one.
2. Select your paired console. Use **View PIN** or **Set PIN** to manage its PIN.
   Keep the PIN and pairing code private.
3. Open **Restrictions**. Turn on **Daily play limit** and choose how long
   play can continue each day. You can also set a **Bedtime alarm**.
4. Choose **Show alarm** for a reminder that lets play continue, or
   **Suspend software** to pause the game when the limit is reached.
   Select **Save restrictions**.
5. Connect the Switch to the internet so it can receive the changes. Check
   the settings on the console before relying on them. If a game continues
   after a reminder, check which option you selected and let the console sync again.

**Restrictions** also includes age ratings, online communication, social posting
and VR mode. Check each restriction on the Switch after saving.

Choose **7-day activity** to see recent play time reported by that Switch.
Activity can lag while the console is offline. Switch controls do not manage
Discord or OpenPak Community chat. See [privacy and account limits](privacy.md#parental-controls-and-moderation-limits).

## Connection problems and message drafts

After sign-in, the icon at the top of each screen shows your connection.

- **Connected** (radio waves) means live updates are working.
- **Reconnecting** (circular arrows) means the app is trying to restore live updates. New messages may be delayed.
- **Offline** (crossed-out cloud) means your device reports no network connection.

If the app can’t connect when you open it, it keeps your saved sign-in and tries
again automatically. Choose **Retry now** to try sooner. If your session has
expired, sign in again.

If your conversation list can’t refresh, you can still see the last list the
app loaded. You can switch chats while a message is sending and start typing the next one.
In the current release, unsent text and attachments stay with each chat until you
sign out or close the app. They don’t sync to other devices.

## Coming in the next update

- **Chat drafts** can survive a restart on the same device if local storage is available.
  Sign out to remove saved drafts, especially on a shared device. Attachments and
  scheduled messages only stay in memory. Keep the app open and signed in until
  delivery. Sleep can delay a scheduled send.
- **Sending messages** shows progress and lets you retry individual failures. Select
  up to five files to send them separately. Swipe right on a message to reply.
- **Inbox search** starts with messages already loaded. Choose **Load all conversations**
  to include earlier private and group chats. This can use extra data and shows up
  to 60 matches. You can stop loading at any time.
- **Playing together** lets you open a friend’s game, look for open rooms and finish
  joining on your console. Choose **Alert when friends play** on a game page to get
  alerts while the app is running. Enable notifications in Preferences first.
  **Plan a session** lets you save a one-hour calendar event or draft an invitation
  where you can post. Review the invitation before posting it publicly.
- **Calls** let you test your speakers and microphone, adjust noise reduction and
  check connection quality. If a call reconnects, turn your camera or screen sharing
  back on when you’re ready. Both callers need the update for video sharing.
- **Preferences** include larger message text, compact spacing, higher contrast and
  reduced motion. Optional diagnostics count errors locally. You choose whether
  to copy and share the summary.
- **Android sharing** lets you share text into a chat. Pick a recipient, then review
  the draft before sending it.

## OpenPak Community

These instructions cover [earlier releases](https://github.com/openpak/app/releases) with the Community layout. The mobile app uses the five tabs described above.

- **Android:** The Google Play build requires Android 7.0 or later. The direct download supports Android 6.0 or later. Signed APK (`openpak-community-<version>-android.apk`) that updates earlier signed Android installs cleanly in place.
- **iOS:** Unsigned arm64 `.ipa` (`openpak-community-<version>-ios-unsigned.ipa`) for developer signing or sideloading, or use Safari's "Add to Home Screen" with the web app.
- **Linux (x64 and ARM64):** `.AppImage`, `.deb`, or `.tar.gz`
- **Windows (x64 and ARM64):** `.exe` installer or portable `.zip`
- **macOS (Intel x64 and Apple Silicon ARM64):** `.dmg` or `.zip`
- **Web bundle:** `openpak-community-<version>-web.tar.gz`

Key features include:

- **Video guides:** Built-in **Troubleshooting → Video guides** (`openpak://guides`) with 15 short voiced walkthroughs and burned-in captions across 10 languages, searchable by topic or Switch error code.

- **Members & Presence:** Role-grouped online and offline members (`Bot` with Pakka listed above `Admin`, `Developer`, `Moderator`, `Online`, and `Offline`, using plain usernames in lists and `@username` in dialogs and mentions), interactive profile popovers, live console and emulator presence with clickable `Game (Console/Emulator)` links, and a rich-presence visibility opt-out under **Preferences → Privacy & Presence**.
- **Channels & Unreads:** Synced game and platform channels remembered across desktop, mobile, and web, subscriber-scoped member rosters on game and platform channels, an always-on **#global** community channel plus a **+** browser to add only the language and community channels you want, a single unified **Help forum** under **Troubleshooting** (with troubleshooting tags and a language switcher instead of separate help channels), real-time chat across community, platform, and development channels (supporting replies, attachments, animated GIFs up to 4 MiB, emojis, and stickers), live Pakka announcements in **Updates**, OpenVerse-backed **Games** channels with **inline expandable reply threads** and an inline reply composer beneath each post, real-time unread tracking across OpenVerse and chat channels plus DMs, exact unread message count badges (`1`–`99+`) with clear active highlights (including aggregate unread badges on collapsed sidebar section headers), an `@` autocomplete picker (tagging `@openpakid` handles for everyone, plus broadcast tags for staff), clickable mention pills, and live mention alert banners and inbox badges (see [Community mentions](friends.md#community-mentions)).
- **Stickers, GIFs & Media Picker:** A unified **Emoji · GIFs · Stickers** picker in chat channels, DMs, private groups, and OpenVerse game channels (including inline replies). Includes the free built-in **Pakka** sticker pack (12 stickers), your owned **Rewards** collectibles and shop stickers, and privacy-preserving GIF search routed through OpenPak so third-party GIF services never see your IP address. Direct `.gif` uploads and clipboard pastes are supported up to 4 MiB in chat, DMs, and groups (8 MiB in OpenVerse).
- **Lobbies & Games:** Clean, neutral lobby cards with a compact active-network filter bar, seat-occupancy bars, inline OpenVerse links, and emulator labels, detailed game progress cards with completion rings and feature checklists (game channels start with a compact, expandable details bar showing the logo, status badges, online count, and completion ring, expanding to reveal the progress bar and feature checklist), live and upcoming game event banners inside matching game channels (with tournament room codes and reminders), collapsible sidebar sections, and duplicate-free game/channel pickers.
- **Desktop & Rail layout:** A slim top bar sits across the whole window with the OpenPak button, a centered **Jump to…** (`Ctrl+K` / `⌘K`) quick switcher, and your **Mentions** inbox (`@`). A vertical rail on the far left gives one-click access to OpenPak, **DMs** (with live unread count, no longer duplicated in the channel list), any games or consoles you **pin** to the rail, and a `+` button to pin shortcuts—matching the mobile layout. Pinning a game or console moves it from the sidebar list onto the rail so it never appears twice; unpinning moves it back. You can collapse the channel sidebar whenever you want more reading room; your profile avatar stays pinned at the bottom of the rail.
- **Link cards in messages:** Links shared in announcements and chat show clean preview cards with icons or game artwork. OpenPak links (like Rewards, supported games, Saves, Friends, Events, Status, and Splatfest) open directly inside the app.
- **Rewards & Customization:** A categorized visual Rewards shop with top-level categories (including each supported game as its own category), subcategories inside (icon packs, 4 theme collections — **OpenPak Palettes**, **Game Palettes**, **Console Eras**, and **Mood & Atmosphere** — game item slots, themed sets, rarity chips, and pagination), and a pinned filter bar that stays visible while you scroll, search, or filter by what you can afford; a unified theme dropdown in the sidebar footer and **Preferences → Appearance** combining **Default (OpenPak)** with every purchased Rewards shop theme (synced immediately upon purchase) alongside Dark/Light mode, immediate badge equip sync, and a combined avatar picker for standard avatars and purchased shop profile icons.
- **Languages:** Choose your preferred interface language under **Preferences → Appearance & Notifications** (or follow your system language) across all 11 supported languages: English, Deutsch, Español, Français, Italiano, Português, Русский, 日本語, 한국어, Polski, and Nederlands.
- **Cloud Saves & Support:** Streamlined provider controls including pCloud and Nextcloud, masked Google Drive connection status (hiding the connected account email), private Support Tickets, and expanded multilingual chat and help channels.

The app checks for updates automatically on desktop, Android, iOS, and web and shows an in-app banner when a new version is ready (you can also check manually under **Preferences → App updates**):

- **Linux, macOS & Windows:** downloads and verifies updates automatically in the background, then restarts to apply them (or opens the verified installer on Windows and system packages).
- **Android:** Google Play handles updates for store installs. The direct download verifies the matching release APK in the background and launches the Android installer so you can update in place without losing your sign-in.
- **iOS:** notifies you when a new version is out and opens the `.ipa` download so you can install it via AltStore, SideStore, or Sideloadly.
- **Web:** detects when a newer version is live and offers a one-click **Reload to update** banner.

See [desktop release updates](friends.md#desktop-release-updates) for more details.

Sign in with an active, unsupervised adult OpenPak account. Add a friend, start a DM, join a voice room, open native OpenVerse communities, manage cloud saves and rewards, or check the calendar and live lobbies. The [Community guide](friends.md#community-pilot) covers permissions, reporting and ticket privacy.

### Video guides and Help forum

- **Video guides:** Open **Troubleshooting → Video guides** (or open `openpak://guides`) to browse 15 short voiced walkthroughs with burned-in captions covering Switch Patcher setup, safe firmware updates, common error codes (`2123-0011`, `2321-4992`, `2618-0201`, `2810-1224`, `2124-3001`), OpenPak Rewards, and bug reporting. Guides are searchable by topic or error code and available in 10 languages (`en`, `es`, `pt`, `de`, `fr`, `it`, `ja`, `ko`, `pl`, `nl`).
- **Development:** Everyone in Community can join the discussion in **#development**. Members with the developer role who can read the channel’s history also get a **Logs** shortcut for service summaries. The shortcut does not reveal private conversations.
- **Player support** — Keep using **Support Tickets** in the app to ask for help and read replies.
- **Staff access** — Staff members can open [OpenPak Staff](https://staff.openpak.org/) from **Account** in Companion. Players only need Companion. Sign in separately with two-step verification. Unlock a returning session and confirm sensitive changes with your fingerprint, face or device passcode.
    - **Linux desktop test** — If you have the Staff test package, open **OpenPak Staff** from your applications menu. Look for the gold shield and white star. Enter your email, password and authenticator code. Your role determines which queues you can open. Staff stays signed in while you work, even after long breaks. If your system keyring is available, Staff remembers you when you reopen the app and checks your access before showing cases. You may need to sign in again after seven days without connecting or 30 days in total. Drafts last only while the window is open. On shared PCs, sign out before closing.
    - **Home** shows recent cases, active staff and service issues. **Inbox** brings tickets and reports together, with escalations first. Swipe or tap **Actions** to review a change. For 15 seconds after assigning or closing a case, **Undo** lets you review a release or reopening.
    - **Players** shows linked platforms, moderation actions and cases you have permission to see. **More** includes the activity log and other tools available to your role.
    - In **Support**, pick a ticket, preview an image, insert a saved reply or link a Discord video. Review suggested replies before sending. The amber box is a private note. Check **Send as** before replying. Use a browser for file downloads.
    - **Switching apps in the Staff mobile test build** — Return in under three minutes to keep working without an unlock prompt. If you choose one minute in **Settings → App lock**, that shorter limit applies. After a longer break, unlock to return to the same ticket, filters and unsent reply or private note. Cancelling leaves Staff locked. Use the lock button before handing someone your phone.
    - If your phone closes Staff to free memory, unlock and reopen the ticket to find your saved draft.
    - Mobile drafts can be restored on the same device after signing back in within 24 hours. Signing out clears them. The bell opens alert preferences for each queue, escalations and quiet hours. Alerts work while Staff is open and unlocked. Background alerts require a configured build and an active session.
    - The direct Android app checks for updates after you sign in and unlock it. Older previews may need a fresh installation.
- **Help forum:** Open **Troubleshooting → Help forum** (or open `openpak://channel/help`) to browse pinned problem guides, solutions to newly reported issues, and community answers across all 11 Community languages (`en`, `es`, `pt`, `de`, `fr`, `it`, `ja`, `ko`, `pl`, `nl`, `ru`). Official Pakka entries link straight to the matching in-app Video guide (`openpak://guides/<slug>`), and deep links (`openpak://post/<help-channel>/<id>`) open a specific Help forum topic directly. On Discord, Pakka links to [help videos](start-here.md#find-games-and-videos-on-discord). For private help, choose **Account → Help & support** in Companion.
- **Waiting for your reply** — If the support team is waiting for you and you haven’t replied within 48 hours of their last message, Pakka will leave a note and close the request. Reply in the app or on the website anytime to reopen it. Requests waiting for the team stay open.

### Using the app on a phone or tablet

- **Bottom tabs:** **Home** shows your servers and channels, **Messages** your direct messages, **Notifications** your mentions and alerts, and **You** your profile, status and Preferences.
- **Top bar:** The menu button at the top left opens the full list of channels and pages from anywhere. The people icon at the top right shows who is in the channel. You can also swipe in from the left edge to open the menu, and swipe left to close it. On Android, the back button closes menus and returns you to Home.
- **Message options:** Press and hold a message to react, reply, copy, pin, edit or delete it.
- **Page tabs:** Pages without a message box, such as Friends, Lobbies, Rewards and tickets, put their sections in a bar at the bottom of the screen. Chat pages keep their tabs at the top. Searches and filters look the same on every page, and filters open as a list you can pick from.
- **Typing:** The bottom tabs hide while the keyboard is open so you can see more of the conversation. Text fields no longer zoom the page when you tap them.
- **Settings and dialogs:** Preferences open full screen, and smaller dialogs slide up from the bottom.
- **Friends list:** Message, call and view profile sit beside each friend. Remove friend and Block are in the friend's profile, under **More actions**.

### Streaming from Switch or Harbor

You can stream live gameplay from a Nintendo Switch or **Harbor** on your home Wi-Fi into a voice room so up to 4 friends can watch together — with game audio and no external streaming account required.

1. Make sure your Nintendo Switch or Harbor and the OpenPak Community app (desktop, Android, or iOS) are on the **same Wi-Fi network**.
2. Turn on streaming on your Switch (from the OpenPak streaming overlay) or in Harbor (**Emulation → Stream to Community App…**) and note the **6-digit pairing PIN**.
3. Join a **Voice** room in the OpenPak Community app and choose **Stream console**.
4. Pick your Switch or Harbor from the discovered list (or enter its local IP address if your router blocks automatic discovery) and type the 6-digit PIN.
5. Check your private preview, adjust the **Game audio for viewers** slider, and choose **Go live to room**.

Notes:

- Streams run at **720p at 30 fps** and go directly from your app to up to 4 friends in the room.
- Muting your microphone keeps game audio playing for viewers.
- On a physical Nintendo Switch, live streaming works while playing games that support the Switch’s Capture button and does not capture the HOME Menu.

### Events and Splatfest

Open **Events** from the menu to see upcoming community events. Each event has its own page with its dates and game, and the calendar has an **Event page** button for each entry. The **Splatfest** page shows the latest Splatfest for Splatoon, Splatoon 2 and Splatoon 3, with live teams, votes, wins and top players. Shortcuts: `openpak://events` and `openpak://splatfest`.

## Home and offline access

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

**Coming in the next update** — While the app is running in the background,
alerts identify the conversation, channel or game that changed. For example,
you might see **Message from Marta** with an unread count.
Open the alert to go to that chat. A summary of several chats opens Messages.

In **Preferences → Appearance & Notifications → Notification details**, choose
what can appear on your lock screen.

- **Activity type only** hides names and message text.
- **Names and activity** shows names and unread counts when available. This is the default.
- **Names and message previews** also shows a short excerpt when available.
  Spoilers stay hidden.

These choices apply to alerts from the running app. Phone push notifications
are separate.

Companion for Android can receive background alerts from both the
[direct download](https://staff.openpak.org/api/v1/mobile/app/apk) and
Google Play. You need a phone with Google Play services and the Play Store
installed. You can install Companion directly without joining the Play test.

Open **Account → Appearance & Notifications → Background push notifications**
and allow notifications when Android asks. If you previously declined, allow
notifications for Companion in Android settings, then turn the switch on
again in Companion. Turning off notifications in Android also switches off
background alerts in Companion when it next checks your permission.

Friend requests, accepted requests and invitations to play can trigger
alerts. Names may appear on your lock screen for these alerts. Message
alerts omit the sender and message text. Tap a Community message alert to
open **Messages**. Community has its own notification settings. If you use
both apps, choose where you want background alerts.

## Crash reports

If the app crashes, it saves a report on the phone (the last five) and offers to send it, on
the spot or at the next launch. Nothing is sent until you choose **Send**, or **Always send**
(which you can change on the account page).

## Your OpenVerse profile

[OpenVerse](https://verse.openpak.org/settings) uses your OpenPak avatar for your account menu, profile and posts. Change the picture in [your OpenPak account](https://openpak.org/account). The previous picture may stay visible for five minutes.

## Talking to Pakka

Pakka chat is available to adults with unsupervised accounts after they
accept the data-use notice. Our AI provider processes your message and short
summaries of any lookups needed to answer you. Automated safety checks can
also review recent messages and flag concerns for staff. Keep passwords,
access tokens and personal details out of chat. Automatic filtering can
miss sensitive information.

OpenPak normally keeps conversations for 30 days after the last message.
Delete a conversation to remove the saved chat sooner. Withdrawing consent
stops new chat requests and leaves existing conversations in your history.
If deletion or withdrawal fails, retry and check that the change took effect.
Deleting a chat cannot recall information already processed by the AI provider.

## Pakka on OpenVerse

When Pakka shares a news article on OpenVerse, some emoji and symbols may
be missing from the preview. The original article in News is unchanged.

The [official Pakka profile](https://verse.openpak.org/users/2000000000) uses the jade mascot. Check the verified badge and profile link before trusting an announcement.

## Finding items in the Rewards shop

These shop instructions cover earlier releases. For current Companion users,
open Rewards on Switch or the website.

Open **Rewards → Shop** to browse items you can buy now. **Coming Soon** lists
items that go on sale later. Items you already own appear in **My items**.

Under **Games**, look for the blue kart on the beach track to open **Crash Team
Racing Nitro-Fueled**. Each section has its own cover, from the red kart body
to the rack of racing outfits for **Skins**.

Select a section to see individual items. Some decals share a pattern, so
check the kart name before buying. Pictures marked **Illustration** show
what an item does and may look different in the game.

Open **Profile & App → Titles** to browse the illustrated profile titles.
Look for a castle for **Overworld Architect**, a lantern in a crystal cave for
**Deep Dark Explorer** or a blue flame for **Blue Fire Ace**. The pictures help
you find titles in the shop. Equipping one displays its name on your profile.

If you only see upcoming items, clear the search and turn off **Affordable only**
if it’s selected. Use **Refresh rewards** beside your points balance to reload
the shop. You can also check the [Rewards shop on the website](https://openpak.org/account/rewards?tab=shop).

## Claiming rewards

If you claim several missions quickly and see a rate limit message, wait
30 seconds before trying again. Refresh Rewards and check the points history
before repeating a claim whose result you didn't receive.
