# Conventions

Rules and shapes shared by every OpenPak repository. When a repository has a reason to deviate,
the reason is written down in that repository.

## Build inputs and permissions

Pin remote GitHub Actions and reusable workflows to a full commit SHA. Keep the upstream
version in a comment so reviewers can compare updates. Declare workflow token permissions
explicitly. Start with read access to repository contents and grant publishing permissions
only to jobs that need them.

Pin external container base images by digest. For multi-platform builds, use the index
digest and check that it includes each target architecture. Review refreshes regularly,
including builder stages. Run services as an explicit unprivileged user. Before changing
the user of an existing service, check volume ownership, writable paths and port bindings.
Document any exception alongside the build definition.

## Licences

- **OpenPak's own services and tools:** AGPL-3.0-only.
- **Forks** (emulators, the Wii U/3DS/Wii/DS services and clients built on other projects): keep
  their upstream licence. Code contributed to a fork follows the fork's licence, never the
  server licence.
- **Artwork** shipped alongside a fork (icons) may carry its own licence, declared in the file.
- **This documentation:** CC BY-SA 4.0.

Never copy code from one licence into another implicitly. Each repository's `LICENSE` says
which licence applies, and by opening a pull request you agree that your contribution is
released under it.

## What every repository has

| File | What it holds |
| --- | --- |
| `README.md` | What the service is, how to run and test it, and what the repository does and does not cover. |
| `docs/protocol.md` | The protocol or API the service speaks: endpoints, wire formats, codes. |
| `docs/deploy.md` | How to deploy it: image, settings, ports (from the [ports page](ports.md)), health endpoints. |
| `CHANGELOG.md` | Dated, one-line history of changes. |
| `LICENSE` | The licence. |
| `example.env` | Every setting, commented, with placeholder secrets. |
| `docs/provenance.md` | **Only where the repository derives from upstream code or protocol research.** Where each non-obvious fact came from (see the [clean-room rule](clean-room.md)). |

Repositories do not carry `notes.md`, `evidence.md` or `next-session.md` files: working notes
are not documentation, and they go stale.

- **Internal planning documents** for planned work live outside the public service repositories.
- **The public site is the only place for shared docs.** A document that more than one repository
  follows (a policy, a shared contract, the port plan) lives on this site, once. Repositories link
  to it instead of carrying trimmed copies, which go stale.
- **Status and verification live on the [online compatibility](online-compatibility.md) page and
  the website catalogue**, never in repository docs. A README says what the service is; whether a
  game works online is recorded there, once.

## Never commit

- Game files, firmware, keys, certificates and private keys, tokens.
- Packet captures, memory dumps, raw logs with player data, decompiled code.
- Production identifiers, real account credentials, test-account passwords.

Interoperability is expressed as **independently written code and sanitised conclusions**. Raw
research inputs stay outside every repository. If you are not sure whether something is safe to
commit, keep it out and describe only the behaviour it shows.

## READMEs say what is true

A README states what the service does and what it does not do. It does not carry per-game
status: the evidence level (verified on real hardware, verified in an emulator, or not verified)
is recorded on the online compatibility page. "A game that launches" is not evidence that it
works online. Do not round up.

## Testing expectations

- Run the repository's tests before you open a pull request: for Go, `go vet ./...` and
  `go test -race ./...`, plus the integration tests where the README lists them.
- Add a test with every fix. For console-facing replies, a test that compares the reply against
  a recorded, value-stripped shape the console accepted is the best protection there is: a
  console usually reports a bad reply with only an error code.
- Behaviour that needs a console says how it was tested: which console or emulator, which
  firmware, which game version.

## Test clients and accounts

- OpenPak emulators are OpenPak clients: each emulator profile is its own OpenPak account,
  signed in from the emulator's own OpenPak menu.
- A **multiplayer test uses separate machines**: a console plus one or more emulators, or
  emulators on different machines. Two instances on one machine are not a multiplayer test.
- Test accounts and their credentials live outside repositories, never in scripts or logs.

## Experiments

- One variable per run. State the decision rule **before** running.
- Check the obvious first: account linked, configuration present, one instance, correct game
  version.
