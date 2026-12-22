# Repository quickstarts

Each OpenPak service, client and emulator is an independent repository that builds and tests on
its own — without owner credentials, production access, or a monorepo checkout.

This page gives concrete quickstarts for the **active public-alpha repositories**, followed by
the shared README standard for every active repository. For general setup concepts see
[building and running](building.md); for ports see the [port plan](ports.md); for starter issues
see the [contributor backlog](backlog.md).

!!! note "Local development vs. production"
    Every command below runs locally against synthetic or throwaway test fixtures (`example.env`,
    local PostgreSQL, `GOWORK=off`). **Never** copy production secrets into `.env` or run
    integration/load tests against `openpak.org`.

## Core services (console-agnostic)

### `account` — account, friends, presence and moderation core

- **Repository:** [github.com/openpak/account](https://github.com/openpak/account) · **Maturity:** Active (public alpha) · **Licence:** AGPL-3.0-only
- **Role & limits:** Console-agnostic core (HTTP `20000`, internal gRPC `20001`, metrics `20002`). Must never import console-specific packages (enforced by a guard test).
- **Dependencies:** Go (`go.mod`, currently Go 1.26); PostgreSQL 18 for integration tests only.
- **Local setup:** `cp example.env .env`, replace placeholder secrets, run `go run ./cmd/account`.
- **Clean-checkout check (no credentials required):**
  ```sh
  GOWORK=off go vet ./...
  GOWORK=off go test -race ./...
  ```
  Optional DB integration check against a throwaway local Postgres:
  `GOWORK=off go test -tags integration -race -count=1 ./...`
- **Contracts & docs:** `docs/protocol.md`, `docs/deploy.md`, [Architecture](architecture.md).
- **Owner / triage:** `core` team · [Issues](https://github.com/openpak/account/issues)

### `website` — `openpak.org`, portal, title catalogue and public API

- **Repository:** [github.com/openpak/website](https://github.com/openpak/website) · **Maturity:** Active (public alpha) · **Licence:** AGPL-3.0-only
- **Role & limits:** Public site, account portal, help tickets, title catalogue, network profile (`/api/v1/network/profile`), OpenAPI 3.1 mobile API and admin pages (HTTP `20010`). Requires `account` only for live end-to-end runs; unit and template tests run standalone.
- **Dependencies:** Go (`go.mod`, currently Go 1.27); PostgreSQL 18 for integration tests only.
- **Local setup:** `cp example.env .env`, set `CORE_INTERNAL_KEY` to match local `account`, run `go run ./cmd/website`.
- **Clean-checkout check (no credentials required):**
  ```sh
  GOWORK=off go vet ./...
  GOWORK=off go test -race ./...
  ```
- **Contracts & docs:** `internal/i18n/` (UI & catalogue translations: `de`, `es`, `fr`, `it`, `pt-BR`), [Design](design.md), [Ports](ports.md).
- **Owner / triage:** `core` team · [Issues](https://github.com/openpak/website/issues)

### `saves` — cloud save storage and external-bucket index

- **Repository:** [github.com/openpak/saves](https://github.com/openpak/saves) · **Maturity:** Active (public alpha, partial) · **Licence:** AGPL-3.0-only
- **Role & limits:** Stores per-account save versions, allowances and encrypted external storage credentials (HTTP `20020`). Cross-client restore between Harbor and physical Switch is not yet verified.
- **Dependencies:** Go 1.26; local PostgreSQL / S3-compatible store only for full runtime or integration tests.
- **Local setup:** `cp example.env .env` and run `go run ./cmd/saves`.
- **Clean-checkout check:**
  ```sh
  GOWORK=off go vet ./...
  GOWORK=off go test -race ./...
  ```
- **Owner / triage:** `core` team · [Issues](https://github.com/openpak/saves/issues)

### `chat` — neutral direct messaging store

- **Repository:** [github.com/openpak/chat](https://github.com/openpak/chat) · **Maturity:** Active (public alpha) · **Licence:** AGPL-3.0-only
- **Role & limits:** Friends-only direct messages shared across website, app and consoles (HTTP `20130`). Enforces block/friendship checks via core.
- **Dependencies:** Go 1.26; PostgreSQL for integration tests.
- **Local setup:** `cp example.env .env` and run `go run ./cmd/chat`.
- **Clean-checkout check:**
  ```sh
  GOWORK=off go vet ./...
  GOWORK=off go test -race ./...
  ```
- **Owner / triage:** `core` team · [Issues](https://github.com/openpak/chat/issues)

### `connectivity` — multiplayer endpoint leases and relay allocation

- **Repository:** [github.com/openpak/connectivity](https://github.com/openpak/connectivity) · **Maturity:** Active (public alpha) · **Licence:** AGPL-3.0-only
- **Role & limits:** Issues time-bounded TURN/STUN credentials and tracks endpoint leases (HTTP `20150`). Works alongside `turn` (`coturn`); does not guarantee relay fallback for games whose client protocol lacks relay support.
- **Dependencies:** Go 1.26.
- **Clean-checkout check:**
  ```sh
  GOWORK=off go vet ./...
  GOWORK=off go test -race ./...
  ```
- **Owner / triage:** `core` team · [Issues](https://github.com/openpak/connectivity/issues)

### `nn-nncs` — shared NAT check server (Wii U, 3DS and Switch)

- **Repository:** [github.com/openpak/nn-nncs](https://github.com/openpak/nn-nncs) · **Maturity:** Active (public alpha) · **Licence:** Upstream fork licence (see `LICENSE`; Pretendo-derived; supersedes retired `nat-check`)
- **Role & limits:** Answers UDP NAT-check probes (`10025`, `10125`) across Nintendo platforms. Production NAT detection requires two distinct public IPv4 addresses.
- **Dependencies:** Node.js (LTS) and npm.
- **Local setup:** `cp example.env .env`, `npm ci`, `npm run build`.
- **Clean-checkout check:**
  ```sh
  npm ci
  npm run build
  ```
- **Owner / triage:** `core` / `wiiu-3ds` team · [Issues](https://github.com/openpak/nn-nncs/issues)

### `status` — independent status page and config generators

- **Repository:** [github.com/openpak/status](https://github.com/openpak/status) · **Maturity:** Active (public alpha) · **Licence:** AGPL-3.0-only
- **Role & limits:** Generates `status.openpak.org` checks (`cmd/gen-gatus`, `cmd/statuspage`) and the public [port plan](ports.md) (`cmd/gen-ports`). Designed to run off the primary server.
- **Dependencies:** Go 1.26.
- **Clean-checkout check:**
  ```sh
  GOWORK=off go vet ./...
  GOWORK=off go test -race ./...
  ```
- **Owner / triage:** `core` team · [Issues](https://github.com/openpak/status/issues)

Other active core services (`mods`, `news`, `voice`, `parental`, `rewards`, `turn`) follow the same
Go `GOWORK=off go vet ./... && GOWORK=off go test -race ./...` pattern and document their specific
settings in their own `README.md` and `example.env`.

### Offline Splatoon 3 festival packs

The [festival pack tool](https://github.com/openpak/news/tree/main/tools/s3fest)
in the News repository stages original resources for all four BCAT regions.
Use Python 3.14 and the Python `cryptography` package. From `tools/s3fest`,
run `python3 -m unittest` to check the tool with synthetic resources.

Keep the private NPLN definition separate from the dataset. The Pakka schedule
contains no keys. Offline verification checks the encrypted archives against
your input files. Test the event in an isolated Harbor environment before
publishing. The sample contains no playable festival content.

---

## Switch infrastructure and game servers

### `nx-common`, `nx-baas`, `nx-penne`, `nx-pctl`, `nx-bcat`, `nx-shop`

- **Repositories:**
  [`nx-common`](https://github.com/openpak/nx-common) (shared Switch library) ·
  [`nx-baas`](https://github.com/openpak/nx-baas) (accounts, device auth, linking, friends) ·
  [`nx-penne`](https://github.com/openpak/nx-penne) (push channel & invitations) ·
  [`nx-pctl`](https://github.com/openpak/nx-pctl) (Switch pairing, PIN and restriction sync, play activity) ·
  [`nx-bcat`](https://github.com/openpak/nx-bcat) (News & BCAT) ·
  [`nx-shop`](https://github.com/openpak/nx-shop) (native homebrew eShop)
- **Maturity:** Active (public alpha) · **Licence:** AGPL-3.0-only
- **Cross-repo dependencies:** Go 1.26. Services consume `nx-common` via a `replace` directive and a committed `vendor/` tree so every repository builds independently without a sibling checkout.
- **Clean-checkout check (run inside each repo):**
  ```sh
  GOWORK=off go vet ./...
  GOWORK=off go test -race ./...
  ```
- **Contracts & fixtures:** Console-facing replies are checked against value-stripped JSON/HTTP fixtures in `*_test.go`. See [Linking a Switch](console-link-flow.md) and [Architecture](architecture.md).
- **Owner / triage:** `switch` team · respective repository Issues tab.

### `switch-nex` — Switch NEX/PRUDP game-server host

- **Repository:** [github.com/openpak/switch-nex](https://github.com/openpak/switch-nex) · **Maturity:** Active (public alpha) · **Licence:** AGPL-3.0-only (uses AGPL-3.0 `nex-go` libraries)
- **Role & limits:** Hosts Switch NEX titles (one container per title; includes `cmd/switch-nexd` and `cmd/nexprobe`). Public mode requires verified identity and fails closed without a resolver.
- **Dependencies:** Go 1.26; no production credentials needed for unit tests or local probe fixtures.
- **Clean-checkout check:**
  ```sh
  GOWORK=off go vet ./...
  GOWORK=off go test -race ./...
  ```
- **Contracts & fixtures:** Per-title notes under `docs/` (for example `docs/monopoly.md`, `docs/full-metal-furies.md`, `docs/heroes-of-hammerwatch.md`) and protocol packet tests.
- **Owner / triage:** `switch` team · [Issues](https://github.com/openpak/switch-nex/issues)

### `npln` — Switch NPLN game-server host

- **Repository:** [github.com/openpak/npln](https://github.com/openpak/npln) · **Maturity:** Active (public alpha) · **Licence:** AGPL-3.0-only
- **Role & limits:** Hosts Switch NPLN titles (`cmd/nplnd`: tenant auth, GameSession, Gamesync, ICE allocation). Per-title support varies — see [Verified titles](verified-titles.md).
- **Dependencies:** Go 1.26.
- **Clean-checkout check:**
  ```sh
  GOWORK=off go vet ./...
  GOWORK=off go test -race ./...
  ```
- **Contracts & fixtures:** Per-title flow documentation under `titles/<game>/docs/` and gRPC/unit tests.
- **Owner / triage:** `switch` team · [Issues](https://github.com/openpak/npln/issues)

---

## Clients, emulators and docs

### `switch-patcher` — OpenPak Switch Patcher (NSP)

- **Repository:** [github.com/openpak/switch-patcher](https://github.com/openpak/switch-patcher) · **Maturity:** Active (public alpha) · **Licence:** AGPL-3.0-only (supersedes retired `openpak-nro`)
- **Role & limits:** Switch HOME-menu NSP that toggles between Nintendo and OpenPak, enforces the [Switch requirements](../players/setup/switch.md#what-you-need), verifies the [signed redirect ceiling](signed-ceiling.md) and keeps backups in `/switch/openpak/system` and `/atmosphere/hosts/`.
- **Dependencies:** Host C compiler (`make test` for pure host unit tests); `docker.io/devkitpro/devkita64` container for Switch binary builds.
- **Clean-checkout check (no console or signing keys required):**
  ```sh
  make test
  ```
  Switch binary build:
  ```sh
  podman run --rm -v "$PWD":/src -w /src docker.io/devkitpro/devkita64 make
  ```
- **Owner / triage:** `clients` / `switch` team · [Issues](https://github.com/openpak/switch-patcher/issues)

### `harbor` — Switch emulator (Eden fork)

- **Repository:** [github.com/openpak/harbor](https://github.com/openpak/harbor) · **Maturity:** Active (public alpha) · **Licence:** Upstream Eden/GPL licence (see `LICENSE`; replaces retired Ryujinx/Citron/old Eden forks)
- **Role & limits:** Firmware-first Switch emulator for Linux x86_64 and Android ARM64. Windows and macOS builds are not currently supported. You supply your own Switch `prod.keys`, firmware and game dumps.
- **Dependencies:** CMake, Ninja, C++20 compiler and Qt/Borealis dependencies (desktop Linux), or Android SDK/NDK + Gradle (Android). Follow `README.md` for exact distro packages.
- **Owner / triage:** `emulators` team · [Issues](https://github.com/openpak/harbor/issues)

### `app` — OpenPak companion app

- **Repository:** [github.com/openpak/app](https://github.com/openpak/app) · **Maturity:** Active (public alpha — Android published, iOS not yet) · **Licence:** AGPL-3.0-only
- **Role & limits:** Flutter app for account management, friends, chat, invitations, saves and title requests. Point at a local `website` instance with `--dart-define=OPENPAK_BASE_URL=http://127.0.0.1:20010`.
- **Dependencies:** Flutter SDK (version pinned in `pubspec.yaml` / README).
- **Clean-checkout check (no signing keystore required):**
  ```sh
  flutter pub get
  flutter analyze
  flutter test
  ```
- **Owner / triage:** `clients` team · [Issues](https://github.com/openpak/app/issues)

#### Community plugin preview

The [`electron/` directory on `main`](https://github.com/openpak/app/tree/main/electron) includes a Sharkord SDK 2 plugin. The Flutter release is unchanged. With Node 22, run the following from the app checkout.

```sh
cd electron
npm ci --ignore-scripts
npm run check
npm test
npm run plugin
```

The build downloads the public title catalogue. Install the generated `dist/openpak` folder in an isolated Sharkord 0.0.34 server. Enable the plugin for test members. OpenVerse lists game communities and opens their official pages by default.

Account linking is experimental and requires a separately configured test website. Use synthetic accounts. In the plugin, select **Connect**, sign in on the website, enter your own five-minute code and approve access. Never share a code. **Disconnect** ends that link. The website can revoke all links for the account. Connections expire after eight hours or when the approving session ends. This flow is unavailable on an unconfigured server.

### `docs` — `docs.openpak.org`

- **Repository:** [github.com/openpak/docs](https://github.com/openpak/docs) · **Maturity:** Active · **Licence:** CC BY-SA 4.0
- **Role & limits:** Public documentation for players, contributors and self-hosters. Never add private research notes, internal IPs, secrets or copyrighted assets.
- **Dependencies:** Python 3 with `requirements.txt` (`mkdocs`, `mkdocs-material`).
- **Clean-checkout check:**
  ```sh
  pip install -r requirements.txt
  mkdocs build --strict
  ```
- **Owner / triage:** `core` team · [Issues](https://github.com/openpak/docs/issues)

---

## Service README standard checklist

When adding or updating any active repository's `README.md`, verify every item below:

1. **Purpose & maturity:** One sentence stating what the service/client does, its track (`public alpha` vs. `development track / experimental`) and known limits.
2. **Upstream attribution:** If forked or derived from an upstream project, name the upstream, keep its `LICENSE` and credits, and note that OpenPak-fork issues belong on OpenPak's repo.
3. **Local setup vs. production:** Explicitly separate local development (`example.env`, local ports, throwaway DB) from production deployment. Never include real credentials or live host IPs.
4. **Clean-checkout build & test command:** Exact command that passes from a fresh clone without owner credentials (`GOWORK=off go vet ./... && GOWORK=off go test -race ./...` for Go).
5. **Cross-repo dependencies:** State whether shared Go modules are vendored, what local services are needed for end-to-end runs, and where dependencies come from.
6. **Contracts & fixtures:** Link to `docs/protocol.md`, `docs/deploy.md`, `docs/provenance.md` (where applicable) and value-stripped test fixtures.
7. **Public shared docs URLs:** Link to `https://docs.openpak.org/...` rather than relative workspace paths or private repositories.
8. **Owner & triage route:** Name the owning GitHub team, link to the repository's Issues tab, and link to organisation [CONTRIBUTING.md](https://github.com/openpak/.github/blob/main/CONTRIBUTING.md) and [SECURITY.md](https://github.com/openpak/.github/blob/main/SECURITY.md).

## Connect a game to Rewards

Use [rewards-emit](https://github.com/openpak/rewards-emit) from the game server.
Report verified events with stable IDs. Configure the metric, mission target,
point amount and automatic claim setting in Rewards. A game that only reports
activity needs no shop integration.

For native cosmetic shops, configure the adapter profile with the title and
identity namespace. Translate the returned balance and offers into the game's
wire format. Send a stable transaction ID, item reference and displayed price
for each purchase. Refresh inventory on reconnect and after checkout. Keep
the ledger and eligibility checks in [Rewards](https://github.com/openpak/rewards).
Only map a currency whose spending is controlled by the server.
