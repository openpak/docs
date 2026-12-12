# Wharf (Xbox 360)

Wharf is OpenPak's Xbox 360 emulator, built on Xenia Edge. It boots the console's own
dashboard and connects it to OpenPak's Xbox 360 services.

## Status

**Alpha (experimental): dashboard sign-in works.** The Xbox 360 dashboard signs in to OpenPak end
to end: the Xbox Live connection test passes, sign-in finishes, and you appear online to your
friends on other OpenPak consoles. That is as far as it has been verified.

Not verified: playing any game online, a real Xbox 360 console, messages, matchmaking, and the
dashboard's online modules. Many games do not run in the emulator at all, and the Xbox Live sign-up
screens ("Join Xbox Live") do not work, so use an account you made at
[openpak.org](https://openpak.org).

## Downloads

- **Release:** none yet; no tagged release exists.
- **Nightly:** the rolling [`nightly` pre-release](https://github.com/openpak/wharf/releases/tag/nightly)
  has Linux (AppImage), macOS ARM64 (DMG) and Windows (ZIP) builds, rebuilt automatically when
  source changes. It is an untested test build, not a finished release; you can also build from
  source at [github.com/openpak/wharf](https://github.com/openpak/wharf).

## Sign in to OpenPak

Wharf has no login window of its own. Use the dashboard's normal Xbox Live sign-in with your
OpenPak account; Wharf sends the console's traffic to OpenPak, so you do not change any DNS
setting.

## Known limits

- No game has been played online.
- Controller input in the dashboard is incomplete.
- You supply the console's system files and your own games. Third-party launchers such as
  Aurora are your own choice and are not part of OpenPak.

Issues: [github.com/openpak/wharf/issues](https://github.com/openpak/wharf/issues). Say which
build you used and what you saw.
