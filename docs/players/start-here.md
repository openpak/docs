# Start here

New to OpenPak? [Set up your first online session](setup/first-session.md).

This is the single setup, download and recovery guide for OpenPak's **public alpha**. Follow the
steps in order for your path.

!!! warning "Public alpha — read before connecting"
    - **Things will break.** Accounts, friend lists, console links and cloud saves may be reset
      without notice, and there is no uptime promise or staffed support window.
    - **Ban risk on real consoles.** Running custom firmware or patches carries a vendor ban risk
      if a modified system ever talks to the vendor again. Always use an **emuMMC** on Switch and
      read [before you start](before-you-start.md) first.
    - **Age and ownership.** You must be at least **16** to create an account, and you must supply
      your own console, firmware, keys and games. OpenPak never distributes copyrighted files.

## 1. Choose your public-alpha path

Public alpha supports **Nintendo Switch hardware** and **Harbor** (OpenPak's Switch emulator).

| Path | Supported platform & versions | What you need | Full guide |
| --- | --- | --- | --- |
| **Nintendo Switch (hardware)** | CFW-capable Switch · [Matching hekate and Atmosphère builds](setup/switch.md#what-you-need) · firmware **23.0.0, 23.0.1, 23.5.0 or 23.6.0** only | emuMMC (strongly recommended), NSP installer, OpenPak Switch Patcher release, latest game updates | [Switch setup](setup/switch.md) |
| **Harbor (Switch emulator)** | **Windows** (x64 or ARM64), **macOS** (Apple silicon), **Linux** (x86_64 or ARM64) or **Android** (ARM64, Android 10+, legacy APK). | Your own Switch `prod.keys`, firmware (23.0.1 and 23.5.0 tested on desktop; 22.5.0 on Android), latest game dumps | [Harbor setup](setup/emulators/harbor.md) |
| **Companion app (optional)** | **Android** (`openpak/app` releases). **iOS is not published yet.** | OpenPak account | [Companion app](app.md) |

!!! info "Other consoles and emulators are development tracks, not public alpha"
    Wii U / 3DS (**Quay**, **Azahar for OpenPak**), Wii / DS (**Marina**, **melonDS for OpenPak**),
    Xbox (**Berth**), Xbox 360 (**Wharf**), PlayStation 3 (**Pier**) and PlayStation 4 are
    **visible development tracks**. They are not part of the public alpha and will be promoted
    independently after their own acceptance. See [setup guides](setup/index.md) and
    [what works today](index.md#what-works-today).

## 2. Download and verify official alpha builds

Download only from OpenPak's official release pages — never from unrelated upstream emulator
builds, third-party mirrors or retired forks.

- **All official public downloads:** [openpak.org/downloads](https://openpak.org/downloads)
- **Switch hardware:** [OpenPak Switch Patcher latest release](https://github.com/openpak/switch-patcher/releases/latest)
  (`OpenPak-Switch-Patcher-Boot-<version>.zip` and `OpenPak-Switch-Patcher-<version>.nsp`)
- **Harbor (Switch emulator):** [Harbor latest release](https://github.com/openpak/harbor/releases/latest)
  (Windows ZIP, macOS DMG, Linux archive or Android **legacy** APK). Avoid the rolling `nightly` pre-release unless a
  maintainer specifically asks you to test it.
- **Companion app (Android):** [OpenPak app latest release](https://github.com/openpak/app/releases/latest)

!!! note "Retired Switch tools and forks"
    **Harbor** replaces all retired OpenPak Switch emulator forks, and **OpenPak Switch Patcher**
    replaces the retired `openpak.nro` Homebrew Menu tool. Do not install retired builds. See
    [retired and superseded projects](../contributors/repositories.md#retired-and-superseded-projects).

### Verify checksums

Where a release publishes a checksum file (such as `SHA256SUMS.txt` or release notes hashes),
verify the archive before installing it on your console or PC:

```sh
sha256sum -c SHA256SUMS.txt
```

Compare the downloaded filename and version against the release tag on `github.com/openpak`.

## 3. Create your account and link your device

1. Register at [openpak.org/register](https://openpak.org/register) and confirm your email address
   within 24 hours. Your handle is permanent; your display name can be changed later.
2. Turn on **two-step sign-in (2FA)** on your [account page](https://openpak.org/account) and save
   your recovery codes.
3. Follow your path's install steps and link your device:
   - **Switch hardware:** install the boot package and NSP, select **OpenPak** in OpenPak Switch
     Patcher, **reboot**, then link via **System Settings → Users → Link Nintendo Account** using
     the QR code and six-digit code ([walkthrough](setup/switch.md#what-youll-see)).
   - **Harbor:** complete the first-run wizard and sign in on the OpenPak account page. If your
     account has 2FA enabled, choose **Later** in the wizard and link from the emulated console's
     **System Settings** instead ([details](account.md#turn-on-two-step-sign-in-recommended)).

You can inspect linked devices and revoke any link or session at any time on
[openpak.org/account](https://openpak.org/account).

## 4. Supported games and known limits

**Research and running game servers are not the same as verified online play.**

- Check [openpak.org/titles](https://openpak.org/titles) for per-game state, and
  [Verified titles](../contributors/verified-titles.md) for the exact game versions, client
  pairings and observed multiplayer sessions verified so far (including what remains unverified).
- **Latest game version required:** OpenPak refuses outdated game builds with error **2124-3001**
  and never forces or supplies game downloads.
- **Networking and NAT limits:** Most supported games use OpenPak for sign-in and matchmaking and
  then connect **directly peer-to-peer** between players (just as on the original network).
  Strict NAT, carrier-grade NAT (CGNAT) or restrictive firewalls can block peer connections in
  games that do not have a server relay fallback. Do not assume every title supports relay
  fallback — check the title's notes.
- **Partial alpha features:** Presence, game invitations, matchmaking and cloud saves are still
  partial. Joining a game directly from an invitation does not work in every title yet, and
  restoring a Harbor cloud save onto a physical Switch has not been verified yet.
- **Switch parental controls.** [Pair your console](app.md#switch-parental-controls) to manage its PIN, review recent activity and choose a reminder or software suspension at the daily limit.

## 5. Keeping updated

- **Switch hardware:** OpenPak Switch Patcher updates through the **OpenPak eShop** like regular
  software. If Switch Patcher tells you that OpenPak updated the Switch's network redirects,
  select **OpenPak** again and reboot.
- **Before any Switch firmware update:** always open OpenPak Switch Patcher, select **Nintendo**,
  and reboot **before** updating firmware. Re-enable OpenPak only once your new firmware version
  is listed as supported.
- **Harbor:** install newer tagged releases from
  [github.com/openpak/harbor/releases/latest](https://github.com/openpak/harbor/releases/latest).
- **Companion app:** newer APKs install over the previous release.

## 6. Uninstall and recovery

You can undo OpenPak at any time, even without signing in to `openpak.org`.

### Switch hardware — normal uninstall

1. Open **OpenPak Switch Patcher** from the HOME menu.
2. Select **Nintendo** and accept the reboot.
3. The patcher restores your original hosts files and boot configuration and removes its patches.

### Switch hardware — recovery if the console will not boot normally

- **After an accidental firmware update (`Failed to apply 'openpak_ksp'`):** press **POWER** to
  continue booting into hekate/Atmosphère, open **OpenPak Switch Patcher**, select **Nintendo**,
  and reboot.
- **If you cannot launch Switch Patcher**, follow [PC recovery](setup/switch.md#recovery-using-a-pc-sd-card-reader).
  Keep the backups in both `/atmosphere/hosts/` and `/switch/openpak/system`.

See [Switch setup — Switch back to Nintendo](setup/switch.md#switch-back-to-nintendo) for the
complete list of files Switch Patcher touches.

### Harbor — uninstall

1. Optionally unlink the emulated console from [openpak.org/account](https://openpak.org/account).
2. Remove the Harbor application / extracted directory and (if you want a clean slate) remove its
   local user data folder after backing up any saves you want to keep.

## 7. Diagnostics and getting help (no login required)

If something fails during setup, before you can even sign in, use these public routes:

1. Check [status.openpak.org](https://status.openpak.org) to rule out a service outage.
2. Walk through [Troubleshooting](troubleshooting.md) and its error-code table.
3. Open a public bug report in the matching repository — no OpenPak sign-in is required:
   - Switch setup issues: [github.com/openpak/switch-patcher/issues](https://github.com/openpak/switch-patcher/issues)
   - Harbor issues: [github.com/openpak/harbor/issues](https://github.com/openpak/harbor/issues)
   - Companion app issues: [github.com/openpak/app/issues](https://github.com/openpak/app/issues)
   - Website / account issues: [github.com/openpak/website/issues](https://github.com/openpak/website/issues)
   - Full bug-reporting checklist: [Reporting bugs](../contributors/reporting.md)
4. Ask the community on [OpenPak Discord](https://discord.gg/dmztkueT5u), or email
   [contact@openpak.org](mailto:contact@openpak.org) for pre-login account lockouts or privacy
   requests.
5. Once signed in, you can also open a private support ticket at
   [openpak.org/help](https://openpak.org/help).

**Redaction rule:** never attach `prod.keys`, `PRODINFO`, firmware, game files, passwords,
session cookies, auth tokens or raw unredacted captures to any report.


## Find games and videos on Discord

For Russian-language chat, open [#русский](https://discord.com/channels/1563490410607677582/1584874204019425341) under **Community**. Use **Browse Channels** if it is hidden.

On [OpenPak Discord](https://discord.gg/dmztkueT5u), open **Channels & Roles** and
choose **Customize**. Choose a console under **game channel collections** to see
its games forum and featured chats. For just one game, use the individual game
questions instead. Splatoon 2 is under **additional Switch games**. You can
change your choices later. If you follow both a game and its console, clear both
choices to hide the game.

For a question, search [❓・help](https://discord.com/channels/1563490410607677582/1584941134587625702)
first. Start one post per question. Choose your language and platform,
include the game and exact error, and tell us what you tried. Pakka replies in
your post. Reply to Pakka for follow-up questions. Reply “solved” when the fix
works or “reopen” if it comes back. See [Help statuses](chat-rules.md#getting-help). The former help, ayuda and ajuda chats remain searchable as read-only
archives.

Look under **HELP** for [🎬・help-videos](https://discord.com/channels/1563490410607677582/1584873543865466880).
Search by topic or error code, or select a tag. Each post groups the available
languages for one guide. Select the video link in your language to watch it.
When Pakka recognizes your question, it links to the matching Discord video
post. For other topics, search the forum by error code or game.
You can also watch in Companion under **Account → Video guides**.

Keep personal details out of Discord. For a private request, open **Account → Help & support** in Companion or use [private support](https://openpak.org/help). You can use OpenPak and get help without joining Discord.
