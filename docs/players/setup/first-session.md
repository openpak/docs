# Your first online session

Choose **one** setup below. A Switch and Harbor can play together in supported games.
The [Android companion app](../app.md) is optional. It cannot run Switch games.

## Before you download

1. Read [before you start](../before-you-start.md). Back up your saves locally. During the public alpha, account links and cloud saves may be reset.
2. [Create and verify your OpenPak account](../account.md) and connect a personal cloud drive (Google Drive, Dropbox, or Nextcloud) if you want [cloud saves](../cloud-saves.md) beyond the 25 MB allowance. Keep your phone or browser handy for sign-in.
3. Pick a game you own and install its latest update. If playing with a friend, check that your game versions match.

<section id="setup-picker" hidden aria-label="Find your download">
  <h2>Find your download</h2>
  <div id="setup-fields"></div>
  <div id="setup-result" role="status"></div>
</section>

## Nintendo Switch

Use a separate **emuMMC**. Connecting a modified system to Nintendo carries a ban risk.
Check the [Switch requirements](switch.md) before changing anything on the SD card.

1. For a first install, download the **Boot ZIP** and **NSP** from the same [Switch Patcher release](https://github.com/openpak/switch-patcher/releases/latest).
2. Extract the ZIP to the root of the SD card. In hekate, choose **More configs → OpenPak (emuMMC)**.
3. Follow the [patcher installation steps](switch.md) to install the NSP, select **OpenPak** in the patcher and reboot.
4. Open **System Settings → Users**, choose your user and select **Link Nintendo Account**. Continue only if the page shows OpenPak. Follow the [account linking steps](../account.md#linking-a-switch) to approve the link.

## Harbor on Windows

1. Open **Settings → System → About** and check **System type**. In [Harbor releases](https://github.com/openpak/harbor/releases/latest), choose the ZIP ending in `windows-x86_64.zip` for an x64 processor or `windows-arm64.zip` for an ARM64 processor.
2. Right-click the ZIP and choose **Extract All**. Open the extracted folder and launch `harbor.exe`. Keep the other files alongside it.
3. Follow the [Harbor setup wizard](emulators/harbor.md#install-and-sign-in-to-openpak) to add your own Switch keys, firmware and game folder, then sign in to OpenPak.

## Harbor on macOS

1. Open **Apple menu → About This Mac**. If **Chip** shows an Apple M-series chip, download the file ending in `macos-arm64.dmg` from [Harbor releases](https://github.com/openpak/harbor/releases/latest). This build requires Apple silicon.
2. Open the DMG, copy Harbor to **Applications**, eject the disk image and launch Harbor from **Applications**.
3. Follow the [Harbor setup wizard](emulators/harbor.md#install-and-sign-in-to-openpak) to select your own Switch keys, firmware and game folder, then sign in to OpenPak.

## Harbor on Linux

1. Download the archive ending in `linux-x86_64.tar.zst` for x64 or `linux-aarch64.tar.zst` for ARM64 from [Harbor releases](https://github.com/openpak/harbor/releases/latest). The matching `.sha256` file is for [checking the download](../start-here.md).
2. Extract the entire archive into a new folder. Open Harbor from that folder.
3. In the [Harbor setup wizard](emulators/harbor.md), select your own Switch keys, firmware and game folder. Sign in to OpenPak and check that your game appears in the library.

## Harbor on Android

1. On an **ARM64 device running Android 10 or later**, download the **legacy APK** from [Harbor releases](https://github.com/openpak/harbor/releases/latest).
2. Open the APK to install Harbor. Keep your own Switch keys, firmware and game files in a folder you can select from the Android file picker.
3. Complete the [Harbor setup wizard](emulators/harbor.md). Grant access to your game folder, complete the graphics driver step and sign in to OpenPak. Check that the library lists your game.

## Try a game together

1. Start the game with the user you linked. For a first test, try **PlateUp!** with a Switch hosting and Harbor joining.
2. Have one player create an online lobby. The other player should use the game's online join or invite option. Check that both players can enter the same session and play.
3. Leave through the game's menu before closing it.

If sign-in fails, check [service status](https://status.openpak.org/) and your account link.
If only the game fails, compare updates and follow [connection troubleshooting](../troubleshooting.md).
To undo setup, follow the [recovery instructions](../start-here.md) for your device.
