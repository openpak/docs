# Your first online session

Choose **one** setup below. A Switch and Harbor can play together in supported games.
The [Android companion app](../app.md) is optional. It cannot run Switch games.

## Before you download

1. Read [before you start](../before-you-start.md). Back up your saves locally. During the public alpha, account links and cloud saves may be reset.
2. [Create and verify your OpenPak account](../account.md). Keep your phone or browser handy for sign-in.
3. Pick a game you own and install its latest update. If playing with a friend, check that your game versions match.

## Nintendo Switch

Use a separate **emuMMC**. Connecting a modified system to Nintendo carries a ban risk.
Check the [Switch requirements](switch.md) before changing anything on the SD card.

1. For a first install, download the **Boot ZIP** and **NSP** from the same [Switch Patcher release](https://github.com/openpak/switch-patcher/releases/latest).
2. Extract the ZIP to the root of the SD card. In hekate, choose **More configs → OpenPak (emuMMC)**.
3. Follow the [patcher installation steps](switch.md) to install the NSP, select **OpenPak** in the patcher and reboot.
4. Open **System Settings → Users**, choose your user and select **Link Nintendo Account**. Continue only if the page shows OpenPak. Follow the [account linking steps](../account.md#linking-a-switch) to approve the link.

## Harbor on Linux

1. Download the **Linux x86_64** archive ending in `.tar.zst` from [Harbor releases](https://github.com/openpak/harbor/releases/latest). The matching `.sha256` file is for [checking the download](../start-here.md).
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
