# Nintendo DS

DS games used Nintendo Wi-Fi Connection (WFC). OpenPak serves Wii and DS WFC games from the
same server.

!!! warning "Development track"
    DS play is outside the public alpha. The patched game uses unencrypted HTTP. Use a trusted network.

You can use the [OpenPak SD Tool preview](sd-tool.md) to copy the patcher to a FAT32 card and check for a compatible menu. The manual steps below also work.

## Install the DS patcher

1. Download [OpenPak-DS-Patcher.nds](https://github.com/openpak/ds-patcher/releases/latest/download/OpenPak-DS-Patcher.nds).
2. Copy the patcher and your own dumped `.nds` games to the same flashcart or DSi/3DS SD card.
3. Launch the patcher from your flashcart menu or TWiLight Menu++. Choose your game and select **OpenPak**.
4. Start the patched game and open Nintendo Wi-Fi Connection. Leave your DNS settings unchanged.

Keep the `.nds.original` backup and `.nds.openpak` file next to the game. To restore the original,
reopen the patcher, choose the game and select **Nintendo**.

## Link the console to your account

A DS plays online only once it is linked to your account.

1. Connect to Nintendo Wi-Fi Connection in the game. While the DS is not linked, the
   connection is refused with an error code between **24000 and 29999**. That number is your
   link code.
2. Open [openpak.org/link](https://openpak.org/link) (or **Link a Wii or DS** in the OpenPak
   app), sign in and enter the number. Use a phone or computer on the **same Wi-Fi as the DS**,
   or also type the name you play as in that game (the nickname the game shows, often your DS
   user name).
3. Check that the page names your DS and the game, and approve.
4. Connect again in the game: you are online.

The number works once and expires after 15 minutes; connecting again shows a fresh one.
Unlink a DS from your [account page](https://openpak.org/account). Linking by friend code is no
longer possible.

## The emulator

melonDS for OpenPak has a WFC redirect built in, but no public build yet. See
[emulators](emulators/melonds.md).
