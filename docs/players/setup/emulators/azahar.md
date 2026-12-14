# Azahar for OpenPak (3DS)

OpenPak's fork of Azahar connects 3DS titles to OpenPak either through OpenPak's HLE 3DS
services (no console system-file dump required) or with your own dumped 3DS system files.

## Status

**Early (experimental): source builds only; live online gameplay is not verified yet.**

- Desktop and Android integration fetch OpenPak's 3DS network profile (`network/profile?platform=3ds`),
  verify and pin OpenPak's Network CA (`ca.pem`), sign in with two-factor authentication, and
  persist your OpenPak 3DS identity (`pid`, friend code, Mii, NEX password, and password cache).
- HLE `frd:u` / `frd:a`, `act:u` / `act:a`, `http:C`, and `soc:U` implement NASC authentication,
  NAT-check probes, and host/DNS redirection. Live endpoint handshakes (network profile, CA
  pinning, UDP NAT check, and NASC protocol round-trips) and local title booting have been tested.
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

Azahar for OpenPak builds with built-in proprietary keyblobs and default client certificates
disabled. You can connect in two ways:

1. **Zero-dump HLE path (recommended):** Open the **OpenPak** menu to sign in with your OpenPak
   account (2FA supported) and enable **Configure → General → OpenPak**. Azahar automatically
   generates and persists a local device profile and uses your OpenPak 3DS identity without
   requiring dumped console certificates.
2. **Real-NAND / LLE path (optional):** Place your own dumped `ClCertA` (`sysdata` client
   certificate/key) and `keys.txt` in Azahar's `sysdata` user directory if you are running real-NAND
   LLE system modules. HTTP and socket DNS redirects apply in this mode as well.

You supply your own 3DS games. Never share or redistribute dumped console keys or certificates.

## Cloud saves

Automatic save sync on emulator launch and exit is retired. Use the OpenPak account window inside
Azahar to upload or download cloud saves manually.

## Known limits

- Live online gameplay and matchmaking with a signed-in OpenPak account have not yet been verified end to end.
- Friends-list lookups in HLE `frd` still return an empty friends list.
- Live friend status in external clients and server-side account compatibility updates are still rolling out.

Issues: [github.com/openpak/azahar/issues](https://github.com/openpak/azahar/issues). Say which
platform and commit/build you used and attach your log when reporting a problem.
