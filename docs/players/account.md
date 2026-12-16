# Your account

One OpenPak account covers every console and emulator you link to it.

## Create an account

1. Go to [openpak.org/register](https://openpak.org/register).
2. Enter an email address you control, a password, and your handle. **The handle is
   permanent**; your display name can be changed later.
3. Confirm your email address with the link OpenPak sends you. Links expire after 24 hours;
   you can ask for a new one from your account page.
4. Sign in at [openpak.org/login](https://openpak.org/login).
5. *(Recommended)* Connect your own cloud drive (**Google Drive**, **Dropbox**, **Nextcloud**, and
   more) on [openpak.org/account/saves](https://openpak.org/account/saves) for cloud saves —
   without a connected drive, cloud saves are capped at the 25 MB OpenPak allowance. See
   [cloud saves](cloud-saves.md).

You must be at least 16. Consoles ask for a country and a date of birth when they link; the
date of birth is how the minimum age is checked.

If the sign-in form offers a handle, you can enter your permanent OpenPak handle
with or without `@`, or use your email address. Your display name is separate.
Use your email address to restore a closed account.

If you forget your password, use **Forgot password** on the sign-in page and follow the
emailed link.

## Sign in to OpenPak Community

Open [OpenPak Community](https://community.openpak.org) in a browser or add
`https://community.openpak.org` in the [Sharkord desktop app](https://github.com/Sharkord/sharkord-desktop/releases).
The hosted pilot now uses Sharkord. If you have an older Fluxer connection,
open the address in Sharkord instead. Fluxer conversations, roles and friend
lists have not been transferred.

1. Choose OpenPak sign-in if it doesn't start automatically.
2. Check that the sign-in page is on **openpak.org** before entering your
   OpenPak credentials and two-step code.
3. Check that the destination is **community.openpak.org** and select
   **Continue to Sharkord**. The first successful sign-in creates a Community
   profile for eligible accounts. OpenPak shares your handle and a unique
   identifier. Your password and email stay with OpenPak.

You can chat in **general**, choose a language channel or open **help**,
**ayuda** or **ajuda**. These are shared channels. Keep personal details,
account codes and private logs out of messages. **bugs** is public too.

### Calendar, Lobbies and OpenVerse

Look in the sidebar. The server supplies these pages automatically. If they
are missing, reload the server in Sharkord.

**Connect your account.** The plugin needs separate permission to access
your OpenPak data. Select **Connect** on a page, follow the OpenPak link and
enter the code from your own screen within five minutes. Review the request
and select **Allow access**. Never share a code or enter one sent in chat.
Return to Sharkord and wait a few seconds for the page to update.

- **Calendar** shows scheduled events in your local time. Choose a day, then
  an event for its details. Filter by game or select **Today** to return.
- **OpenPak Lobbies** shows reported game rooms and player-organized groups.
  Joining a group does not connect your console to a match. A game can have
  players online without reporting an active room.
- **OpenVerse** lets you find communities by title or console. Check which
  game is selected before publishing a public post.

Select **Disconnect** to remove the plugin connection. You can also revoke
links on the [connection page](https://openpak.org/account/community/connect).
The connection expires after eight hours at most and may end earlier if your
OpenPak session ends or the service restarts. On a shared computer, sign out
of both Sharkord and OpenPak.

## Turn on two-step sign-in (recommended)

On your [account page](https://openpak.org/account), turn on two-factor sign-in. Add the key to
an authenticator app, type the code it shows, and store the recovery codes somewhere safe.
From then on, signing in asks for a code from the app, or one of the recovery codes.

!!! note
    The Harbor emulator's first-run account page cannot finish a two-factor sign-in yet.
    Choose **Later** there and link the user from the emulated console's settings instead,
    which does support it. The Switch console link supports two-factor sign-in.

## Link a console or emulator

Linking attaches a console user (or an emulator profile) to your account and gives it a friend
code. How you link depends on the platform:

| Platform | How it links |
| --- | --- |
| Switch (console) | From the console's own account screens. See below. |
| Harbor (Switch emulator) | The first-run setup has an OpenPak account page: **Sign in**, **Create account** or **Later**. You can also link from the emulated console's settings, as on a real Switch. |
| Wii U | With the OpenPak Wii U Patcher installed, the console's own Nintendo Network ID screens talk to OpenPak. Link an existing ID with your OpenPak password. See below. |
| 3DS | Sign in from the OpenPak 3DS Patcher app (see the [3DS setup](setup/3ds.md)). Not yet verified on hardware. |
| Wii and DS | These consoles have no login of their own and play online only once linked. Connect in any game: it is refused and shows a code (Mario Kart Wii: an 8-character code; other games: an error code from 24000 to 29999). Enter it at [openpak.org/link](https://openpak.org/link) from the same Wi-Fi (or add the name you play as), then connect again. See [Wii](setup/wii.md) and [DS](setup/ds.md). |
| Other OpenPak emulators | Sign in from the emulator's OpenPak menu. |

### Linking a Switch

The Switch links through its normal account-linking flow, which OpenPak answers instead of the
vendor:

1. On the console, open **System Settings → Users**, pick the user and choose
   **Link Nintendo Account**.
2. The console shows an OpenPak page with a QR code. Scan it with your phone and sign in with
   your OpenPak account (and your two-step code, if you use one).
3. The console then shows a **six-digit code**. Type it on your phone.
4. Approve the link on the console.

Codes are valid for ten minutes and work once. Approval happens on the console on purpose: a
photo of the screen is not enough to link someone else's account.

### Linking a Wii U

On the Wii U your OpenPak password **is** your console password. Your account already has a
Wii U Network ID (the same name as your OpenPak handle). There is nothing to create on the
console, you only link the existing ID.

1. **Once, on openpak.org:** sign out and back in. OpenPak can only prepare your console
   password while it sees you type your password, so every account needs one fresh sign-in on
   the website or in the app. After that it stays in step on its own: signing in and changing
   your password keep the console password the same as your OpenPak password. (A password
   reset does too, the next time you sign in.)
2. Open your [account page](https://openpak.org/account) and find **Linked platforms → Sign in
   on a Wii U or 3DS**. It shows the **Network ID** to type.
3. On the Wii U, open **System Settings → Users**, pick the user (or create a new user) and
   choose **Link Nintendo Network ID**, then **Link an existing ID**.
4. Type the Network ID shown on your account page and your OpenPak password.

If your OpenPak password cannot be typed on a Wii U (longer than 16 characters, accented
letters, a space, or it contains your Network ID), the account page says so and offers
**Set a separate console password**. That one is 6 to 16 letters, digits and keyboard symbols,
without spaces or accents, and must not contain your Network ID. You confirm it with your
OpenPak password (and your two-step code, if you use one). The app has the same setting in
its account details.

!!! note
    The menu names above are the Wii U's own and can differ slightly between languages and
    system versions. The 3DS uses the same Network ID and password.

## See and revoke links

Your [account page](https://openpak.org/account) lists every linked console and emulator under
**Linked platforms**, and every signed-in browser, app or device. **Revoke link** detaches a
console; signing out a device ends that session. The companion app shows the same lists.

## Your friend codes

A console gets a friend code when it links. Your codes are on your account page, and friends
can add you with them from the website, the app or a console. See
[friends and chat](friends.md).

## Delete your account

See [privacy and account deletion](privacy.md).

## Shared Rewards points

Games linked to the same OpenPak account can earn and spend the same Rewards
points. Check your missions in Rewards. Some missions credit points automatically
when the server records completion. For others, select **Claim**. Repeating a
claim does not pay twice.

Your first qualifying online session earns **5 points per game** in Splatoon,
Splatoon 2, Mario Kart 8 Deluxe, ARMS, Terraria, Minecraft: Wii U Edition,
Clubhouse Games: 51 Worldwide Classics, Super Mario 3D World + Bowser’s Fury,
Super Mario Bros. Wonder, Human: Fall Flat and Duck Game. In Super Mario Maker 2,
playing different courses and uploading courses earn separate milestone rewards.
You earn **2 points** for the first of each. These rewards are automatic.
Past activity can count when your missions next update. Already claimed rewards
stay claimed.

Stumble Guys and Fall Guys also have a **5-point** first-session mission
each. Play online with another linked player for at least three minutes.
In Stumble Guys, stay together in the same room for three uninterrupted
minutes. In Fall Guys, time can add up across rounds of the same show.
The game server must record the session. Signing in alone earns no points.

Use the **Rewards Shop** on the OpenPak website to check your balance
and buy Stumble Guys cosmetics for your linked account. Sign back in to
Stumble Guys to pick up new items. Your linked balance appears as
**Stumble Tokens** in the lobby and Shop. Each token represents one point.
Open the in-game Shop to request a balance refresh. If the balance cannot
be verified, the counter can show zero. Gems stay separate. Buy cosmetics
on the website while the in-game shop is unavailable.

In **Fall Guys**, the server can report one **Kudo** per Rewards point.
Sign-in can fail before the game requests the balance. In-game Rewards
purchases are unavailable.

A supported cosmetic shop can show the same points under its own currency name.
One displayed unit equals one Rewards point. Buying a cosmetic there also reduces
your Rewards Shop balance. There is no transfer step or real-money purchase.
Ordinary coins, crafting materials and experience stay in their game.

In **Don’t Starve Together** on Switch, open **Shop** from the main menu.
The counter under **Bolts of Cloth** shows your Rewards balance. Each Bolt
represents one point. If you earned or spent points elsewhere, select
**Log Out** in the game and then **Play!** to refresh the balance and prices.
Without the optional refresh, reopening the Shop alone can leave the old
amount on screen.

For **Harbor** with Switch version **1.29.0** of the game, the optional
[Shop refresh tool](https://github.com/openpak/klei/tree/main/tools/wallet)
uses your own game files. With it installed, opening the Shop requests your
balance again. The Shop checks about every 30 seconds while it is active.
Sign in again for updated prices or if the game clears its update cache.
On a physical Switch, use **Log Out** and **Play!**.

Support varies by title. A game can earn points without showing a balance or
offering checkout. If your balance looks old, check the linked account, reopen
the shop or reconnect. If a purchase was interrupted, check Rewards and your
inventory before trying again. During an outage, previously loaded cosmetics
may remain visible even when the balance is unavailable.
