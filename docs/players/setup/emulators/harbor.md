# Harbor (Switch)

Harbor is OpenPak's Switch emulator. It boots the firmware's own HOME menu,
setup and applets, and plays games online through OpenPak with your OpenPak account, friends,
invitations, news and cloud saves.

## Status

**Alpha.** Online play has been verified against a real Switch in a few games:

- **Full Metal Furies**: two-player co-op between Harbor and a Switch (create, join, direct
  connections between players and leave).
- **PlateUp!**: a Switch hosts and Harbor joins.
- **Go-Go Town!**: a Switch hosts, Harbor joins, both play together.
- **Minecraft: Nintendo Switch Edition**: worked in both directions between a Switch and
  Harbor on Android. In a separate private test, Harbor hosted a survival
  world for a [Quay player](quay.md#status) on Wii U Edition. That pairing
  is experimental and unavailable in regular friend searches.

- **Castle Crashers Remastered**, **Lethal League Blaze**, **SpeedRunners** and **PAC-MAN 99**:
  played online on Harbor desktop (2026-11-03); details in the
  [verified titles](../../../contributors/verified-titles.md).

Anything not listed is not verified. A game that starts is not proof that it works online.

### Mario Kart 8 Deluxe private races

Two Harbor desktop players on version 4.0.0 finished a private race on Mario
Kart Stadium at 150cc with no items or CPU drivers. Both reached the next course
selection. Other attempts disconnected, so a full cup remains unverified.
Use [Search by Room ID](../../troubleshooting.md#mario-kart-8-deluxe-stops-at-friends)
if the friend entry is greyed out. Wii U players need a separate room.

If you lose the connection during a race, check whether both players
returned to the menu. A room can disconnect even after a successful first
race. When reporting it, include the course, lap, race number, UTC time
and any freeze or audio interruption just before the error. Leave the room
ID and account details out of the report.

If Harbor hangs when you close the game, wait for the process to exit before
launching it again. When reporting a hang, include the Harbor version, whether
you closed the window or left through HOME, and whether a race was active.

### Splatoon online play

In **Splatoon 2** (European version 5.5.2), two Harbor desktop players joined the
same Regular Battle waiting room. Turf War needs eight players to start. For Private
Battle, two players joined the same room and picked teams, then disconnected during
stage loading on Manta Maria — a completed match remains unverified.

When testing Private Battle, have one player create a room with voice chat off. Once
the host sees **Waiting for players**, the other player can leave and reopen the
Private Battle list and wait for the green **Joinable** card before selecting it (the
list can take a moment to refresh).

In **Splatoon 3** (11.3.0), Harbor entered Regular Battle matchmaking and
created a Private Battle room. A completed match remains unverified. If a
rotation interrupts your search, acknowledge the map update and open the
battle menu again. You can do this without restarting Harbor.

Harbor runs **Splatoon 2** and **Splatoon 3** at native 1x resolution
automatically (without changing your global resolution setting) so painted ink
coverage, turf points, and special gauges stay accurate.

If the search stalls, report your game version, region and time in UTC.
Keep your save. OpenPak hides Splatfest announcements when the required
event files cannot be opened.

## What you need

- A Windows PC (x64 or ARM64), a Mac with Apple silicon, a Linux PC (x86_64 or ARM64)
  or an Android device (ARM64, Android 10 or newer).
- From **your own** Switch: `prod.keys`, and the system firmware as a zip or a folder of NCA
  files. Firmware 23.0.1 and 23.5.0 are tested on desktop; 22.5.0 on Android.
- Your own game dumps, with their updates (OpenPak requires the latest version of each game)
  and any DLC.

## Downloads

- **Release:** [github.com/openpak/harbor/releases/latest](https://github.com/openpak/harbor/releases/latest).
  Choose the file for your device. The online play results above cover specific test sessions and do not establish compatibility on every platform.
    - [Windows](../first-session.md#harbor-on-windows) — `windows-x86_64.zip` or `windows-arm64.zip`.
    - [macOS](../first-session.md#harbor-on-macos) — `macos-arm64.dmg` for Apple silicon.
    - [Linux](../first-session.md#harbor-on-linux) — `linux-x86_64.tar.zst` or `linux-aarch64.tar.zst`.
    - [Android](../first-session.md#harbor-on-android) — the tested `android-legacy.apk`.
- **Nightly:** the rolling [`nightly` pre-release](https://github.com/openpak/harbor/releases/tag/nightly),
  rebuilt when the source changes and untested. The nightly installs as a separate app,
  **Harbor Nightly**, so it sits next to the release instead of replacing it, with its own
  settings and data.

Builds are test builds signed with a test key.

## Install and sign in to OpenPak

1. Install a build from the downloads above.
2. Start Harbor. The setup wizard walks through a device check, your keys, firmware, games,
   optional DLC and updates, a graphics driver choice on Android, an OpenPak account page and
   an opt-in crash-report question.
3. On the account page choose **Sign in** or **Create account**. The emulated console's first
   user is linked to that account. **Later** keeps Harbor offline.

Two-factor accounts cannot finish sign-in on the wizard page yet: choose **Later**, then link
the user from the emulated console's settings, as on a [real Switch](../../account.md#linking-a-switch).

## Launch games from an Android frontend

Android game launchers (such as Cocoon, Beacon, Daijisho, or ES-DE) can open Switch games straight
into Harbor instead of stopping at the HOME menu. Harbor still runs its setup check and signs in to
OpenPak before starting the game, and updates or DLC from your Harbor folders still apply.

If your launcher lets you add a custom player, configure it with:

- **Package:** `org.openpak.harbor` (or `org.openpak.harbor.nightly` for Harbor Nightly)
- **Activity:** `org.yuzu.yuzu_emu.harbor.HarborStartActivity`
- **Action:** `android.intent.action.VIEW`
- **File / Data:** Pass the game as a `content://` URI (Android's standard file URI). Raw file paths
  (`file://`) are not readable because Harbor does not request all-files storage permission.

Complete Harbor's first-time setup once before launching games from an external frontend.

## Live HOME screen badges

When connected to OpenPak, Harbor shows live status right on your Switch HOME screen tiles:

- **Online player badges:** Shows how many players are online in each game (green normally, blue
  when one or more of your OpenPak friends are playing that game).
- **Live event tags:** Adds an **EVENT** tag on games with an active OpenPak event or Splatfest.
- **Game update badges:** Marks games with an amber arrow when a newer game update is available.
- **Live status in game title:** Adds online friends, total players online, active event status,
  and update status next to the highlighted game name.
- **OpenPak supported mark (opt-in):** Adds a small corner mark on supported OpenPak games even
  when nobody is online.
- **Live event alerts:** Shows a top-left pop-up notification when a new OpenPak live event starts.

You can turn any of these on or off at any time from Harbor's **F1 menu → Harbor → HOME screen**
(or the Harbor menu on Android) — changes apply live within a second without restarting.

## Shader pre-warming

Harbor includes automatic shader pre-warming on desktop and Android to reduce stutters during gameplay and online matches:

- **While games load:** Harbor prepares shaders in the background as a game loads them, before they are needed in active play.
- **After graphics driver updates:** On Android (for example after switching custom graphics drivers) and desktop, Harbor automatically re-warms saved shaders on the loading screen before the game starts, then skips straight in on later launches once everything is up to date.
- You can adjust **Shader pre-warming** (**Before game start**, **During loading**, or **Off**) globally or per game from Harbor's **Display** menu (on desktop and Android), **Configure → Graphics → Advanced** on desktop, or **Settings → Graphics** on Android.

## Mouse camera and motion aiming on desktop

While a game is running on desktop (Windows, macOS, or Linux including Wayland), press
**`Ctrl+F9`** to aim with your mouse.

- Mouse movement drives both the **right stick** and **motion aiming** automatically without
  needing to unbind your keyboard or controller, so camera look works out of the box in both
  stick-aim and motion-aim games (such as Splatoon 2 and Splatoon 3).
- Press **`Esc`**, press **`Ctrl+F9`** again, or switch to another window at any time to
  release the cursor immediately.
- Adjust speed under **Configure → Controls → Advanced → Mouse Panning**.

## Known limits

- On Android, GPU drivers matter. If a game crashes, try another driver before reporting a
  bug.
- News received during a session shows only after the next boot.
- The friend page shows "Offline" without a duration.

Issues: [github.com/openpak/harbor/issues](https://github.com/openpak/harbor/issues). Include
the Harbor version (and whether it is the nightly), platform, GPU driver and what you saw.
