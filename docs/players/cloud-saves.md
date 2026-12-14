# Cloud saves

OpenPak keeps backups of your game saves under your account, whichever machine made them.

!!! warning "Alpha"
    Cloud saves are partial during the alpha and may be reset. Keep your own copies of saves
    you care about.

## How saves get there

- **Switch (firmware 23.0.0, 23.0.1, 23.5.0 or 23.6.0):** use the console's own **Save Data Cloud** screen.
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

When you create and verify an OpenPak account, signing in takes you straight to
[openpak.org/account/saves](https://openpak.org/account/saves) so you can connect a drive right
away (the [companion app](app.md) and your [account page](https://openpak.org/account) also prompt
you until a drive is connected).

## Connect your own cloud drive

Under **Your own storage** you can connect **one** cloud drive at a time. Your save files live in
your own drive's storage while OpenPak keeps only the index (game list, timestamps, sizes and
checksums):

- **Google Drive:** connects with Google's narrowest `drive.file` scope and stores saves in an
  `OpenPak saves` folder. OpenPak can only see files it created itself — never the rest of your
  Google Drive.
- **Dropbox:** connects to an isolated app folder (`/Apps/OpenPak Saves`). OpenPak cannot read or
  list any other files in your Dropbox.
- **Nextcloud:** works with any publicly reachable **Nextcloud 16+** server over HTTPS (self-hosted
  on your own domain or hosted by a provider). Click **Use Nextcloud**, enter your server URL (for
  example `https://cloud.example.org`), and click **Grant access** in your browser. Nextcloud's
  Login Flow v2 mints a dedicated app password labeled `OpenPak Saves` (OpenPak never sees your
  main password) and stores encrypted saves under `/OpenPak`.
- **OneDrive** and **pCloud** *(when enabled on the deployment)*: each uses an isolated app folder
  with the same one-click OAuth flow.

### Automatic migration when connecting

The moment you connect a drive:

1. OpenPak tests write, read-back and delete access on the drive.
2. Any saves already stored in your 25 MB OpenPak allowance are **copied to your drive
   automatically** in the background (you can watch progress on `/account/saves`, which refreshes
   automatically).
3. Each save version is read back and checked against its stored size and SHA-256 hash, then
   **removed from OpenPak's servers** right away.

### Switching drives

You can only have **one** drive connected at a time, and your currently connected drive is hidden
from the connect buttons. To move to a different provider:

1. Click one of the other available drives under **Your own storage** and approve access.
2. OpenPak automatically transfers all of your existing saves from the old drive to the new drive,
   verifying each copy by read-back.
3. Once verified, OpenPak deletes the migrated files from the old drive and **disconnects the old
   drive automatically**.
4. When the transfer finishes, the old drive's button reappears in case you ever want to switch
   back.

If a transfer is interrupted (for example if a drive goes offline mid-move), click **Resume
transfer** on `/account/saves` to finish moving the remaining versions.

### Disconnecting or revoking access

- Clicking **Disconnect** on `/account/saves` removes the stored credential from OpenPak. Your
  save index stays intact, but versions stored on that drive cannot be downloaded or restored until
  you connect it again.
- You can also revoke OpenPak's access directly from your cloud provider at any time (for Nextcloud,
  revoke the `OpenPak Saves` entry under **Settings → Security → Devices & sessions**).

### Encryption and file integrity

All save files uploaded to connected cloud storage are encrypted server-side by OpenPak
(`AES-256-GCM`) before leaving OpenPak, and verified against stored sizes and SHA-256 hashes every
time they are read back or moved. Do not edit, rename, truncate, or replace files directly inside
your drive's OpenPak folder — modified files will fail integrity verification when restoring or
downloading.
