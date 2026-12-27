# OpenPak SD Tool

Use [OpenPak SD Tool](https://openpak.org/downloads#fam-openpak) on Windows, macOS or Linux to check a card, prepare files or recover an earlier setup. Choose the download for your computer. Each archive contains the desktop app and a command-line tool. Version 1.0 is unsigned. Your computer may ask for confirmation before opening it.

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

Choose **Prepare a new card** or **Update components**. Select optional downloads for your setup, then choose **Preview Changes**. Review each addition and replacement. If you have customized files, make a computer backup before choosing **Apply Setup**. The app also keeps replaced files and a receipt on the card.

If you change cards or edit files, rescan and preview again. Safely eject the card through your operating system before removing it.

## Recover after an interruption

Choose **Recover SD** and review the proposed action. If an update was interrupted, handle that first. If a backup is missing or damaged, keep the card and its backup folder intact. Restore a known good computer backup to an empty card or ask for help. Avoid sharing the full backup.
