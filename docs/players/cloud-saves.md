# Cloud saves

OpenPak keeps backups of your game saves under your account, whichever machine made them.

!!! warning "Alpha"
    Cloud saves are partial during the alpha and may be reset. Keep your own copies of saves
    you care about.

## How saves get there

- **Switch (firmware 23.0.0, 23.0.1 and 23.5.0):** use the console's own **Save Data Cloud** screen.
  Requires your own `prod.keys` (`sdmc:/switch/prod.keys` from Lockpick_RCM) so Switch Patcher can
  extract and cache your firmware's 256-byte FS KSP modulus on the console before you reboot
  through the matching hekate entry — see [Switch setup — Cloud saves](setup/switch.md#cloud-saves).
- **Harbor:** the same Save Data Cloud screen, in the emulated console.
- **Other OpenPak emulators** sync saves automatically around a game session, with a conflict
  prompt when both sides changed. Those emulators are not ready yet; see
  [emulators](setup/emulators/index.md).

Restoring a backup made in Harbor onto a physical Switch has not been tested yet.

## Managing your saves

On [openpak.org/account/saves](https://openpak.org/account/saves) or in the app you can:

- see how much of your allowance is used;
- open a game's backups, each with its date, size and the console that made it;
- **Make current** an older version, **Download** a version, or **Delete** one or all of them.
  Deleting also removes the backup from your console's list, and cannot be undone.

## Storage allowance

OpenPak includes a small **25 MB** allowance per account, and keeps the newest two versions of each
save (plus any you pin). When the allowance is full, uploads are refused until you connect your own
cloud drive.

## Use your own storage

Under **Your own storage** you can connect **one** cloud drive at a time so OpenPak keeps only the index:

- **Google Drive**: keeps your saves in an `OpenPak saves` folder (`drive.file` scope — OpenPak never sees the rest of your drive).
- **OneDrive**, **Dropbox**, and **pCloud** *(when enabled on the deployment)*: each uses an isolated app folder so OpenPak can access only the files it creates.
- **Nextcloud**: enter your Nextcloud server address and click **Grant access** in your browser (Nextcloud Login Flow v2) — OpenPak automatically stores encrypted saves in `/OpenPak` using a dedicated app password.

The connection is tested when you sign in, and any saves already stored on OpenPak's servers (or on
a previously connected drive when switching drives) are copied to the new drive automatically
(verified by read-back), deleted from the old storage once each copy is verified, and the old drive
is disconnected automatically when the transfer finishes. Disconnecting manually keeps the list,
but versions stored in that drive cannot be read until you connect it again.

Saves uploaded to connected cloud storage are encrypted server-side by OpenPak (`AES-256-GCM`) and
checked against stored sizes and SHA-256 hashes every time they are read back or moved. Editing,
truncating, replacing, or swapping save files directly in your drive will cause downloads and
restores for that version to fail integrity verification.
