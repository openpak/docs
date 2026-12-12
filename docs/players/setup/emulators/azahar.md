# Azahar for OpenPak (3DS)

A fork of Azahar that points the emulated console's HTTP traffic at OpenPak and adds the
shared OpenPak sign-in, menu and cloud saves.

## Status

**Not ready yet.** None of it has been run against a game. This fork is transitional: a
successor is planned, and no build is advertised from it until then.

## Downloads

There is no public download: no tagged release and no nightly build exist for this fork.
It can be built from source from [github.com/openpak/azahar](https://github.com/openpak/azahar).

## Keys and system files

Azahar for OpenPak builds with built-in keyblobs and default client certificates disabled. Before
connecting, supply your own 3DS console's dumped NAND system archives (including `ClCertA` for TLS
client certificates) and `keys.txt` in Azahar's `sysdata` user directory.

## Sign in to OpenPak

1. Sign in from the **OpenPak** menu (left of Help).
2. Turn on the connection under **Configure → General → OpenPak**. It cannot be changed while a
   game runs.

## Known limits

- Azahar does not emulate NEX, so friends and online play are not available in it; it covers
  the account and content side only.
- The fork retires once its successor lands.

Issues: [github.com/openpak/azahar/issues](https://github.com/openpak/azahar/issues). Say which
build you used (release or nightly) and what you saw.
