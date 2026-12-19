# Azahar for OpenPak (3DS)

OpenPak's fork of Azahar connects 3DS titles to OpenPak either out of the box (no console
system-file dump required) or with your own dumped 3DS system files.

## Status

**Early (experimental): source builds only; live online gameplay is not verified yet.**

- Desktop and Android builds connect to OpenPak's 3DS network automatically, verify OpenPak's
  security certificate, support two-step sign-in, and save your OpenPak 3DS profile (friend code,
  Mii, and account sign-in).
- Built-in 3DS network services handle sign-in, connection checks, and server routing. Account
  sign-in, connection checks, and booting local games have been tested.
- On desktop, Mario Kart 7 v1.1 reached Worldwide, Friends/Opponents and Communities
  with a signed-in OpenPak account. A local staff ghost also played on Toad Circuit.
  Downloaded ghosts and online races still need separate checks.
- If Communities reports an SD Card error on a new save, open **Mario Kart Channel**
  from the main menu and follow the setup prompts. Read the StreetPass and SpotPass
  settings before accepting. Creating a community requires playing an online match first.
- **Not verified yet:** an end-to-end signed-in online gameplay/matchmaking session in a 3DS title.

## Downloads

- **Release:** none yet; no tagged release or rolling nightly download is published.
- **Source:** build from source at [github.com/openpak/azahar](https://github.com/openpak/azahar).

## Setup and connecting

Azahar for OpenPak does not include copyrighted console keys or certificates. You can connect in
two ways:

1. **Quick setup (no console files needed — recommended):** Open the **OpenPak** menu to sign in
   with your OpenPak account (two-step sign-in supported) and enable **Configure → General → OpenPak**.
   Azahar automatically creates and saves a local device profile and uses your OpenPak 3DS identity
   without needing dumped console files.
2. **Optional setup using files from your own 3DS:** If you prefer to use system files dumped from
   your own 3DS console, place your own dumped `ClCertA` and `keys.txt` in Azahar's `sysdata`
   user folder. OpenPak's network routing works in this mode as well.

You supply your own 3DS games. Never share or redistribute dumped console keys or certificates.

## Cloud saves

Automatic save sync on emulator launch and exit is retired. Use the OpenPak account window inside
Azahar to upload or download cloud saves manually.

## Known limits

- Live online gameplay and matchmaking with a signed-in OpenPak account have not yet been verified end to end.
- The in-game Friends List currently appears empty.
- Live friend status in external clients and server-side account compatibility updates are still rolling out.

Issues: [github.com/openpak/azahar/issues](https://github.com/openpak/azahar/issues). Say which
platform and commit/build you used and attach your log when reporting a problem.
