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
Use the official Atmosphère 1.12.3 release described in the
[Switch setup guide](switch.md#what-you-need). Leave the stock file in place.
Never rename `package3-openpak` over it.

A wrong size, older version or unknown file means you should check your SD card
and restore the official release. If verification succeeds but rebuilding fails,
restart the patcher from HOME in full memory mode. Reinstall the patcher if its
own files are missing.

## Hekate configuration

Switch Patcher never requires modifying your existing Hekate Launch entries. You can either let
Switch Patcher append a separate OpenPak entry to `/bootloader/hekate_ipl.ini` (with or without
Auto Boot) or choose **More configs only**, which uses `/bootloader/ini/openpak.ini` and leaves
`hekate_ipl.ini` completely untouched.

The inspector checks that `/bootloader/ini/openpak.ini` or `/bootloader/hekate_ipl.ini` is
readable, free of corrupt characters, and under 64 KiB. Custom entries (such as `fusee.bin`,
Android, Linux, or custom CFW packs) are never flagged as conflicts. If you are recovering an
older Switch Patcher setup that saved `/switch/openpak/system/boot.original`, **OpenPak SD
Tool** on PC can still restore it offline.

## Certificate overlay

If another tool changed your Switch's certificate overlay, back up your SD card first,
then use that tool to undo its certificate change (or restore your SD backup) before
retrying **Nintendo**. Keep the patcher's backup files intact. If the console cannot boot,
follow the [SD card recovery guide](switch.md#recovery-using-a-pc-sd-card-reader).
