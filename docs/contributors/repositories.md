# Repositories

OpenPak is not a monorepo. **Every service is its own repository** under
[github.com/openpak](https://github.com/openpak), with its own README, changelog, tests, image
and releases. A change that spans services is one pull request per repository.

!!! note
    During the alpha some repositories are still private. They are opened as they get ready;
    if a link here returns a 404, that repository is not public yet.

## Finding a repository by topic

Every repository is tagged with GitHub topics, by platform and by kind.

**Platform:**
[`switch`](https://github.com/orgs/openpak/repositories?q=topic%3Aswitch) ·
[`wiiu`](https://github.com/orgs/openpak/repositories?q=topic%3Awiiu) ·
[`3ds`](https://github.com/orgs/openpak/repositories?q=topic%3A3ds) ·
[`wii`](https://github.com/orgs/openpak/repositories?q=topic%3Awii) ·
[`ds`](https://github.com/orgs/openpak/repositories?q=topic%3Ads) ·
[`xbox`](https://github.com/orgs/openpak/repositories?q=topic%3Axbox) ·
[`xbox360`](https://github.com/orgs/openpak/repositories?q=topic%3Axbox360) ·
[`ps3`](https://github.com/orgs/openpak/repositories?q=topic%3Aps3) ·
[`core`](https://github.com/orgs/openpak/repositories?q=topic%3Acore) (shared by every console) ·
[`multi-platform`](https://github.com/orgs/openpak/repositories?q=topic%3Amulti-platform)

**Kind:**
[`infra`](https://github.com/orgs/openpak/repositories?q=topic%3Ainfra) (network services) ·
[`game-server`](https://github.com/orgs/openpak/repositories?q=topic%3Agame-server) ·
[`client`](https://github.com/orgs/openpak/repositories?q=topic%3Aclient) (what runs on the console or your phone) ·
[`emulator`](https://github.com/orgs/openpak/repositories?q=topic%3Aemulator) ·
[`tool`](https://github.com/orgs/openpak/repositories?q=topic%3Atool) ·
[`library`](https://github.com/orgs/openpak/repositories?q=topic%3Alibrary) ·
[`docs`](https://github.com/orgs/openpak/repositories?q=topic%3Adocs)

## Naming and maturity

Repository names say which family they belong to. OpenPak keeps repository, Go module and
container image names stable to avoid breaking imports and release URLs, while using readable
product names in documentation and UI.

| Prefix | Family |
| --- | --- |
| `nx-` | Switch infrastructure |
| `nn-` | Wii U and 3DS infrastructure, plus shared `nn-nncs` (NAT check for Wii U, 3DS and Switch) |
| `wfc-` | Wii and DS Nintendo Wi-Fi Connection services |
| `np-` | PlayStation 3 infrastructure |
| `ps4-`, `ps5-` | PlayStation 4 and PlayStation 5 infrastructure (development track) |
| `x360-` | Xbox 360 infrastructure |
| `xb-` | Original Xbox infrastructure |
| no prefix | core services (`account`, `website`, `saves`, `chat`, `connectivity`, `status`, ...), shared game-server hosts (`switch-nex`, `npln`, `nex`, ...), clients (`app`, the `*-patcher` repositories such as `switch-patcher`) and emulators |

New Xbox and Xbox 360 service names follow the names the console's own firmware uses.

Every active repository falls into one of three tracks:

- **Public alpha (active):** Core services, Switch infrastructure/game servers, `switch-patcher`,
  `harbor`, `app`, and `docs`.
- **Visible development track (experimental):** Wii U/3DS, Wii/DS, Xbox, Xbox 360, PS3/PS4/PS5,
  and per-publisher/research game servers. Source is developed in the open, but these are not
  supported public-alpha paths yet.
- **Retired / archived:** Superseded repositories kept read-only (or retired) with a successor
  notice pointing at the active replacement below.

## Good places to start

See [Repository quickstarts](quickstarts.md) for exact build and test commands, and the
[Contributor backlog](backlog.md) for bounded starter issues.

| Repository | What it is |
| --- | --- |
| [`account`](https://github.com/openpak/account) | The console-agnostic account, friends, presence and moderation core. |
| [`website`](https://github.com/openpak/website) | `openpak.org`, the account portal, title catalogue, help tickets and mobile API. |
| [`nx-baas`](https://github.com/openpak/nx-baas) | The Switch account, device-auth and linking adapter. |
| [`switch-nex`](https://github.com/openpak/switch-nex) | The Switch NEX/PRUDP game-server host. |
| [`npln`](https://github.com/openpak/npln) | The Switch NPLN game-server host. |
| [`nex`](https://github.com/openpak/nex) | The Wii U and 3DS NEX/PRUDP game-server host (development track). |
| [`open-smash`](https://github.com/openpak/open-smash) | OpenSmash (`smash.openpak.org`), the Shared Content catalogue for *Super Smash Bros. Ultimate*. |
| [`open-crossing`](https://github.com/openpak/open-crossing) | OpenCrossing (`crossing.openpak.org`), the Custom Designs, Dream Islands and Happy Home Network catalogue for *Animal Crossing: New Horizons*. |
| [`open-doom`](https://github.com/openpak/open-doom) | OpenDoom (`doom.openpak.org`), the community WAD mod portal and in-game Mods backend for *DOOM + DOOM II*. |
| [`wwhd-online`](https://github.com/openpak/wwhd-online) | Container packaging and read-only telemetry sidecar for *The Legend of Zelda: The Wind Waker HD* Recomp co-op (`wwhd-online-server`, development track). |
| [`app`](https://github.com/openpak/app) | OpenPak Companion for accounts and game features. Direct installs use `org.openpak.openpak`. The store and F-Droid candidate use `org.openpak.companion`. The F-Droid recipe lives in `fdroid/` on the source-only candidate tag. |
| `staff` | OpenPak Staff for support tickets, bug reports, Pakka administration and moderation. Android package `org.openpak.staff`. |
| [`community-mobile`](https://github.com/openpak/community-mobile) | OpenPak Community for messages, channels and announcements. Android package `org.openpak.community`. The F-Droid candidate recipe is in `tool/fdroid/`. |
| [`community-desktop`](https://github.com/openpak/community-desktop) | OpenPak Community desktop source changes and native Windows and macOS builds. Check the [packaged app results](https://github.com/openpak/community-desktop/actions/workflows/smoke.yml) for launch, close, tray and quit tests on each architecture. Preview builds are for testing and have no publisher signature. |
| `discord` | Discord extension pilot for game roles, events, finding players and reports. |
| [`switch-patcher`](https://github.com/openpak/switch-patcher) | OpenPak Switch Patcher (NSP). |
| [`switch-rewards`](https://github.com/openpak/switch-rewards) | Native Nintendo Switch Library Applet for OpenPak Rewards (Borealis + `deko3d`, GameShare slot `0100000000001048`, bundled by `switch-patcher`). |
| [`sd-tool`](https://github.com/openpak/sd-tool) | OpenPak SD Tool — standalone native Rust SD card analyzer, stager, and offline PC recovery utility. |
| [`switch-stream`](https://github.com/openpak/switch-stream) | Switch live streaming sysmodule (`openpak-streamd`) and Tesla/Ultrahand overlay (`openpak-stream.ovl`). |
| [`harbor`](https://github.com/openpak/harbor) | OpenPak's Switch emulator (built on Eden). |
| [`wiiu-patcher`](https://github.com/openpak/wiiu-patcher), [`3ds-patcher`](https://github.com/openpak/3ds-patcher), [`wii-patcher`](https://github.com/openpak/wii-patcher), [`ds-patcher`](https://github.com/openpak/ds-patcher) | Console patchers for Wii U, 3DS, Wii and DS (development track). |
| [`ps3-patcher`](https://github.com/openpak/ps3-patcher), [`x360-patcher`](https://github.com/openpak/x360-patcher) | Console patchers for PlayStation 3 and Xbox 360 (development track; not in public alpha). |
| [`xbox-patcher`](https://github.com/openpak/xbox-patcher) | Placeholder for the original Xbox patcher (not available yet). |
| [`docs`](https://github.com/openpak/docs) | This documentation site (`docs.openpak.org`). |

## Retired and superseded projects

Do not install, build or file new issues against retired repositories. Use their active
successors instead:

| Retired / archived name | Disposition | Active successor |
| --- | --- | --- |
| Retired Switch emulator forks (`ryujinx`, `citron`, old `eden` builds) | Retired / archived | [`harbor`](https://github.com/openpak/harbor) — OpenPak's independent Switch emulator fork based on Eden |
| Retired Wii U emulator fork (`cemu`) | Retired / archived | [`quay`](https://github.com/openpak/quay) — OpenPak's renamed Wii U emulator fork based on Cemu |
| Retired Wii emulator fork (`dolphin`) | Retired / archived | [`marina`](https://github.com/openpak/marina) — OpenPak's Wii emulator fork based on Dolphin |
| `nat-check` | Folded in / retired | [`nn-nncs`](https://github.com/openpak/nn-nncs) — serves NAT check for Wii U, 3DS and Switch |
| `openpak-nro` | Superseded / retired | [`switch-patcher`](https://github.com/openpak/switch-patcher) — OpenPak Switch Patcher NSP (the old repo survives only as a retired self-update channel) |
| `nn-wfc` | Archived / split | Independent `wfc-*` services (`wfc-nas`, `wfc-gpcm`, `wfc-gpsp`, `wfc-qr2`, `wfc-natneg`, `wfc-serverbrowser`, `wfc-gamestats`, `wfc-sake`, `wfc-dls`, `wfc-race`, `wfc-api`, `wfc-common`) |
| `wfc-content` | Archived / split | Independent [`wfc-sake`](https://github.com/openpak/wfc-sake) and [`wfc-race`](https://github.com/openpak/wfc-race) repositories |
| `xbox-live` | Archived (public evaluation base) | Independent `xb-*` services (`xb-account`, `xb-auth`, `xb-gateway`, `xb-social`, etc.) |

## Teams

Maintainers are organised in GitHub teams that match the families: **core**, **switch**,
**wiiu-3ds**, **wii-ds**, **ps3**, **xbox**, **xbox360**, **clients** and **emulators**, plus
reviewer and maintainer teams. Pull requests are reviewed by the team that owns the repository.

## Forks and upstream attribution

Several repositories are forks of other projects: the Wii U, 3DS and Wii/DS services and
clients build on [Pretendo Network](https://github.com/PretendoNetwork) and
[WiiLink](https://github.com/WiiLink24), and every emulator is a fork of an upstream emulator
(Harbor ← Eden, Quay ← Cemu, Marina ← Dolphin, Azahar ← Azahar, melonDS ← melonDS, Wharf ← Xenia
Edge, Berth ← xemu, Pier ← RPCS3). Forks keep their upstream licence and credits. Report
OpenPak-fork problems to the OpenPak repository, and general upstream problems upstream. Inherited
upstream badges, downloads or funding links are not OpenPak releases or donations.

## Releases and CI

Pull-request checks run with minimal read-only permissions and require no organisation secrets, so
contributors can open PRs from forks cleanly. Release builds and container publications are
restricted to protected release workflows triggered by maintainer pushes to `main` (which publish
`:latest` and `:sha-<short>`) or version tags (`vX.Y.Z`, which also publish versioned tags). Run
the repository's clean-checkout tests (`GOWORK=off go test -race ./...` for Go) before opening a PR.
