# What OpenPak is

OpenPak is a community-run online network for game consoles whose official online services
have closed or are closing. Your console (or an OpenPak emulator) is pointed at OpenPak instead
of the vendor's servers. The console keeps running its own firmware and your own games; only
the servers on the other end are replaced.

With one OpenPak account you get:

- **One account for every console.** Register once on [openpak.org](https://openpak.org), then
  link consoles and emulators to it. Every linked device is listed and can be revoked.
- **Friends that follow you.** Share a friend code, send and accept requests, chat and block.
  The friend list is one list across every OpenPak platform.
- **Online play** in the games OpenPak has a server for.
- **Cloud saves** for supported consoles and emulators.
- **A companion app** for your account, friends, invitations and saves on your phone.

OpenPak's servers are free software (AGPL-3.0). Nothing depends on a vendor staying online.

## What works today

OpenPak is in **public alpha**. The public alpha covers **Nintendo Switch hardware** and the
**Harbor** Switch emulator (Windows, macOS, Linux and Android). Start with
[Start here](start-here.md) for the supported setup, download and recovery journey.

All other platforms below are **visible development tracks**: they are **not in the public alpha**
and will be promoted independently after their own acceptance. The live per-feature list at
[openpak.org/features](https://openpak.org/features) always wins over this summary.

| Platform | Track | Notes |
| --- | --- | --- |
| **Nintendo Switch** | **Public alpha** | Accounts, console link, friends, Nintendo Switch Online check, avatars and console sign-in work. Presence, invitations, matchmaking, direct player connections and cloud saves are partial. News is alpha. |
| Wii U | Development track (not in alpha) | Accounts, friends and NAT check. Miiverse, SpotPass and eShop are alpha. OpenPak Wii U Patcher has not been verified on a real console yet. |
| 3DS | Development track (not in alpha) | As for Wii U. OpenPak 3DS Patcher is alpha. |
| Wii | Development track (not in alpha) | Nintendo Wi-Fi Connection. OpenPak Wii Patcher has not been verified on a real console yet. |
| DS | Development track (not in alpha) | Nintendo Wi-Fi Connection. [Install OpenPak DS Patcher](setup/ds.md) on your flashcart or SD card. |
| Xbox (original) | Development track (not in alpha) | Services run and Berth signs in to the dashboard; no real console or online game verified. |
| Xbox 360 | Development track (not in alpha) | Services run and Wharf signs in to the dashboard; no real console or online game verified. |
| PlayStation 3 | Development track (not in alpha) | Services run and Pier signs in; no real console or online game verified. |
| PlayStation 4 | Development track (not in alpha) | Early work only. Nothing to set up yet. |
| PSP, PS2, PS Vita, PS5, Xbox One | Planned | Nothing to set up yet. |

## Which games work

**Research and running game servers are separate from verified online play.**

Every game OpenPak tracks is listed at [openpak.org/titles](https://openpak.org/titles), and
observed multiplayer test results (exact game versions, clients, dates and remaining limits) are
recorded in [Verified titles](../contributors/verified-titles.md).

| State | Meaning |
| --- | --- |
| **Live** | Served and played online on real hardware or verified multi-machine runs (check the title's notes for exact tested modes and remaining gaps). |
| **Beta** | Server running, but full online play is not yet verified on real hardware. |
| **Alpha / Research** | Being investigated or brought up. Not a supported alpha game, even if a server is running. |
| **Requestable** | No server yet. You can ask for it on the titles page. |

Check [openpak.org/titles](https://openpak.org/titles) and
[Verified titles](../contributors/verified-titles.md) for the exact versions tested before setting
up OpenPak for a specific game.

## Alpha caveats

- **Data may be reset.** Accounts, friend lists, console links and cloud saves can be reset or
  lost while the network is built. The site will say so before a planned reset.
- **No uptime promise or staffed support window.** OpenPak is a volunteer project with
  best-effort support and no guaranteed response times. Check
  [status.openpak.org](https://status.openpak.org) for outages.
- **Partial features are partial.** A game that starts online is not proof that every mode
  works. Game invitations are delivered, but joining a game from one does not always work yet.
- **Parental controls are not enforced.** On Switch, chat and communication restrictions are not enforced during alpha. See [privacy, usage and support](privacy.md#parental-controls-and-moderation-limits).
- **Bans by the vendor are possible.** Read [before you start](before-you-start.md).
- **You must be at least 16** to create an account.

## Next steps

1. Follow [Start here](start-here.md) for the Switch hardware or Harbor public-alpha journey.
2. Read [before you start](before-you-start.md) and [create your account](account.md).
3. Browse [setup guides](setup/index.md) for all platforms (including development tracks).
