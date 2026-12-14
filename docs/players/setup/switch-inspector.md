# Switch SD card checks

**OpenPak SD Inspector (Beta)** is a separate, offline Switch app. Once installed,
open it from HOME or launch `OpenPak-SD-Inspector.nro` from hbmenu. The inspector
reads setup files and shows what to check. It never removes files, changes network
settings or uploads a report. A clean scan cannot verify a working network or boot.

Use **Up/Down** to select a check, **A** to scan again and **+** to exit.
Start with any problems marked **Fix**. **Review** means you should check ownership
or configuration before changing anything. Use Switch Patcher for actual repairs.

Power off the Switch before removing its SD card. Before changing a file, copy it
and the entire `/switch/openpak/system` folder to a PC. Keep the originals until
you have tested both network selections. Keep emuMMC isolated from Nintendo.

## Atmosphère package

Switch Patcher checks the actual file at `/atmosphere/package3`. The version in
System Settings describes the running software and can differ from the SD card.
Use the official Atmosphère 1.12.3 build `5a18bc2f0` described in the
[Switch setup guide](switch.md#what-you-need). Leave the stock file in place.
Never rename `package3-openpak` over it.

A wrong size, older version or unknown file means you should check your SD card
and restore the official release. If verification succeeds but rebuilding fails,
restart the patcher from HOME in full memory mode. Reinstall the patcher if its
own files are missing.

## Hekate configuration

Check `/bootloader/hekate_ipl.ini` for a launch entry containing
`pkg3=atmosphere/package3` or `fss0=atmosphere/package3`. The patcher also accepts
a leading slash and mixed case in the path. A payload-only entry does not qualify.
Keep the file below 64 KiB with room for the added suffixes.

The patcher preserves edits to ordinary settings in the leading `[config]`
section when the launch entries still match the saved original or managed copy.
If a conflict remains, back up your current file. Compare it with
`/switch/openpak/system/boot.original` and `boot.managed`. If the managed copy
matches your intended boot setup, restore that copy to `/bootloader/hekate_ipl.ini`
and retry **Nintendo**. Reapply your own edits after a successful restore.
If unsure which entry boots your emuMMC, stop and ask for help.

## Certificate overlay

If another tool changed the certificate overlay, keep a copy of the current
`/atmosphere/contents/0100000000000800/romfs/ssl_TrustedCerts.bdf`.
Use that tool to undo its change before retrying **Nintendo**. Keep the patcher's
backup files intact. If the console cannot boot, follow the
[SD card recovery guide](switch.md#recovery-using-a-pc-sd-card-reader).
