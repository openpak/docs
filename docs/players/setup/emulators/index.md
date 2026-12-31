# Emulators

OpenPak keeps its own forks of emulators. They are OpenPak clients, not emulators with an
online mode bolted on: each emulator profile is signed in to its own OpenPak account, and the
firmware-first ones boot the console's real system software and reach OpenPak the way a real
console does.

For every emulator, **you supply everything copyrighted yourself, from your own console**:
keys, firmware, system files and your own games. OpenPak provides none of it, and no OpenPak
emulator ever downloads any.

| Emulator | Console | State |
| --- | --- | --- |
| [Harbor](harbor.md) | Switch | Alpha. Test builds published. |
| [Quay](quay.md) | Wii U | Early. Runs games; no online play tried. Release builds available. |
| [Marina](marina.md) | Wii (and GameCube through the Wii) | Early. Release builds available. |
| [Azahar for OpenPak](azahar.md) | 3DS | Early (experimental). Source builds only; online play unverified. |
| [melonDS for OpenPak](melonds.md) | DS | Transitional. Untested; no download. |
| [Wharf](wharf.md) | Xbox 360 | Alpha / Experimental. Dashboard sign-in works; test nightly. |
| [Berth](berth.md) | Xbox | Experimental. Dashboard sign-in works; no download. |
| [Pier](pier.md) | PlayStation 3 | Experimental. Sign-in works; test nightly. |

Each fork keeps its upstream licence and credits, and none of them is an official release of the
project it is based on. Report OpenPak-fork problems to the OpenPak repository, not upstream.
Inherited upstream badges, download links or funding links in upstream source trees do not
represent OpenPak releases or donations.

!!! note "Retired emulator forks"
    **Harbor** is OpenPak's only Switch emulator (replacing earlier retired Switch emulator forks),
    **Quay** replaces the earlier retired OpenPak Wii U emulator fork, and **Marina** replaces the
    earlier retired OpenPak Wii emulator fork. Do not install retired builds — see
    [retired and superseded projects](../../../contributors/repositories.md#retired-and-superseded-projects).

## Downloads: releases and nightly

Where an emulator has a public build, its GitHub releases page can have two kinds:

- **Releases** (`releases/latest`): tagged builds. Where one exists, start here.
- **Nightly**: a rolling pre-release tagged `nightly`, rebuilt automatically when the source
  changes. It is the newest code and has had no testing at all. Expect it to break.

A nightly build is not a sign that an emulator is ready: the state on each page is what has
actually been tested. Some emulators have no download at all yet; their page says so. Builds are test builds, signed with a test key where signing applies.

## Harbor (Switch)

Alpha: boots the Switch's own HOME menu and plays a few verified games online.
See [Harbor](harbor.md).

## Quay (Wii U)

Early: runs Wii U games, but no online play has been tried. See [Quay](quay.md).

## Marina (Wii)

Not ready yet. See [Marina](marina.md).

## Azahar for OpenPak (3DS)

Early (experimental): source builds support quick setup with no console files needed as well as optional setup using files from your own 3DS, with no download yet and live online play not verified. See [Azahar for OpenPak](azahar.md).

## melonDS for OpenPak (DS)

Not ready yet. See [melonDS for OpenPak](melonds.md).

## Wharf (Xbox 360)

Experimental: the dashboard signs in to OpenPak. No game has been played online. See [Wharf](wharf.md).

## Berth (Xbox)

Experimental: the dashboard signs in to OpenPak. No game has been played online. See [Berth](berth.md).

## Pier (PlayStation 3)

Experimental: sign-in and friends' presence work, online games do not yet. See [Pier](pier.md).

## Community-built emulators

Community members also maintain independent emulators with OpenPak support. These projects are
maintained separately from OpenPak — follow each project's own page for installation, setup and
bug reports. You still supply your own legally dumped firmware, keys and games.

| Emulator | Platforms | Author | Links |
| --- | --- | --- | --- |
| **LemoNX** | Switch (iPhone, iPad and Mac) | ltchipotle | [Releases](https://codeberg.org/ltchipotle/LemoNX.Binaries/releases) · [Website](https://ltchipotle.codeberg.page/LemoNX.Binaries/) |
| **Ryujinx-OpenPak** | Switch (Windows, Linux and macOS) | KKiiya | [Releases](https://github.com/KKiiya/Ryujinx-OpenPak/releases/latest) · [Project page](https://github.com/KKiiya/Ryujinx-OpenPak) |
| **Eden Harbor** | Switch (Android) | shulinbao | [Releases](https://github.com/shulinbao/eden-harbor/releases/latest) · [Project page](https://github.com/shulinbao/eden-harbor) |

Community-built apps and emulators are also listed at
[openpak.org/downloads](https://openpak.org/downloads#fam-community).

## Native ports (recomps)

OpenPak also supports approved native game ports ("recomps") that let you run your own legally
dumped copy of a game directly on Windows, macOS, Linux, Android or iOS and sign in with your
OpenPak account. Compatible native ports cross-play with real consoles and OpenPak emulators,
show up in friends' online status under their project name, and appear on
[openpak.org/titles](https://openpak.org/titles) as `<Project Name> (Recomp)` once registered.

Native ports are built and maintained independently by their own authors. Report graphics, setup
or build issues to the port's own project page, and never share pre-built game binaries or game
files. Port maintainers looking to integrate OpenPak can follow the
[Recomp & native-port API guide](../../../contributors/recomp-api.md).
