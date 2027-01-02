# Nintendo Switch

On a Switch running Atmosphère, **OpenPak Switch Patcher** switches the console between
Nintendo's servers and OpenPak's, and back. It is a HOME menu title: you install it once as an
NSP, and after that it is updated from the OpenPak eShop like any other software.

!!! warning "emuMMC vs sysMMC (sysNAND)"
    OpenPak supports both **emuMMC** and **sysMMC (sysNAND)**, including OpenPak + HOC,
    Save Data Cloud and blanked `PRODINFO` fallback. An **emuMMC** is still strongly
    recommended if you ever plan to take your sysMMC back online on Nintendo's servers —
    never let a system configured for OpenPak talk to Nintendo. See
    [before you start](../before-you-start.md).

## What you need

- A Switch that can run custom firmware, with **Hekate** (v6.5.5 for 23.5.0, v6.5.6 for 23.6.0)
  and the official **Atmosphère 1.12.3** release. Your existing Hekate Launch menu entries (custom
  packs, `fusee.bin`, Android/Linux, etc.) are never modified or required.
- An NSP installer such as DBI, Goldleaf or Tinfoil.
- System firmware **23.0.0, 23.0.1, 23.5.0 or 23.6.0**. OpenPak Switch Patcher refuses to install on
  any other version and tells you which version the console runs.
- An emuMMC (strongly recommended) or sysMMC (sysNAND) with full NAND and PRODINFO backups.
- Your OpenPak account ([create one](../account.md)).
- Your own games, updated to their **latest version**. OpenPak refuses outdated game versions
  (error 2124-3001, see [troubleshooting](../troubleshooting.md)).

Setting up custom firmware itself is outside these docs. Follow the usual community guides for
your console model.

## Install

