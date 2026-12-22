# Quay (Wii U)

Quay is OpenPak's Wii U emulator, and it is the only Wii U emulator OpenPak builds. The
long-term goal is to boot the console's own Wii U Menu and applets and send only the network side
to OpenPak.

## Status

**Early.** Quay builds, starts, and runs commercial Wii U games
(New Super Mario Bros. U was run to in-game on 2026-10-27). The Wii U Menu and system
applets have not been booted yet. OpenPak sign-in and private room entry have been tested on Linux.

In a private test on 2026-12-22, **Minecraft: Wii U Edition** on Quay joined
a **Minecraft: Nintendo Switch Edition** world on Harbor. Both players saw
each other and shared block changes. The Wii U player rejoined after the host
saved and reopened the world. This required a manually paired test room.
Public cross-play, Wii U hosting for Switch guests and Bedrock play are
outside this test.

## Downloads

[Download Quay](https://github.com/openpak/quay/releases/latest). The setup picker offers a ZIP for Windows x64, Linux x64 or ARM, and macOS Intel or Apple silicon. Extract the entire ZIP before opening Quay. Alternatively, use the Windows installer or the Linux AppImage. On Linux, allow the AppImage to run as a program.

These are development builds. Online play is outside the public alpha.

## Sign in to OpenPak

Choose **OpenPak → Sign in to OpenPak** and sign in with your OpenPak account.
Use separate accounts for two players on different consoles. On a real Wii U, see the
[Wii U guide](../wiiu.md).

## Known limits

- Private races can still disconnect. A full online cup remains unverified.
- You supply the firmware and your own games.

## Mario Kart 8 on Wii U

Add the folder containing your game, matching update and DLC to Quay's game paths.
Let the library finish scanning, then launch Mario Kart 8 from the library. On the
European release, check for **Ver. 4.2** on the title screen. If you see the base
version, let Quay finish scanning and reopen the game.

For a private room, both players need to be Wii U friends. Choose **Online – One Player
→ Friends and Rivals**. One player selects **Create Room** and finishes choosing a kart.
The other selects the host marked with a checkered flag and chooses **Join**.
If the names are blank or the game closes when a friend starts hosting, update both clients to a build
with the friends-only join fix.

Two Quay v0.4.10 clients on Linux reached the same results screen on
Mario Kart Stadium and Baby Park at 150cc with no items or CPU racers.
The game can award second place while that driver is still on the last lap.
Keep both karts moving from the start. Leaving one on the grid can end
the race for both players with a communication error.

Both players returned to course selection on both tracks. On Stadium,
either player could host. One earlier attempt ended with a communication
error after the results. These tests covered Wii U players only.

To check local playback, choose **Single Player → Time Trials**, select a driver
and kart, then choose **Mushroom Cup → Mario Kart Stadium → View Ghost**.
On Linux with Vulkan, Quay played the staff ghost and saved a new local
ghost after a completed time trial. Press **Minus** during the race to
toggle the map. Downloaded ghosts and online time-trial results remain unverified.
Quay can crash when leaving Mario Kart TV or quitting a replay.

## Splatoon on Wii U

Use your own game and its matching regional update. The European unpatched base game
requests an older stage schedule that the current service does not provide. If you see a
stage-schedule error, check the installed update before troubleshooting sign-in. In a Quay test, the
European version 2.12.1 update downloaded the current schedule and event
files. The in-game news showed the same four stages as [OpenSplat](https://splat.openpak.org/).
The Regular Battle lobby showed Turf War and both scheduled stages, including after a
restart. The Ranked Battle lobby requires level 10. We verified its stages through the news.
With the Regular Battle menu open, Quay displayed a news prompt at the stage change.
After the news, returning to the lobby showed the new stages without a restart.
A separate test with an empty download cache received the current Splatfest announcement
and reached the Regular Battle waiting room. Turf War needs eight players. If the
countdown expires with open slots, the game returns you to the lobby.

If the lobby keeps asking you to receive the latest news after you select **Receive**,
the festival files on the server may have mismatched IDs. Report your region, game
version and UTC time. You do not need to delete your save.

Splatfest matchmaking and result uploads remain unverified in Quay.

Issues: [github.com/openpak/quay/issues](https://github.com/openpak/quay/issues). Say which
build you used (release or nightly) and what you saw.
