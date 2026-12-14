# Contributor backlog and triage

OpenPak welcomes contributors across Go backends, frontend templates, console/emulator clients,
real-hardware testing, translations and operations.

Every starter task below is **bounded**, **reproducible**, and **completable without production
access or owner credentials**. Before starting, read the [clean-room rule](clean-room.md),
[repository quickstarts](quickstarts.md), and the organisation
[CONTRIBUTING.md](https://github.com/openpak/.github/blob/main/CONTRIBUTING.md).

## Ready-to-pick starter tasks

All twelve starter tasks below require **zero production secrets**. Open or comment on the
matching repository's issue before starting so work does not overlap.

### Protocol and game servers

| # | Task | Repo & labels | Fixtures / starting point | Expected result & verification | Owner |
| --- | --- | --- | --- | --- | --- |
| **B-01** | Add negative auth & ticketless-connect fixture tests for a Switch NEX title profile | `switch-nex` · `good first issue`, `protocol` | Existing profile tests & `cmd/nexprobe` | Unit tests prove missing, expired and foreign tokens fail closed with no fallback. Verify: `GOWORK=off go test -race ./...` | `switch` |
| **B-02** | Add value-stripped reply-shape regression fixtures for `nx-baas` error paths | `nx-baas` · `good first issue`, `protocol` | Existing `*_test.go` JSON shape assertions | Invalid/revoked link and outdated-version replies (`2124-3001`, `2124-5110`) match exact Switch wire shapes. Verify: `GOWORK=off go test -race ./...` | `switch` |
| **B-03** | Add unit tests for NPLN session lifecycle edge cases (duplicate join, stale lease cleanup) | `npln` · `good first issue`, `protocol` | Existing `GameSession` tests and `titles/plateup/docs/online-flow.md` | Duplicate joins and expired leases leave zero ghost sessions. Verify: `GOWORK=off go test -race ./...` | `switch` |

### Frontend and website

| # | Task | Repo & labels | Fixtures / starting point | Expected result & verification | Owner |
| --- | --- | --- | --- | --- | --- |
| **B-04** | Keyboard navigation and focus-visibility audit on `/register`, `/login`, `/downloads` and `/help` | `website` · `good first issue`, `frontend`, `a11y` | `internal/pages/templates/` and HTML render tests | Every form control, error banner and skip link is reachable by keyboard at 390 px and 1280 px with visible focus rings. Verify: `GOWORK=off go test -race ./...` | `core` |
| **B-05** | Ensure pre-login `/help` and `/downloads` pages link directly to Start Here, recovery and checksum verification | `website` · `good first issue`, `frontend` | `internal/pages/templates/help.html` & downloads template | Anonymous visitors reach recovery and pre-login reporting routes without signing in. Verify: `GOWORK=off go test -race ./...` | `core` |

### Clients and emulators

| # | Task | Repo & labels | Fixtures / starting point | Expected result & verification | Owner |
| --- | --- | --- | --- | --- | --- |
| **B-06** | Expand host unit tests for Switch Patcher `hosts` backup and restoration and interrupted-write rollback | `switch-patcher` · `good first issue`, `client` | `Makefile` (`test` target) and existing host tests | Reapplying OpenPak preserves the first backup. Selecting Nintendo restores custom rules verbatim. Verify: `make test` | `clients` |
| **B-07** | Add widget/unit tests for retired or unavailable API responses (`410 Gone` / offline states) in the companion app | `app` · `good first issue`, `client` | `test/` directory and mock HTTP client | Unavailable endpoints render clear user messages instead of generic errors or fake success. Verify: `flutter analyze && flutter test` | `clients` |
| **B-08** | Document and verify a clean-machine Linux x86_64 Harbor build & launch checklist | `harbor` · `good first issue`, `client`, `docs` | `harbor/README.md` | Fresh Linux container/VM reproduces the documented build dependencies and starts cleanly without hardcoded local paths. Verify: build + launch check documented in PR | `emulators` |

### Translation and documentation

| # | Task | Repo & labels | Fixtures / starting point | Expected result & verification | Owner |
| --- | --- | --- | --- | --- | --- |
| **B-09** | Complete and review missing website UI translation keys (`de`, `es`, `fr`, `it`, or `pt-BR`) | `website` · `good first issue`, `translation` | `internal/i18n/i18n.go` and `internal/i18n/i18n_test.go` | Zero missing keys or format-verb mismatches across locales. Verify: `GOWORK=off go test -race ./internal/i18n/...` | `core` |
| **B-10** | Review and refine localised `privacy_*.html` and `terms_*.html` against the English source | `website` · `good first issue`, `translation`, `docs` | `internal/pages/templates/privacy.html` & `terms.html` | Localised legal summaries accurately match English deletion, retention and support disclosures. Verify: `GOWORK=off go test -race ./...` | `core` |
| **B-11** | Capture clean, redacted screenshots for the Switch Patcher walkthrough | `docs` · `good first issue`, `docs` | [Switch setup — What you'll see](../players/setup/switch.md#what-youll-see) | Replace the four "Screenshot coming" callouts with clean 1280×720 screenshots containing no real emails, tokens or private IDs. Verify: `mkdocs build --strict` | `core` |

### Operations and self-hosting

| # | Task | Repo & labels | Fixtures / starting point | Expected result & verification | Owner |
| --- | --- | --- | --- | --- | --- |
| **B-12** | Verify a clean-host local core stack (`postgres` + `account` + `website`) from `example.env` | `docs` / `website` · `good first issue`, `ops` | [Deploying](../self-hosting/deploy.md) & `example.env` files | Fresh machine boots the minimal stack, registers a test account via local mail catcher (`23020`), and passes `/healthz` + `/readyz`. Verify: recorded commands & compose diff | `core` |
| **B-13** | Add unit tests for `status` health/port generator edge cases (missing health port, malformed quadlet) | `status` · `good first issue`, `ops` | `cmd/gen-ports` & `cmd/gen-gatus` | Generator rejects malformed inputs cleanly and produces deterministic markdown/config output. Verify: `GOWORK=off go test -race ./...` | `core` |

---

## Research tasks (`research` label)

Research issues follow the [clean-room rule](clean-room.md) and [bringing a game online](online-compatibility.md).
Every research issue must state a concrete **evidence objective** and separate **measured** facts
from inference.

| # | Research task | Repo & labels | Evidence objective | Verification / deliverable | Owner |
| --- | --- | --- | --- | --- | --- |
| **R-01** | Measure `PlateUp!` NPLN `LeaderboardService` RPC calls | `npln` · `research`, `protocol` | Capture sanitised gRPC method names, request/response field shapes and status codes when opening leaderboards on Switch `v1.5.2` (content `1572864`). | Sanitised protocol note added to `titles/plateup/docs/online-flow.md` + `docs/provenance.md` entry (no raw tokens/captures). | `switch` |
| **R-02** | Measure Harbor first-run 2FA sign-in handshake gap | `harbor` · `research`, `client` | Identify which step in Harbor's first-run OpenPak account wizard fails when an account requires TOTP 2FA, compared against the working emulated System Settings link flow. | Minimal repro trace + proposed UI/API fix issue linked to `harbor` and `nx-baas`. | `emulators` |
| **R-03** | Measure NAT traversal & relay fallback behaviour on restrictive NAT / CGNAT | `connectivity` · `research`, `testing` | Determine for each verified Switch NEX and NPLN title whether peer connections succeed directly, fall back to OpenPak TURN/relay, or fail with a documented error code when one peer is behind symmetric NAT / CGNAT. | Sanitised topology-by-title table citing exact game/client versions and error codes. | `core` / `switch` |

---

## Hardware and multiplayer test requests (`hardware-test` label)

Gameplay verification **cannot** be substituted by unit tests. Submit results using the
**Game compatibility / test report** issue form in the matching repository, using **separate
machines** for multiplayer tests and never attaching private keys, firmware, dumps or raw tokens.

| # | Test request | Exact devices & builds | Exact scenarios to run | Report destination |
| --- | --- | --- | --- | --- |
| **H-01** | **Full Metal Furies** (`010079300AD54000`, `v00050000`) & **Heroes of Hammerwatch UE** (`0100D2B00BC54000`, `v00080000`) full-session & reverse-host proof | **Peer A:** Switch meeting the [Switch requirements](../players/setup/switch.md#what-you-need) + latest OpenPak Switch Patcher. **Peer B:** Harbor Linux x86_64 latest release (or second Switch) on a separate network if possible. | 1. Complete a full level/dungeon to results screen.<br>2. Reverse host (original joiner hosts, original host joins).<br>3. Leave mid-session and rejoin; test disconnect + reconnect.<br>4. Optional: 3–4 player session. | [`switch-nex` issues](https://github.com/openpak/switch-nex/issues) |
| **H-02** | **PICO PARK** (`01004EA00DF70000`, `v1.0.8` / `00080000`) enforced-identity retest & **Monopoly** (`01007430037F6000`, `v1.0.5` / `00050000`) full game | Two separate consoles (or Switch + Harbor latest release), both signed in with linked OpenPak accounts (no unverified fallback). | 1. Confirm both peers authenticate cleanly.<br>2. Play through a complete level (PICO PARK) or full board game to results (Monopoly).<br>3. Test reverse host, leave/rejoin and disconnect recovery. | [`switch-nex` issues](https://github.com/openpak/switch-nex/issues) |
| **H-03** | **PlateUp!** (`01003F901A83E000`, `v1.5.2`, content `1572864`) sustained play & Harbor-hosts test | Switch meeting the [Switch requirements](../players/setup/switch.md#what-you-need) with the latest Switch Patcher + Harbor Linux x86_64 latest release, separate machines. | 1. Sustained restaurant run (multiple days) with Switch hosting.<br>2. Reverse host: Harbor hosts, Switch joins.<br>3. Leave/rejoin and disconnect/reconnect. | [`npln` issues](https://github.com/openpak/npln/issues) |
| **H-04** | **Switch Patcher** install, toggle & recovery drill on supported firmware | CFW Switch with **emuMMC** (backed up SD card + NAND), current [Switch requirements](../players/setup/switch.md#what-you-need), latest Switch Patcher release. | 1. Clean install + select OpenPak + reboot + link account.<br>2. Verify pre-existing custom `/atmosphere/hosts/` rules survive OpenPak → Nintendo → OpenPak toggles.<br>3. Verify clean revert to Nintendo leaves a stock-behaving emuMMC. | [`switch-patcher` issues](https://github.com/openpak/switch-patcher/issues) |

---

## Weekly triage and reporting process

OpenPak is maintained on a **volunteer, best-effort basis** during public alpha — there is no
staffed daily support desk or guaranteed response SLA. To keep contributor work moving
predictably without overpromising:

### Standard labels

| Label | Meaning |
| --- | --- |
| `good first issue` | Bounded starter task runnable without production credentials or console hardware. |
| `help wanted` | Scoped task open for community pull requests. |
| `research` | Protocol or compatibility investigation with a written evidence objective. |
| `hardware-test` | Verification request requiring real consoles or multi-machine setups. |
| `needs-repro` | Missing version, error code, or reproduction steps. |
| `blocked` | Waiting on another repository, upstream change, or owner decision (blocker named in a comment). |

### Weekly triage sweep (target cadence: once per week)

1. **Security & privacy check first:** verify private vulnerability notifications
   ([SECURITY.md](https://github.com/openpak/.github/blob/main/SECURITY.md)) and immediately
   redact or delete any accidentally uploaded credentials, keys, firmware or personal data on
   public issues.
2. **Route & label new issues:** move misfiled reports to the owning repository, apply area and
   status labels (`needs-repro`, `good first issue`, `research`, `hardware-test`), and confirm
   whether a reported game matches [openpak.org/titles](https://openpak.org/titles).
3. **Review open pull requests:** verify clean-checkout CI passed, clean-room provenance is
   stated, and tests accompany fixes; give clear, actionable feedback or merge.
4. **Promote verified results:** when a `hardware-test` report meets the evidence bar, add a
   dated entry to [Verified titles](verified-titles.md) and update the title catalogue.
5. **Refresh starter backlog:** close completed starter issues and keep at least ten bounded,
   secret-free starter issues open across active repositories.
