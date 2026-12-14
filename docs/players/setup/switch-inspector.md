# Switch SD card checks

Find **OpenPak SD Inspector (Beta)** in the OpenPak eShop under **Tools** and
launch it from HOME. If you cannot reach the shop, download the
[standalone beta NRO](https://github.com/openpak/switch-patcher/releases/download/sd-inspector-0.1.0-beta/OpenPak-SD-Inspector.nro),
copy it to the SD card's `/switch/` directory and launch it from hbmenu.

This is a separate offline app. Physical Switch testing is pending. The inspector
reads setup files and shows what to check. It never removes files, changes network
settings or uploads a report. A clean scan cannot verify a working network or boot.

Use **Up/Down** to select a check, **A** to scan again and **+** to exit.
Start with any problems marked **Fix**. **Review** means you should check ownership
or configuration before changing anything. Use Switch Patcher for actual repairs.

Power off the Switch before removing its SD card. Before changing a file, copy it
and the entire `/switch/openpak/system` folder to a PC. Keep the originals until
you have tested both network selections. Keep emuMMC isolated from Nintendo.

## Reading the results

The inspector checks the firmware, both package files, Hekate entries, the
certificate overlay, Loader overrides, hosts rules and profiles, and emuMMC
blanking. A hosts check can spot extra rules and incomplete blocks. It cannot
establish your NAT type. For connection errors, try the
[network checks](../troubleshooting.md#switch-nat-type-f) before removing anything.

If the inspector identifies a Loader override, back up the named KIP and
check what depends on it. Do not remove the entire KIP directory. For sign-in
error `2123-0011`, read about [emuMMC blanking](switch.md#exosphere-serial-number-blanking)
before making changes. Leave sysMMC settings alone.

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
`pkg3=atmosphere/package3` or `fss0=atmosphere/package3`. With Switch Patcher v0.3.41, use the lower-case path shown above
without a leading slash. The inspector and recovery test build also recognize
mixed case and a leading slash. A payload-only entry does not qualify.
Keep the file below 64 KiB with room for the added suffixes.

The recovery test build preserves edits to ordinary settings in the leading `[config]`
section when the launch entries still match the saved original or managed copy.
On v0.3.41 even a menu edit can trigger a conflict. Back up your current file. Compare it with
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
