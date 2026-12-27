# Nintendo 3DS

On a 3DS running **Luma3DS**, **OpenPak 3DS Patcher** switches the console between
Nintendo's servers and OpenPak's, keeping each network's account in its own slot.

!!! warning "Alpha, not yet verified on hardware"
    OpenPak's 3DS servers are running and **OpenPak 3DS Patcher** bundles the required system
    patches, certificate, and game plugin, but full end-to-end online play with OpenPak 3DS
    Patcher has not yet been verified on a real console.

You can use the [OpenPak SD Tool preview](sd-tool.md) to copy the CIA and optional Homebrew Launcher app to a FAT32 card and check your Luma3DS settings. The manual steps below also work.

## What you need

- A 3DS with **Luma3DS 13.0 or newer** and **FBI** (or FBI Reloaded) to install CIA files.
- Your OpenPak account ([create one](../account.md)).

## Install

1. Download `nimbus.cia` (or `nimbus.3dsx`) from the
   [latest OpenPak 3DS Patcher release](https://github.com/openpak/3ds-patcher/releases/latest)
   (release `v2.2.3` or newer). The required system patches, certificate, and game plugin are
   bundled inside the app.
2. Install `nimbus.cia` with FBI (or copy `nimbus.3dsx` to `/3ds/` on your SD card).
3. Reboot while holding **SELECT**, and make sure **Enable loading external FIRMs and modules**
   and **Enable game patching** are both on.
4. Start **OpenPak 3DS Patcher** from the HOME Menu, select **OpenPak**, and choose **Reboot now**.
   - Any existing files OpenPak replaces (for example from an earlier Pretendo setup) are backed up
     in `/3ds/openpak/system` as `<name>.original` (or `<name>.absent` if none existed).
5. Sign in with your OpenPak account in the console's account settings.
6. When a game needs the runtime plugin, open **OpenPak 3DS Patcher** and press **Y** to enable
   the plugin loader for that session, then launch the game from the HOME Menu.

## Internet connection prompt in NNID Settings

If **Next** asks for an Internet connection even while the top screen says **Internet**, run
the Connection Test in System Settings. If it passes, confirm the patcher shows **OPENPAK**
after rebooting. Version 2.2.3 uses slot 3, separate from Pretendo in slot 2.

If linking still fails, report the time you tapped **Next**, your time zone, the patcher
version and any error code. Leave your account linked and keep your backups. Never share
your password or device certificates. A retail tester has confirmed that linking succeeded. Friend List sign-in is a separate step.

## Friend List error 002-0102

On OpenPak, this code alone does not establish a ban. The 3DS can finish NNID linking
and still fail to sign in to Friend List. Keep your linked account and slot 3 intact.
Report the time you opened Friend List, including seconds and time zone if possible,
and the error code. Do not send passwords, friend codes or console identifiers.

## 3DS eShop

OpenPak has partial support for the shop’s account status and basic title info.
The full 3DS storefront is unavailable. Error **011-2421** has been reported on hardware
after account linking. Keep your linked account intact and include the time and time zone
of the attempt when reporting shop errors.

## Undo

Start **OpenPak 3DS Patcher**, select **Nintendo**, and reboot. OpenPak restores your backed-up
originals from `/3ds/openpak/system` cleanly. To remove it completely afterwards, uninstall the
app with FBI and delete `/3ds/openpak/`.

## The emulator

**Azahar for OpenPak** is in early development (source builds only; live online gameplay is not verified yet). See [Azahar for OpenPak](emulators/azahar.md).