The first install has two parts: a small boot package that lets the console start OpenPak's
software, then OpenPak Switch Patcher itself. Both are on the
[latest OpenPak Switch Patcher release](https://github.com/openpak/switch-patcher/releases/latest).

1. Download `OpenPak-Switch-Patcher-Boot-<version>.zip` and `OpenPak-Switch-Patcher-<version>.nsp`.
2. Extract the zip onto the root of your SD card. It adds `atmosphere/package3-openpak` (Atmosphère
   with OpenPak's changes), `bootloader/ini/openpak.ini` (two hekate entries) and a source notice
   in `switch/openpak/boot-package/`. Your `hekate_ipl.ini` is not changed.
3. Boot hekate, open **More configs** and choose **OpenPak (emuMMC)** (or **OpenPak (sysMMC)** if running on sysNAND).
4. Install `OpenPak-Switch-Patcher-<version>.nsp` with your NSP installer.
5. Start **OpenPak Switch Patcher** from the HOME menu and walk through the 8-screen setup
   wizard: pick **OpenPak**, choose Standard or Horizon-OC, choose emuMMC / sysMMC / Both, pick
   how you want Hekate to start OpenPak (Launch menu with Auto Boot, Launch menu only, or
   **More configs** only), choose your Album button, automatic game updates, and HOME online
   player badge preferences, and press **A** on the Review screen to apply.
6. Accept the reboot it offers. The console reads its new settings at boot.

OpenPak never edits or removes your existing Hekate buttons — depending on your choice in the
wizard, you either boot straight into OpenPak automatically (hold **Volume Down** to open
Hekate's menu), choose the new **OpenPak** button on Hekate's **Launch** menu, or open
**Hekate → More configs → OpenPak**.

!!! note "Why the boot package comes first"
    OpenPak's software is signed by OpenPak, not by Nintendo. A console without OpenPak's boot
    package installs the NSP but cannot start it. The zip contains only Atmosphère (open source)
    with OpenPak's two small changes, the same file the Switch Patcher itself writes.

!!! note "Coming from openpak.nro"
    The old Homebrew Menu tool (`openpak.nro`) is no longer released or updated. Install the NSP
    as above (OpenPak's boot package is already on your card, so step 3 can use your usual
    entry), then delete `/switch/openpak.nro`.

After OpenPak is active:

- **The Album opens the Album again.** Hold **R** while opening the Album to get the Homebrew
  Menu.
- **OpenPak Chat** is the first HOME button. **Save and close any running game or app before opening Chat.** Leaving it suspended can freeze the console. Use your linked player to open your Community messages and shared channels.
- **OpenPak eShop** opens the store. **OpenPak Rewards** uses the gold star. The patcher changes the icons in memory and leaves custom themes alone.
- **Switch Patcher 0.8.2 installs Rewards automatically** when you apply OpenPak. If you already have OpenPak, update the patcher and apply it again. If another app already replaces GameShare, the patcher leaves it in place. Back up that replacement and move it off the SD card before applying OpenPak again if you want Rewards instead. Switching back to Nintendo removes the unchanged copy installed by the patcher. In-game message alerts still need the separate notification service.
- **OpenPak HOME Settings** lets you customize game tiles and alerts. Press **X** in Switch Patcher or choose **OpenPak HOME Settings** on the first screen. Tile changes need no reboot. Newly enabled badges may take until the next refresh to appear, usually about three minutes.
  - **Top left** shows the total number of OpenPak players in the game. With friend highlights on, a cyan person icon replaces the green dot when a friend is playing. The number still counts all players. Friends from all profiles on this Switch count toward the highlight. Game titles stay unchanged.
  - **Top right** shows a purple **E** during a live event. You can also turn on pop-up alerts for new events.
  - **Bottom left** shows **Game support status**, which is on by default in **Full Live HOME** and **Quiet Badges Only**. Turn it off in **OpenPak HOME Settings** to hide the letters. A green **L** means Live, a teal **B** means Beta and an amber **A** means Alpha. The badge appears even when nobody is playing. Games without a published status have no badge. While enabled, the Switch checks the [game catalogue](https://openpak.org/titles) every six hours.
  - **Bottom right** shows an amber arrow when an update is available. The Switch checks a public list about every three minutes and compares versions locally. Your installed game list and versions stay on your console. Games missing from the list may have updates even without a badge.
  - **HOME bar icon themes** include **OpenPak Classic**, **Midnight Minimal**, **Vibrant Neon** and **Stock Nintendo Icons**.
- **Link your user**: System Settings → Users → your user → **Link Nintendo Account**. See
  [linking a Switch](../account.md#linking-a-switch).

## What you'll see

A walkthrough from the first launch of OpenPak Switch Patcher to playing online. Switch Patcher
automatically detects your Switch's system language and displays its screens in that language
across all Switch system languages (English, Japanese, French, German, Italian, Spanish,
Simplified Chinese, Traditional Chinese, Korean, Dutch, Portuguese, and Russian), falling back to
English if needed. Saved diagnostics reports stay in English so they are easy to share when asking
for help. The English wording below shows what appears on screen.

### Using the setup wizard

OpenPak Switch Patcher opens an 8-screen guided setup wizard with plain-language explanations on
every screen so you always know what changes and what stays untouched:

1. **Choose a network:** **OpenPak** or **Nintendo** (remove OpenPak).
2. **Choose console speed mode:** **Standard** or **OpenPak + Horizon-OC** (experimental).
3. **Where should OpenPak be active?:** **emuMMC Only**, **sysMMC Only**, or **Both**.
4. **How should Hekate start OpenPak?:**
   - **Add to Launch menu & start automatically** (pre-selected if Auto Boot is already on) —
     adds a new OpenPak button without touching your existing buttons and sets Hekate to start
     OpenPak automatically (hold **Volume Down** at startup for Hekate's menu).
   - **Add to Launch menu only** (pre-selected if Auto Boot is off) — adds an OpenPak button to
     Hekate's Launch menu without changing Auto Boot or your existing buttons.
   - **More configs only** (pre-selected if no Launch menu file exists) — leaves your main
     Hekate Launch menu completely untouched; start OpenPak from **Hekate → More configs →
     OpenPak**.
5. **Album button behavior:** Open Album normally (hold **R** for Homebrew Menu) or keep your
   current shortcut.
6. **Automatic updates for new games:** Keep your Switch ready for newly supported OpenPak games
   automatically in the background, or update manually when you open Switch Patcher.
7. **HOME screen live features:** Preview an example game tile and choose **Full Live HOME**
   (Recommended), **Quiet Badges Only**, or **Keep Everything
   Stock** (only shown when automatic updates are enabled). You can fine-tune every individual
   toggle and pick a HOME bar icon theme anytime in **OpenPak HOME Settings** (press **X** or
   select it directly from Screen 1 once OpenPak is active).
8. **Review your setup:** Check your choices, then select **Apply setup** and press **A**
   (or select **Remove OpenPak** when restoring Nintendo). Press **B** to go back, **X** for
   HOME Settings, or **Y** for Diagnostics.

If you see **OpenPak boot update available**, finish applying OpenPak and restart your
Switch. You can keep your current Atmosphère installation.

If your Switch's clock is out of sync, Switch Patcher automatically shows an alert at the top of the
screen with a **Sync clock** button so you can fix it before going online (an inaccurate clock is a
common cause of sign-in and connection errors). You can also check and sync your console clock
anytime from **Network Diagnostics** (**Y**). Choose **Sync clock** on a trusted network.
The patcher only changes the time if two time servers agree within three seconds. If it
cannot confirm the time, try another network or open **System Settings → System → Date and Time**.

- **Atmosphère check:** If your SD card has a custom, outdated, or missing Atmosphère install,
  selecting **OpenPak** opens a help screen explaining what was found, with **View PC Fix
  Steps** (using **OpenPak SD Tool** on PC) and **Watch Fix Video** — Switch Patcher never
  overwrites custom files on the console. Selecting **Nintendo** stays available at any time.
- **Custom HOME menu or theme check:** If a third-party HOME menu replacement (such as CardsNX or
  uLaunch) or a custom HOME theme (such as 2on1 UI or NXThemes) is installed, Switch Patcher shows
  a non-blocking notice listing which OpenPak HOME visuals will be skipped while keeping your
  custom files untouched, and lets you press **A** to continue setup normally.

Keep your console on while setup runs. The bottom bar stays visible with Back disabled. When it
finishes, press **A** to reboot or **B** to exit and reboot later. If an error has a matching
video, choose **Fix video** for help.

### 1. OpenPak Switch Patcher starts

The header reads **OpenPak Switch Patcher**, *Network selector*, with a pill on the right that
says which network is in use: **NINTENDO** (amber) on a console that has never used OpenPak. While it
starts, the message line says *"Checking openpak.org for network updates..."*.

If a previous run saved a problem report, it asks *"OpenPak saved a problem report last
time."* with **A** Send, **B** Don't send, **X** Always, **Y** Never.

!!! note "Screenshot coming"
    OpenPak Switch Patcher at first launch, Nintendo active.

### 2. The network list

Choose **Nintendo**, **OpenPak** or **OpenPak + HOC**. The selected setup shows **Active**. Under
the list:

- A note reminding you that network changes take effect after rebooting.
- A status line showing where the current OpenPak network rules came from (or *"Offline: using the
  saved OpenPak network rules."* when there is no internet connection).

Use **A** to select a network and **B** to exit. If the footer shows **X Network
Diagnostics**, press **X** to check your network rules, DNS, sign-in configuration and online
connectivity. See [NAT Type F and connection errors](../troubleshooting.md#switch-nat-type-f)
for repair steps and how to save a report.

For **Pokémon Scarlet and Violet**, the Switch profile routes in-game Pokémon news bulletins to
OpenPak while leaving other Pokémon HOME services unchanged. The bulletin appears empty when
there are no announcements — close it to return to the game. If an older page still opens,
start Switch Patcher while connected to the internet, use **X** for Network Diagnostics, select
**Repair network configuration**, and reboot.

If the console runs an unsupported firmware, selecting OpenPak is refused before anything is
written: *"OpenPak requires firmware 23.0.0, 23.0.1, 23.5.0 or 23.6.0 — this console runs
&lt;version&gt;"*.

### Optional Horizon-OC mode

!!! warning "Overclocking safety"
    HOC can change clocks even without a profile, and overclocking RAM can corrupt NAND or
    SD data. Make full backups of NAND, PRODINFO and your SD card before enabling HOC.

For normal play, select **OpenPak**. To enable overclocking on emuMMC or sysMMC, select
**OpenPak + HOC** with **A**. Read the first-use warning and press **B** to cancel
or **Y** to accept. Switch Patcher installs the bundled Horizon-OC 2.6.2 Loader and clock
support module directly from the app (supported on firmware 23.0.0–23.6.0 with Atmosphère
1.12.3). No separate HOC download is needed.

!!! note "Using the right clock overlay with OpenPak + HOC"
    **OpenPak + HOC** uses Horizon-OC's clock module instead of standard `sys-clk`. While HOC is
    active, `sys-clk-manager`, `sys-clk-overlay`, and `sys-clk-Editor` will not connect — use
    `horizon-oc-overlay.ovl` instead. If you enabled HOC on Switch Patcher v0.3.43–v0.4.1, update
    Switch Patcher and re-apply **OpenPak + HOC** so the matching clock module is installed.

After reboot, use your regular hekate CFW launch entry (emuMMC or sysMMC). The **More configs**
entries are for first installation. Other boot entries can also load external
modules on the same SD card. Disable HOC before changing firmware or booting
another system.

Select **OpenPak** or **Nintendo** and reboot to remove the managed components.
Clock profiles stay in place. The patcher keeps previous HOC and `sys-clk` files
inactive in `/switch/openpak/system/hoc/` with the suffix `.original` — they are
not re-enabled automatically, so restore them or reinstall `sys-clk` from its
official GitHub release if you want standard `sys-clk` back after leaving HOC.
See [Loader conflicts and recovery](../troubleshooting.md#switch-loader-conflicts).

**Tuning import is experimental in v0.3.44.** Version
0.3.43 keeps clock profiles and parks the old Loader, but starts with the
bundled tuning. If your old Loader prevents boot, keep the working SD intact.
On a spare emuMMC card, place a copy at `/switch/openpak/hoc-import.kip`
outside the boot paths. Start with standard OpenPak on official Atmosphère
1.12.3 and confirm it boots before trying HOC.

When enabling HOC, the patcher checks the offline copy first, then
`/atmosphere/kips/hoc.kip`, then the parked `hoc.kip.original`. If HOC is
already active, switch to standard OpenPak and reboot first. Review the
source and the counts of settings that differ from the bundled defaults.
Press **Y** to import, **X** to use bundled settings or **B** to cancel.

Supported sources include the original Horizon-OC 2.5.0, 2.5.1, 2.6.0-rel,
2.6.1 and 2.6.2 release binaries with changes confined to the supported
RAM timings, latencies, voltages, CPU/GPU undervolts, clocks and modes.
Custom builds, edits to SoC voltage tables or fine-tuning fields, and values
outside the import limits can prevent import. The patcher keeps the original
file. A successful preview cannot predict boot or stability on your hardware.

### 3. Select OpenPak

Move to **OpenPak** and press **A**. The tool writes everything at once; this takes a few
seconds. Success is the message *"OpenPak selected. Reboot to apply?"* (or *"OpenPak setup
updated. Reboot to apply?"* if OpenPak was already active), the pill turning to **OPENPAK**
(green), and the footer changing to **A** Reboot now and **B** Later.

Below the message you may see notes:

- *"Album now opens the Album — hold R on Album for the Homebrew Menu"*: expected.
- *"Save Data Cloud not set up: dump prod.keys with Lockpick_RCM to sdmc:/switch/prod.keys and re-apply."* (or asking for `ksp-retail-modulus.bin` on older builds): **OpenPak is still enabled** — online play, friends, News and the OpenPak eShop all work after you reboot (you do not need to downgrade). Only Save Data Cloud was skipped; see [Cloud saves](#cloud-saves) to set it up.
- *"Store titles will not launch: /atmosphere/kips/&lt;file&gt; replaces OpenPak's Loader."*: a
  Loader module of your own is in the way (see [known limits](#known-limits)).

If something fails, the line reads *"Failed: &lt;reason&gt;"* and the tool offers to send a
report.

!!! note "Screenshot coming"
    "OpenPak selected. Reboot to apply?" with the reboot prompt.

### 4. Reboot

Press **A** (Reboot now). The console restarts through hekate into OpenPak's boot package. The
HOME menu looks as usual; the eShop icon now opens OpenPak's eShop.

### 5. Link your user

Open **System Settings → Users**, pick your user and choose **Link Nintendo Account**. Instead
of Nintendo's page, an **OpenPak** page with a QR code appears. Scan it with your phone and sign
in with your OpenPak account — the console then reveals a six-digit code to enter on your phone
before you approve the link on the console. If you can't scan the QR code, open
`link.openpak.org/link` on your phone and choose **Show code** on the Switch, or use
**No phone? Sign in here instead** directly on the console
([details](../account.md#linking-a-switch)).

Success: the user page shows the account as linked, and the link appears in your account on
[openpak.org](https://openpak.org).

!!! note "Screenshot coming"
    The OpenPak link page with its QR code.

### 6. You are online

- Your **Friend List** (from your user icon on the HOME menu) loads instead of an error, and
  friends on OpenPak show up with their online status.
- **News** shows OpenPak's channels.
- **OpenPak eShop** lets you install free homebrew apps either onto your **HOME menu** or
  directly into your **Homebrew Menu** (for apps that support both), as well as update or remove
  Homebrew Menu installs right from the eShop.
- A game that OpenPak serves goes online with its normal menus. Games OpenPak does not serve
  yet fail to connect, as they would with no internet.

!!! note "Screenshot coming"
    The Friend List loaded on OpenPak.

If a step looks different, see [troubleshooting](../troubleshooting.md).

## What it changes

Selecting OpenPak:

- saves existing `default.txt` and `emummc.txt` in `/atmosphere/hosts/` as `.txt.bak` files
  and writes only OpenPak rules to the active files. Since v0.3.41, the patcher also moves
  `sysmmc.txt` and `emummc_*.txt` aside with the same `.bak` suffix. Reapplying OpenPak
  keeps the original backups. Selecting **Nintendo** restores them.
- installs the OpenPak certificate authority so the console trusts OpenPak's servers;
- builds a separate OpenPak boot file alongside your original Atmosphère install and sets up
  Hekate according to your wizard choice (Launch menu with Auto Boot, Launch menu only, or
  **More configs** only) without editing any of your existing Hekate buttons;
- generates a unique per-console fallback client certificate under `/switch/openpak/system/` (copied to `/atmosphere/config/openpak/` while OpenPak is active) so consoles with Exosphère blanking (`blank_prodinfo_emummc=1`), Incognito, or a rebuilt PRODINFO can sign in without editing `/exosphere.ini` (see [Exosphère & serial number blanking](#exosphere-serial-number-blanking));
- installs OpenPak's News channels and the patches that let the console's News read them;
- on [supported cloud save firmware](#cloud-saves), lets Save Data Cloud accept OpenPak's save keys once your console's save key is prepared on the SD card (see [Cloud saves](#cloud-saves));
- installs one small data-only patch for **Crash Team Racing Nitro-Fueled**, which checks a
  key inside the game itself that no console-level change can reach. It is the only game
  patch OpenPak ships, and it is removed when you select Nintendo.

**Keep both `/switch/openpak/system` and the backups in `/atmosphere/hosts/` while OpenPak is enabled.**

!!! info "A console on OpenPak reaches only OpenPak"
    System updates, the vendor eShop, telemetry and every third-party service a game dials go
    to OpenPak. Services OpenPak does not answer yet simply fail to connect. Nothing reaches
    the vendor while OpenPak is selected.

### Exosphère & serial number blanking

Starting with **OpenPak Switch Patcher v0.4.0**, you can leave Exosphère PRODINFO blanking (`blank_prodinfo_emummc=1` or `blank_prodinfo_sysmmc=1` in `/exosphere.ini`), Incognito, or a rebuilt/stripped `PRODINFO` active on either emuMMC or sysMMC — you no longer need to expose your real serial number or edit `/exosphere.ini` to sign in on OpenPak.

- **OpenPak mode:** Switch Patcher generates a unique fallback client certificate for your console and saves it in `/switch/openpak/system/` (with an active copy in `/atmosphere/config/openpak/`). OpenPak's boot package (`package3-openpak`) uses that fallback certificate **only** when the console's own device certificate is unavailable (`2123-0011`) and **only** for OpenPak services (any non-OpenPak service still stays blocked with `2123-0011`).
- **Unblanked consoles:** If your emuMMC or sysMMC has a normal `PRODINFO`, the console keeps using its hardware device certificate unchanged.
- **Nintendo mode:** Removes the active copy from `/atmosphere/config/openpak/` while keeping your console's saved fallback certificate in `/switch/openpak/system/` so switching back to OpenPak preserves the same console identity.
- **`/exosphere.ini` is never modified** by v0.4.0+ (`blank_prodinfo_emummc` and `blank_prodinfo_sysmmc` are left untouched; consoles upgrading from v0.3.x still have `blank_prodinfo_emummc=1` restored when switching back to Nintendo if an earlier backup exists).

## Switch back to Nintendo

Open OpenPak Switch Patcher, select **Nintendo**, and accept the reboot after it succeeds.
The patcher restores the saved settings and leaves the inactive boot package on the card.
If it detects a conflict, follow the [SD card checks](switch-inspector.md) before retrying.

### Recovery using a PC SD-card reader

If the Switch will not boot into the HOME menu so you can open Switch Patcher (for example after an
interrupted write or unsupported firmware update):

1. Power off the console and put the microSD card in a PC.
2. Copy `/switch/openpak/system`, `/bootloader` and `/atmosphere/hosts` to your PC before editing.
3. Use **OpenPak SD Tool** on PC (**Recover SD → Remove OpenPak entry from hekate_ipl.ini**), or
   open `/bootloader/hekate_ipl.ini` and delete only the `# OpenPak start` … `# OpenPak end`
   block (and set `autoboot=0` if Auto Boot was enabled). If you are recovering from an older
   Switch Patcher build that saved `/switch/openpak/system/boot.original`, you can restore that
   copy instead. Move `atmosphere/package3-openpak` and `bootloader/ini/openpak.ini` off the card.
4. In `/atmosphere/hosts/`, restore each patcher backup by removing its final `.bak` suffix.
   For example, `default.txt.bak` replaces `default.txt`. Check `emummc.txt.bak`,
   `sysmmc.txt.bak` and `emummc_*.txt.bak` too. Leave unrelated backups alone.

    - If no backup exists for `default.txt` or `emummc.txt` and it contains only OpenPak rules,
      move that file off the card.
    - For v0.3.40 or earlier with mixed rules and no backup, remove only the marked OpenPak
      block and strip the `#openpak-off#` prefix from rules the patcher disabled.

5. Reinsert the SD card and boot your normal hekate entry.

!!! warning "Before a firmware update"
    Select **Nintendo** before you update the console's firmware, then update, then select
    OpenPak again once the new firmware is supported. If you forget, hekate may stop at
    *Failed to apply 'openpak_ksp'*; press POWER to continue booting, then select Nintendo.
    On an unsupported firmware OpenPak Switch Patcher warns you at launch; you can still select Nintendo to start recovery.

## Cloud saves

On firmware **23.0.0, 23.0.1, 23.5.0 or 23.6.0**, the console's own **Save Data Cloud** screen can back up
to OpenPak. Setting this up is **optional**: if you skip it, OpenPak still works normally after you
reboot (online play, Friend List, News and the OpenPak eShop do not need it, and you do not need
to downgrade).

Because OpenPak does not distribute Nintendo's firmware files, hekate needs the save key from
**your own** console's firmware before enabling Save Data Cloud. **OpenPak Switch Patcher
extracts and caches this key automatically right on your Switch** when your dumped console keys
are on the SD card.

### Setting up Save Data Cloud (on your console)

1. Dump your console keys with a current **Lockpick_RCM** so `sdmc:/switch/prod.keys` is on your SD
   card. *(If you see a message asking for `ksp-retail-modulus.bin`, update **OpenPak Switch Patcher**
   from the OpenPak eShop after rebooting.)*
2. Open **OpenPak Switch Patcher**, select **OpenPak**, and reboot through the hekate entry for
   the system OpenPak runs on. Switch Patcher reads the save key directly from your Switch's own
   firmware using `prod.keys` and saves it automatically for future boots.

!!! note "Safety check at boot"
    hekate verifies the saved key against your console's firmware at every boot before enabling
    Save Data Cloud. If it does not match your firmware, hekate skips it safely rather than
    risking system files.

See [cloud saves](../cloud-saves.md) for managing your uploaded saves.

## OpenPak eShop: HOME Menu (NSP) vs Homebrew Menu (NRO)

[Browse the OpenPak eShop catalogue](https://openpak.org/eshop) to search for
Switch apps, check the latest version and read available release notes. Pakka’s
eShop updates in Community link directly to the featured apps. Install or update
an app from the OpenPak eShop on your Switch.

Starting with **OpenPak Switch Patcher v0.6.1**, you can choose how to install supported homebrew
apps right from the **OpenPak eShop**:

- **HOME Menu (NSP):** Installs the app as a regular tile on your Switch HOME menu. It launches
  directly with full console memory (best for emulators and larger games), receives regular
  software update prompts, and can be deleted from the HOME menu like any other title.
- **Homebrew Menu (NRO):** Installs the app directly onto your SD card (`/switch/...`) so it
  appears inside the **Homebrew Menu** without adding a tile to your HOME menu. You can also
  update or remove Homebrew Menu installs directly from the OpenPak eShop (your saved settings
  and config files stay intact when updating or removing).

!!! tip "Memory tip for Homebrew Menu apps"
    Apps launched from the Album open in applet mode with less memory. For emulators or
    memory-heavy homebrew installed to the Homebrew Menu, hold **R** while launching any game to
    open the Homebrew Menu with full memory—or choose **Install to HOME Menu (NSP)** instead.

To enable Homebrew Menu installs on an existing setup, update **OpenPak Switch Patcher** to
**v0.6.1** (or newer) from the OpenPak eShop, open it, re-apply **OpenPak**, and reboot. Older
setups automatically keep the Homebrew Menu button disabled while HOME Menu installs continue
working normally.

!!! info "Background system modules are not distributed on the OpenPak eShop"
    For console safety, the OpenPak eShop does not install background system modules or boot
    files under `/atmosphere/`. Tools that depend on a background module (such as `sys-clk`,
    `SysDVR`, `sys-con`, `ldn_mitm`, `uLaunch`, or overlay loaders) should be installed directly
    from their official GitHub releases instead.

## Updates and failure reports

- New versions of OpenPak Switch Patcher come from the **OpenPak eShop**: the console offers
  the update like any other software update, or install it from the eShop's Updates section.
  The tool itself never downloads anything.
- Some OpenPak changes need you to re-apply: if the tool says *"OpenPak updated the Switch's
  network redirects. Re-apply OpenPak and reboot"*, select OpenPak again and reboot.
- If the tool fails, it saves a small report under `/switch/openpak/reports/` and asks before
  sending it (**A** send, **B** don't, **X** always, **Y** never). Reports carry the versions,
  what was being done and the error text; no account token or console identifier.

## Known limits

- Presence, invitations, matchmaking and direct player connections are partial; joining a game from an
  invitation does not always work yet.
- [Switch parental controls](../app.md#switch-parental-controls) apply on the console after it syncs.
  **Show alarm** lets play continue. Choose **Suspend software** to pause the game at the limit.
  These settings do not control Discord or OpenPak Community chat.
- Only the firmware versions listed under [What you need](#what-you-need) are supported.
- An unmanaged Loader can stop eShop titles from launching. Before enabling
  HOC, remove other Loader overrides and manual `kip1=atmosphere/kips/hoc.kip`
  lines from your own launch configuration. Back up your files first.

Problems: see [troubleshooting](../troubleshooting.md), or report them at
[OpenPak Switch Patcher issues](https://github.com/openpak/switch-patcher/issues).