- Record rejected approaches too. An experiment that fails eliminates a layer.
- Label every conclusion as **measured** or **inferred**, and never ship a server change that
  rests only on an inference. See [online compatibility](online-compatibility.md).

## Configuration style

- Services read their listen addresses from `<SERVICE>_HTTP_ADDR`, `<SERVICE>_GRPC_ADDR` and
  `<SERVICE>_METRICS_ADDR`, with defaults from the [port plan](ports.md).
- Internal keys fail closed: an unset key disables the route rather than leaving it open.
- Emulator hooks use `OPENPAK_<TITLE>_<PURPOSE>` variables that are **unset by default**, so a
  hook never affects another game.

## Commits and pull requests

- Commit messages are short and imperative: "Add ban lookup to the NAS login", not "Added" or
  "Fixes".
- One change per pull request. Open an issue first for anything larger than a small fix.
- Say where any protocol fact in the change comes from.

### Audience and tone

Write for the reader of the surface you are updating:

- **Player-facing surfaces** (announcements, community updates, Switch News, website title
  descriptions and feature checklists, companion sites, Rewards shop listings, and the
  `players/` guides on this site) use plain, everyday language focused on what players can do.
  Never expose:
  - internal protocol or transport names (`NEX`, `NPLN`, `BCAT`, `BOSS`, `Pia`, `TURN`, `STUN`,
    `DataStore`, `PlayLog`, `webview`, `Demonware`, `PlayFab`, `EOS`, `UGS`, `GameSpy`,
    `NATNEG`, `SAKE`, `NAS`, `NASC`, `NNCS`, `BAAS`, `Penne`, `Lhub`, `ovln`, `WebRTC`, `QUIC`,
    `TLS`/`SSL` internals, `dns_mitm`/`ssl_mitm`, `HLE`/`LLE`);
  - internal service, repository, or container names (`switch-nexd`, `nx-baas`, `bcatserve`,
    `nn-account`, `nn-nncs`, `nx-pctl`, `shop-core`, `servers/...`, etc.);
  - RPC codes, port numbers (except console DNS or manual user network settings where genuinely
    needed), or raw hex title IDs (except troubleshooting edition lookups where genuinely needed);
  - retired emulator names (`Ryujinx`, `Citron`, `Cemu`, `Dolphin`, `Eden`);
  - internal staff or engineering tooling (internal escalation tools, staff-only dashboards, or
    AI/agent tool names);
  - build, framework, or cryptographic implementation internals (`React`, `Flutter`, `Electron`,
    `SHA-256`, `AES-256-GCM`, `bcrypt`).
- **Website `/titles` feature checklists (`title_features`):**
  - Keep every row **atomic**: one distinct player-facing feature per row; never bundle multiple
    features with `&`, `/`, `,`, or `+`.
  - **Never include hardware or emulator verification rows** (such as `Hardware Verified`,
    `Emulator Tested`, or `Compatibility Verification Pending`) on the feature checklist —
    playability and verification status is tracked separately on the compatibility/playability
    grid.
  - Never display internal backend labels or raw hex title IDs on player-facing `/titles` cards
    or dialogs.
  - Never mark an unverified or unsupported feature as supported.
- **Developer and self-hoster docs** (service `README.md` and `docs/` files, the
  `contributors/` and `self-host/` sections of this site, and commit/PR descriptions) should
  stay technical and concrete: exact endpoints, wire formats, protocol IDs, ports, title IDs,
  configuration variables, and test evidence.

### Documentation review

Review the guides that readers use for the behavior you change. Update setup, troubleshooting,
compatibility and deployment instructions where relevant. Include a `Docs:` line in the PR
description and a commit message in each code push. Choose one of these forms.

- `Docs: local README.md` names a documentation file changed alongside the code.
- `Docs: openpak/docs@abcdef123456` identifies a published documentation commit. Substitute its actual SHA.
- `Docs: none - Only test fixtures changed and the public API is unchanged.` explains why no edit applies.

A documentation-only push needs no trailer. Check links and run `mkdocs build --strict`
in the documentation repository before publishing guide changes.
