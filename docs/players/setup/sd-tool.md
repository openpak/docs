# OpenPak SD Tool

Use [OpenPak SD Tool](https://openpak.org/downloads#fam-openpak) on Windows, macOS or Linux to check a card, prepare files or recover an earlier setup. Choose the download for your computer. Each archive contains the desktop app and a command-line tool. The downloads are unsigned. Your computer may ask for confirmation before opening it.

Switch and Wii U have the most checks. The Nintendo 3DS, Wii and DS options are previews. Testing so far used folders on a computer. Keep a separate backup before writing to a real card. You still need to complete the setup steps on your console.

The desktop app follows your computer’s theme at startup. Choose **Light** or **Dark** beside the OpenPak logo to switch. Each action has an icon and a text label. Choose **Check** to see scan results and **Rescan** to refresh them.

## Check a card

1. Turn off the console, connect the SD card to your computer and open the desktop app.
2. Select your card or drag its top-level folder into the window. Check the location and free space. For a blank or unfamiliar card, choose your console above the buttons.
3. Choose **Check my card**. The check leaves files untouched. Read any **Fix** or **Review** items before continuing.

## Make a backup or move to a larger card

Choose **Backups** and **Back up to computer**. Select a separate folder on your computer with enough space for the files. Keep the whole backup folder private. It can contain saves and account data.

To migrate, safely eject the old card, select an empty, already formatted replacement and choose **Restore to empty card**. Select the saved backup folder containing `index.json`. The app checks the backup before copying. Keep the original until the replacement works on your console.

This copies files and folders on the mounted card. It cannot copy hidden partitions, including partition-based emuMMC, or preserve all file attributes. A failed restore can leave a partial copy. Use an empty destination for another attempt. The app never formats a card.

## Prepare or update

Choose **Prepare a new card** or **Update components**. When your computer is online, **Check for Latest** and **Preview Changes** automatically fetch the latest verified OpenPak release catalog while keeping card checks and recovery offline. Select optional downloads for your setup, then choose **Preview Changes**. Custom Homebrew Menu launchers at `/hbmenu.nro` (such as Sphaira) are kept untouched when installing optional Switch custom firmware files. Review each addition, replacement, or kept file before choosing **Apply Setup**. The app also backs up replaced files and saves a receipt on the card.

If you change cards or edit files, rescan and preview again. Safely eject the card through your operating system before removing it.

## Prepare a 3DS, Wii or DS card

Use a FAT32 card. These profiles are previews pending tests on real consoles. On a shared 3DS and DS card, choose **Nintendo DS** explicitly to prepare DS games. Run setup separately for each console.

- **[Nintendo 3DS](3ds.md)**. Install the CIA from `/cias/` using FBI, or select the optional Homebrew Launcher version and open it from `/3ds/`. The check also recognizes the original Nimbus filenames. Hold SELECT while starting your 3DS to check the two Luma3DS options. Keep `/3ds/openpak/system/` intact when changing cards.
- **[Wii](wii.md)**. Prepare installs the patcher and disc launcher under `/apps/`. Check verifies the program, icon and description for each. Open the Homebrew Channel on the Wii to start them. Keep the patcher’s network backup private and use it only on the same Wii.
- **[Nintendo DS](ds.md)**. Prepare puts the patcher at the top of the card. Launch it through your flashcart menu or TWiLight Menu++. Check looks for incomplete game backups at the top level and directly inside `/roms/nds/`, `/nds/` and `/games/`. It leaves game files untouched and omits their names from the report. Check other folders yourself.

**Recover SD** can undo files installed by SD Tool. To undo changes made on the console, use the console patcher before removing it. If a backup looks incomplete, copy the card to your computer first.

## Recover after an interruption

Choose **Recover SD** and review the proposed action. If an update was interrupted, handle that first. If a backup is missing or damaged, keep the card and its backup folder intact. Restore a known good computer backup to an empty card or ask for help. Avoid sharing the full backup.
