# Harbor (Switch)

Harbor is OpenPak's Switch emulator, built on Eden. It boots the firmware's own HOME menu,
setup and applets, and plays games online through OpenPak with your OpenPak account, friends,
invitations, news and cloud saves.

## Status

**Alpha.** Online play has been verified against a real Switch in a few games:

- **Full Metal Furies**: two-player co-op between Harbor and a Switch (create, join, NAT
  punch-through and leave).
- **PlateUp!**: a Switch hosts and Harbor joins.
- **Go-Go Town!**: a Switch hosts, Harbor joins, both play together.
- **Minecraft: Nintendo Switch Edition**: worked in both directions between a Switch and
  Harbor on Android.

- **Castle Crashers Remastered**, **Lethal League Blaze**, **SpeedRunners** and **PAC-MAN 99**:
  played online on Harbor desktop (2026-11-03); details in the
  [verified titles](../../../contributors/verified-titles.md).

Anything not listed is not verified. A game that starts is not proof that it works online.

### Splatoon online play

In **Splatoon 2** (European version 5.5.2), two Harbor desktop players joined the
same Regular Battle waiting room. Turf War needs eight players to start. Both players
could create a Private Battle, but joining a friend's room failed. A completed match
remains unverified.

In **Splatoon 3** (11.3.0), Harbor reached the online lobby and opened the
Regular Battle menu. Reaching the search screen alone does not confirm a match.
If the search stalls, cancel it and report your game version, region and time in
UTC. Keep your save. OpenPak hides Splatfest announcements when the required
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

## Known limits

- On Android, GPU drivers matter. If a game crashes, try another driver before reporting a
  bug.
- News received during a session shows only after the next boot.
- The friend page shows "Offline" without a duration.

Issues: [github.com/openpak/harbor/issues](https://github.com/openpak/harbor/issues). Include
the Harbor version (and whether it is the nightly), platform, GPU driver and what you saw.
