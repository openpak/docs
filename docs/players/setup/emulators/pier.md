# Pier (PlayStation 3)

Pier is OpenPak's PS3 emulator, built on RPCS3. It boots the console's own XMB.

## Status

**Experimental.** Sign-in works and friends' online status comes through, but online game
sessions do not work yet and part of the setup is still a manual step.

## Downloads

- **Release:** none yet; no tagged release exists.
- **Nightly:** the rolling [`nightly` pre-release](https://github.com/openpak/pier/releases/tag/nightly)
  has a Linux AppImage and a Windows archive, rebuilt when the source changes. It is the only
  build; it is a test build, not a finished release.

## Sign in to OpenPak

Use the XMB's own sign-in form, with your OpenPak email address and password.

## Keys and firmware

Pier does **not** bundle PS3 cryptographic keys. Alongside your own PS3 firmware and games, supply
your own console's `ps3_keys.txt` for encrypted SELF, PKG and EDAT decryption in one of these
locations:

- `~/.config/rpcs3/ps3_keys.txt` (or `$XDG_CONFIG_HOME/rpcs3/ps3_keys.txt`)
- `ps3_keys.txt` in the working directory
- any path set in `OPENPAK_PS3_KEYS_FILE`

## Known limits

- Online game sessions do not work yet.
- Part of the setup is still a manual step.
- You supply the firmware and your own games.

Issues: [github.com/openpak/pier/issues](https://github.com/openpak/pier/issues). Say which
build you used (release or nightly) and what you saw.
