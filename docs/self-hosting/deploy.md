# Deploying

A generic way to run the core of an OpenPak network with Podman (or Docker) and Compose. It is a
starting point for your own deployment, not a copy of how openpak.org is run.

!!! note
    This page brings up the core (database, account core, website). Adding a console family
    or a game server follows the same pattern, with that repository's `example.env` and README.

## 1. Get the sources

```sh
mkdir openpak && cd openpak
git clone https://github.com/openpak/account
git clone https://github.com/openpak/website
```

## 2. Write the environment

Each repository's `example.env` lists every setting with a comment. Start from them:

```sh
cp account/example.env account.env
cp website/example.env website.env
```

Then set at least these. Generate every secret with something like `openssl rand -base64 48`.

`account.env`:

```sh
ACCOUNT_DATABASE_URL=postgres://openpak:<db password>@db:5432/account?sslmode=disable
ACCOUNT_SESSION_SECRET=<32+ random bytes>
ACCOUNT_INTERNAL_KEY=<32+ random bytes, shared with internal callers>
ACCOUNT_HTTP_ADDR=:20000
ACCOUNT_GRPC_ADDR=:20001
ACCOUNT_ENVIRONMENT=production
# Outbound email is required in production (verification and reset mails).
ACCOUNT_SMTP_HOST=<your mail relay>
ACCOUNT_SMTP_PORT=587
ACCOUNT_SMTP_USERNAME=<user>
ACCOUNT_SMTP_PASSWORD=<password>
ACCOUNT_SMTP_FROM=<the From address>
# Where links in those mails point: your website's public address.
ACCOUNT_EMAIL_LINK_BASE=https://<your domain>
```

`website.env`:

```sh
WEBSITE_HTTP_ADDR=:20010
WEBSITE_ENVIRONMENT=production
WEBSITE_DATABASE_URL=postgres://openpak:<db password>@db:5432/website?sslmode=disable
WEBSITE_SESSION_SECRET=<32+ random bytes>
CORE_BASE_URL=http://account:20000
CORE_GRPC_ADDR=account:20001
CORE_INTERNAL_KEY=<the same value as ACCOUNT_INTERNAL_KEY>
WEBSITE_ADMIN_ACCOUNT_IDS=<your account id, once you have registered>
```

Settings left empty switch their feature off, and the site says so instead of failing. Never
commit these files.

## 3. Compose file

Save as `compose.yml` next to the two checkouts:

```yaml
services:
  db:
    image: docker.io/library/postgres:18-alpine
    restart: unless-stopped
    environment:
      POSTGRES_USER: openpak
      POSTGRES_PASSWORD: ${DB_PASSWORD}
      POSTGRES_DB: account
    volumes:
      - db-data:/var/lib/postgresql
      - ./initdb:/docker-entrypoint-initdb.d:ro

  account:
    build: ./account
    restart: unless-stopped
    env_file: account.env
    depends_on: [db]

  website:
    build: ./website
    restart: unless-stopped
    env_file: website.env
    depends_on: [account]
    ports:
      - "127.0.0.1:20010:20010"   # only your TLS terminator should reach this
    volumes:
      - website-storage:/app/storage

volumes:
  db-data:
  website-storage:
```

The website keeps its own database. Create it on first start with an init script:

```sh
mkdir initdb
echo 'CREATE DATABASE website;' > initdb/10-website.sql
```

## 4. Start it

```sh
export DB_PASSWORD=<db password>
podman compose up -d --build      # or: docker compose up -d --build
podman compose logs -f website
```

Check health:

```sh
curl -s http://127.0.0.1:20010/healthz
```

The core answers `/healthz` and `/readyz` on its HTTP port inside the compose network.

## 5. Put TLS in front

Publish the website through a TLS terminator on your own domain (Traefik, Caddy, nginx). Keep
the core, its gRPC port and every metrics port private. Console-facing names are served by the
adapters, never by the website, so give them their own routes when you add adapters.

### Nintendo 3DS account linking

Some 3DS clients offer TLS 1.1 without sending a server name (SNI). A successful Internet
Connection Test only verifies the connection check. NNID Settings can still fail before sign-in
if the TLS listener rejects the next connection.

When sharing a listener with PS3 Matching2, use the optional 3DS handler in
[np-matching2](https://github.com/openpak/np-matching2) from v0.2.33. Configure a console
certificate and the private account adapter address. Keep the website and other services on
their existing TLS settings. The handler checks the HTTP host and path after the handshake
and only forwards supported Nintendo account, NASC, CBVC and connection-test requests.

If the handshake succeeds but **Next** still shows the connection prompt, check the
status of `GET /v1/api/admin/mapped_ids` without logging query strings. Use
[nn-account](https://github.com/openpak/nn-account) v0.19.4 or newer. A valid lookup
for an unknown ID should return HTTP 200 with an empty `out_id`. A 404 can stop
linking before the player reaches sign-in.

### Optional 3DS shop requests

With np-matching2 v0.2.34 or newer, set `NP_CTR_SHOP_TARGET` to the private
`host:port` of [nn-soap](https://github.com/openpak/nn-soap) v0.2.10 or newer
alongside the 3DS account settings. The shop uses a separate upstream for ECS
account status and ticket lists, plus CCS title metadata. This does not provide
a full storefront. Leave the variable unset to disable shop forwarding.

## 6. First account and admin

Register on your site, confirm the email (the core sends it through the SMTP relay you set),
find your account id on your account page, put it in
`WEBSITE_ADMIN_ACCOUNT_IDS` and restart the website. `/admin` then opens for you.

## Adding more

- **Cloud saves (`openpak/saves`):** clone `openpak/saves`, set `SAVES_DATABASE_URL`,
  `SAVES_INTERNAL_KEY` and `SAVES_CREDENTIAL_KEY` (plus `SAVES_ALLOWANCE_BYTES`, default 25 MiB).
  Nextcloud Login Flow v2 works out of the box; enable Google Drive, Dropbox, OneDrive, or pCloud
  by setting their OAuth client ID/secret env vars from `saves`'s `example.env`.
  Saves v0.9.3 buffers Google Drive multipart components up to 4 MiB after
  encryption to check their length before sending. Allow memory for concurrent
  uploads. Larger components use resumable transfers.
  From v0.9.5, budget another 72 MiB for up to eight incoming Switch
  components. A 408 after 30 seconds without input means the component
  needs a retry. A successful upload start alone does not confirm a backup.
- **A console family:** clone its adapter (for example `nx-baas`, `nn-account`), copy its
  `example.env`, give it the core's internal key, and add it to the compose file with the ports
  from the [port plan](../contributors/ports.md).
- **A game server:** the same, from the game-server repository's README.
- **Ports from outside:** only game transport ports, the fixed console ports and 80/443. See
  the [port plan](../contributors/ports.md).

Health endpoints on every service let you wire up any monitor. Run the status page somewhere
other than the machine it watches: a status page on the box it monitors reports "up" right
until it cannot report at all.

## External runtime data and protocol keys

OpenPak repositories and container images do not bundle vendor firmware, game assets, or console
protocol keys. Services that require external datasets or protocol keys load them at startup from
host-mounted files and environment variables configured per service:

- Mount external datasets read-only (`:ro`), typically beneath `/etc/openpak/...` as documented in
  each service's `README.md` and `example.env`.
- Keep secret files and `.env` configurations outside git with restrictive file permissions
  (`0600`).
- Players running OpenPak client patchers or emulators likewise supply any console keys, firmware,
  or system dumps locally from their own hardware.

## Container users and existing volumes

When building from source, the News CDN utility and Azahar room image use UID and GID
65532. Among Us and Impostor use the .NET base image's unprivileged application UID.
Before replacing an older image, test startup against a staging copy of any mounted
data. Check the user mapping of your container runtime and grant access only to the
paths the service needs. Keep configuration and key mounts read-only where possible.

For source builds of Minecraft Core, Pokémon Legality and Switch NEX, the image
user is 10001:10001. When the rootless Podman service account already owns the
mounted data, `UserNS=keep-id:uid=10001,gid=10001` and `User=10001:10001` in
the Quadlet `[Container]` section map that account to the image user. Check the
image version and unit together before upgrading. Keep certificate mounts read-only.
Use a disposable copy to verify that state survives a restart before switching
an existing world or key volume.

Some tools inherit the builder's user. Run them with the UID that owns the output
directory. For rootless deployments, container UID 0 can map to the unprivileged host
account. Check that mapping before migrating existing certificate or state mounts.

## Smash Ultimate Online startup

If Super Smash Bros. Ultimate disconnects after sign-in, drops with `2306-0332`
while idling in the **Online** menu, **Quickplay**, or a **Battle Arena**, or
shows an unstable connection warning when entering **Quickplay**, check the
Switch NEX server version:

- Switch NEX `v0.23.1` and `v0.23.2` restored baseline startup replies when
  core storage (`SWITCH_NEX_CORE_STORAGE=datastore`) is enabled. Keep core
  storage enabled for standard data operations.
- Switch NEX `v0.23.20` acknowledges connected PRUDPLite packets outside types
  `0..4` when `NeedsAck` is set (covering Pia 5.19's periodic type-8 secure
  keepalive), mirrors each packet's virtual ports on ACK, and records unknown
  packet types and short `<5B` `DATA` frames in the close summary, fixing the
  ~35–60 second `2306-0332` idle disconnect in the **Online** menu,
  **Quickplay**, and **Battle Arenas**.
- Switch NEX `v0.23.19` adds the remaining Smash Ultimate DataStore (`0x73`)
  Quickplay and Shared Content extension shapes (`0x42`, `0x50`, `0x52`, `0x5E`),
  enables outbound PRUDPLite `DATA` fragmentation for Smash Ultimate, carries the
  negotiated PRUDPLite minor version on `CONNECT-ACK`, and uses WebSocket `Ping`
  (`0x9`) frames for idle secure WebSocket keepalives.
- Switch NEX `v0.23.18` answers the Smash Ultimate startup DataStore (`0x73`)
  extensions with their structured shapes (`0x3C`, `0x3D`, `0x53`, `0x54`,
  `0x5F`, `0x61`) in both core-backed and legacy modes, returns the structured
  pre-Quickplay eligibility reply for Utility (`0x6E`) method `0x0A`,
  title-gates MatchmakeExtension (`0x6D`) method `0x3A` for Smash queue groups,
  and keeps idle secure PRUDPLite/WebSocket sessions alive with keepalive pings
  and control-frame deadline refreshes.

Test the menu and **Quickplay** separately. Leave **Online** open for more than
two minutes, then try to find a match. If a `2306-0502` or unstable connection
error still appears, record the time with time zone, the exact error code and
whether an opponent was found so it can be correlated with the service log.
Matchmaking and replay sharing still require live console or Harbor
verification.

## Stopping and restarting services

Allow at least 10 seconds between sending `SIGTERM` and forcing a container
to exit. Send the signal to the process supervisor when a container runs
multiple processes. For example, the Among Us entrypoint forwards termination
to the game server and both frontends. Keep that entrypoint when overriding
container settings.

Updated HTTP and gRPC services generally allow six seconds for active requests.
Long-lived streams may disconnect at the deadline. DNS and game servers also
stop accepting new traffic, so plan updates around active sessions. A successful
stop does not guarantee that clients received their last response. Check the
server state before repeating an interrupted write.

Stop dependent services before Account. On startup, wait for Account's
`/healthz` endpoint to return HTTP 200 before starting its dependents.
A normal stop exits with status zero. If a service exits with a nonzero
status, inspect the service and container logs before retrying.

### Switch account startup

Back up the full Switch account database, including `nxbaas_docs` and
`nxbaas_presence`. At startup, `nx-baas` joins current presence updates to
the saved account directory. It ignores updates for removed players and
older snapshots. Test a restart with pending updates, then check readiness
and the restart counter. If a database read times out, preserve both tables
and investigate query time before retrying.

## Staging and pinned releases

For reproducible staging or contributor testing without production credentials:

- Pin container images by immutable `@sha256:...` digest rather than floating `:latest` tags.
- Use `postgres:18-alpine` mounted at `/var/lib/postgresql` (PostgreSQL 18 stores its cluster
  directory beneath that mount) and one logical database per owning service (`account`, `website`,
  `saves`, `news`, `chat`, `nxbaas`, `nxpenne`, `nxshop`).
- Pair staging with a local mail catcher (for example Mailpit on loopback `127.0.0.1:23020`) so
  registration and reset flows never send external email.
- Generate throwaway secrets and signing keys outside any git repository (`NX_PCTL_BLOB_KEY`
  requires 32 random bytes encoded as base64: `openssl rand -base64 32`).
- Verify listener boundaries before exposing a host: only edge ports (`80`/`443`), game transport
  (`22xxx`/`24xxx`), and fixed console ports should be reachable from outside; database, gRPC,
  internal HTTP (`20xxx`), and metrics (`+2`) listeners must remain internal-only.

## Checking title services

For titles served by `openpak/nex`, check `/healthz` from the website's network
as well as from the game host. A successful loopback request alone cannot
confirm that a container can reach the same endpoint. From NEX v1.25.2,
`NEX_HTTP_ADDR` accepts a comma-separated list of listen addresses. If both
paths are needed, specify loopback and the private address reached by your
bridge, each with its port. Restrict ingress before enabling the second
listener. Both listeners serve the same internal routes. Avoid wildcard
bindings and keep the port off public networks.

Judd returns `500 error` for invalid BOSS reports, including empty requests.
A synthetic invalid report tests the rejection path only. Verify a real
match report separately before concluding that storage works.

For console-only Chat, leave Community disabled. Reminder cleanup needs
the Community schema and runs only with both Pakka settings configured.

NPLN v0.18.13 enables the Messaging stream for Monster Hunter Rise and
Hydro content storage for Pokémon Legends: Arceus. Configure
`NPLN_DATABASE_URL` for persistence across restarts. A registered RPC
does not confirm that players can complete a session.

The Switch upload proxy in nx-baas v0.62.20 keeps normal protocol
negotiation and stops waiting after 25 seconds without input. Check the proxy byte count when diagnosing
a partial transfer. Keep signed URLs out of reports.

The optional website listener `RETIRED_COMMUNITY_ADDR` redirects the root
of the retired Community host to the current sign-in guide. Other paths
return HTTP 410 by default. Use a separate listener from the main site.

On builds with persistent Community routing, mount a dedicated directory
at `/run/openpak-community` in both services. Give the Fluxer process
exclusive write access and mount the directory read-only in the website.
Use matching service IDs and directory mode 0700. Set `communityIngress`
to true in the Fluxer adapter configuration. Keep OpenPak sign-in required.

Restrict the listener to the trusted edge and disable shared caching.
Clear temporary test settings before selecting a route. Start with
`COMMUNITY_ROUTE=private` and set `COMMUNITY_ROUTE_IP` to the test
network’s public IP. Verify discovery, sign-in, private channel access,
session revocation and reconnection. Confirm discovery returns 410 from
a different network. Only after launch approval, clear the address and
set `COMMUNITY_ROUTE=public`. To roll back, clear both route settings,
restart the website and verify discovery returns 410 again.

For staff-reviewed Community bulletins, enable Pakka’s announcement
category and run one publisher with persistent storage. Set
`PAKKA_COMMUNITY_BULLETIN_TARGET=fluxer` with the HTTPS Fluxer origin,
bot token, guild and Updates channel configured. Deny everyone permission
to send in that channel and allow Pakka to post. Have one administrator
draft and another review the destination and audience. Start each bulletin
at revision 1. Corrections edit the original message without notifying
roles again. If a create request loses its confirmation, check the channel
and reconcile the receipt before retrying. Changing the destination
requires fresh review. Leaving the setting unset preserves the chat backend.

For eShop notifications independent of Discord, configure the internal
store API, the announcement category and a single persistent Pakka
publisher. Set `PAKKA_FLUXER_ESHOP_SOURCE=catalog` and configure the
Fluxer Updates channel, guild, bot and optional member role named
`eShop`. The role ID is required for catalogue delivery. The first
successful scan records current versions silently. Subsequent scans
announce increases to published versions, grouping simultaneous updates
into one notification. New listings do not trigger this alert. The
Discord mirror skips new eShop update copies while this source is active.

For Community dashboards, configure Pakka’s numeric `PAKKA_FLUXER_STATUS`,
`PAKKA_FLUXER_LOBBIES` or `PAKKA_FLUXER_ALERTS` channel IDs. Append
`_MESSAGE` to each setting name for the corresponding existing Pakka card
ID to restrict refreshes to that message. Alerts require a private channel
and configured admin and developer roles. Keep the website’s authenticated
`GET /internal/community/lobby-board` on the internal network. It uses
`COMMUNITY_LOBBY_URLS` and `NX_INTERNAL_KEY` to count public occupancy
without requesting player inspection or restricted room access.

For calendar subscriptions, mount Pakka’s `PAKKA_COMMUNITY_CALENDAR_DIR`
read-only at `web/static/announce/community` in the website container.
Pakka writes `calendar.json` every five minutes. Upgrade the publisher first
and check that the snapshot includes `complete: true`. The website serves
`GET /calendar.ics` with optional `?reminder=15`. Filter by the exact published
game label with `?game=Splatoon+3&reminder=15` or `?game=Splatoon+3`.
Include the console suffix when present. A complete feed without matches
returns a valid empty calendar. The server validates the entire snapshot
before filtering. It returns HTTP 503 with
a five-minute retry interval for incomplete, invalid or missing snapshots,
data over 15 minutes old or timestamps more than one minute ahead. Check
clock sync, the shared mount and each configured game source if this persists.

For the linked Switch catalogue, configure the website with the same store
using `STORE_ADMIN_URL` and `STORE_ADMIN_KEY` (defaults to `NX_INTERNAL_KEY`).
The public `/eshop` page lists published apps with version labels and filtered
release excerpts. It caches the public fields for up to one minute. Pakka links
to `https://openpak.org/eshop` so check the destination before enabling delivery.

Super Mario Maker 2 stores maker follow relationships in `smm2.follows`
when PostgreSQL is configured. The service creates the table at startup.
Erasing either maker removes the relationship.

For core-backed Switch DataStore blob replacements, keep preparation
and completion on the same process. A replacement must have the same
owner and title. Prepare a new version after a server restart or after
15 minutes.

Deployment drift reports flag local builds separately from registry
updates. An update job marked in progress has started but has not yet
recorded an exit time. Compare the effective image with the release before
replacing a local build.

For Wonder and Super Mario Party Jamboree, pair NPLN v0.18.14 or later
with nx-share v0.1.5 or later. Give the share service private access to
the title health listeners for attachment uploads. The relay accepts a
single upload of up to 256 KiB per grant. Resumable uploads and attachment
download links are not supported for these titles.

Xbox 360 DNS owns `notice.xbox.com` and `nexus.passport.com`. These records
are intentionally absent from the website's signed console profiles.

For Splatoon 3 on NPLN v0.19.0 or later, pair with nx-share v0.1.6 or later so
capability-scoped attachment downloads (`GET /_openpak/s3/dl/<token>`) work
alongside uploads for plaza drawings, locker photos, and battle replays over
`NX_SPLATOON3_URL`. On NPLN v0.18.9 or later, a rejected `CommitDocuments` log
entry identifies the operation number, type, redacted path and reason.
Check whether a required document or attachment was missing. A rejected
batch applies none of its writes. A missing document on a read alone does
not establish that a write failed. Keep player identifiers and payloads
out of support reports.

## Minecraft Legacy Console Edition updates

With v0.4.21 or later, use the [Minecraft idle update timer](https://github.com/openpak/minecraft#updating-an-idle-relay)
on rootless Podman hosts. During an idle period remove
`AutoUpdate=registry` from the Minecraft relay Quadlet only, recreate the
container with the new release and install the updater and its user units.
Other services can keep their existing update policies.

The timer checks the latest image every five minutes and defers restarts
during active games and recent joins. Keep the authenticated
`POST /internal/drain` endpoint private on TCP 20270. It pauses new
connections for up to 45 seconds when idle. Use `/health` for monitoring.
Run pairing processes separately from the service container. Check
`openpak-minecraft-drain-update.service` in the user journal if a rollout
is delayed.

## Minecraft Legacy Console Edition world inspection

For Nintendo Switch Edition, point `MINECRAFT_SWITCH_NEX_URL` at the private
`switch-nex` Minecraft HTTP listener on port 22312. Supply its `NX_INTERNAL_KEY`
as `MINECRAFT_SWITCH_KEY` to the inspection process only. Run
`minecraft switchworlds` to check occupancy and compare the size and version
of each verified host's game data with Wii U Edition. The command reads
`GET /internal/minecraft/gatherings`. Keep that endpoint off the public network.

To compare both services in one run, set `MINECRAFT_NEX_URL` to the Wii U
private listener on port 22742 and supply its `MINECRAFT_INTERNAL_KEY`.
Run `minecraft switchworlds -with-wiiu`. Each row describes a separate native
world. The visibility label reflects the observed game setting. Unknown
formats return `unknown`. On Switch, `mapped: true` means the game data
matches a known layout and player count. It does not mean a Wii U player
can join. Never use these labels to authorize a join.

A matching size and version do not prove that the two editions can play
together. Cross-platform joins require the controlled pairing described below.

### Isolating a Switch host for a paired test

On the Minecraft instance of `switch-nex`, set `MINECRAFT_BRIDGE_PAIR`
before starting the service. Use two 16-digit hexadecimal Switch NSA IDs
separated by a colon, with the Switch host first and the Wii U guest's
linked Switch identity second. Keep identity enforcement and ticket
verification enabled. Invalid settings prevent startup. Check the IDs
against the linked accounts before opening a test world.

Use `pairswitch` or `pairauto` with the same accounts. Verify
`bridge_only: true` for this host in the private gatherings response.
Close the test world if the flag is missing. This limits the host's
worlds to the designated guest through the bridge, including between
guest visits. Friends may still see activity. Close the world and
remove the setting before restarting the idle service to resume native
hosting. Hosts on Wii U need separate native access controls.

### Testing a Switch Edition guest connection

Use only dedicated test accounts with linked Switch identities and an
accepted friendship. The private listener accepts PUT and DELETE at
`/internal/minecraft/peer`. Only the trusted bridge should hold the
`MINECRAFT_INTERNAL_KEY` bearer credential. A reservation counts as a
player and sends a probe to the IPv4 address in `MINECRAFT_SERVICE_STATION`
on a free UDP port in 22970–22979. Allow inbound traffic to the bridge on
those ports. On a multi-address host, set `MINECRAFT_RELAY_ADDR` to the
local Wii U relay address and port so replies use the correct interface.
To test, set `MINECRAFT_TEST_HOST` and `MINECRAFT_TEST_GUEST` to the two
test account IDs. Run `minecraft joinswitch -gathering ID` with the host
alone in a loaded online survival world and the guest signed out. A
reservation expires after 45 seconds without renewal.
Keep request and response bodies out of logs. This test can affect the
host's player list and does not enable cross-platform joining.

Use `joinswitch -gathering ID -chunks 8` to test game login, spawn and
conversion of eight world columns. The guest appears as BridgeTest and can
leave player data in the world. Use a disposable world.

For a Switch guest in a paired Wii U world, use Minecraft v0.4.23 or
later on the trusted bridge to display both names in the Switch player
list. Earlier versions could leave the guest row blank even during play.
The optional `TestSwitchLiveRelay` integration test for the opposite
direction also needs `MINECRAFT_RESOLVE_URL` and
`MINECRAFT_RESOLVE_KEY` to verify both linked Wii U identities.
Keep the real guest offline during the simulated join.

For a controlled Wii U trial, run `minecraft pairswitch -gathering ID`
with the same accounts and both listeners configured. It also needs the
account core and resolver settings used by the Minecraft service. The
host must have a Wii U identity. The listing can appear to the host’s
Wii U friends for up to 80 seconds. Only the selected guest can use the
relay. The relay checks friendship again on Switch. Keep the process
running while joining. Interrupt it normally to withdraw the listing.
Before repeating a trial, check that the Wii U roster includes the host.
Older Wii U listeners can return an empty roster after withdrawal. If that
happens, reopen the world on Switch and use its new gathering ID.
Use a test account whose friends are all testers. Use Minecraft service
v0.4.10 or later for Switch multi-block updates. In a controlled test
on 2026-12-22, a Quay guest joined a Harbor survival world, mined and
replaced sand placed by the host, then rejoined after the host saved
and reopened the world. Both players saw the changes. This covers one
world and two emulator clients. General Wii U hosting for Switch guests and
general cross-platform discovery remain unsupported.

For automatic discovery within the configured pair, use Minecraft service
v0.4.11 or later on both the relay and the command line. Run one
`minecraft pairswitch -watch` process with the same account settings
instead of supplying a gathering ID. Start it before the host opens the
world. It checks every five seconds and lists a single open, unrestricted
survival world while the host is alone. When the host saves and reopens
the world or the guest leaves, wait for a fresh listing and reopen the
Wii U Join tab. The watcher withdraws occupied, closed and ambiguous
listings. Interrupt it normally to remove the last listing. The host's
other Wii U friends may see the listing, but only the configured guest
can use the relay.

For a Switch host who wants to accept any eligible direct friend, use
v0.4.22 or later on both the relay and command line. Stop the host's
other watchers. Run one `minecraft friendswitch` process with the same
service settings as `pairswitch -watch`. Set `MINECRAFT_SWITCH_ACCOUNT`
to the host's core account ID. Leave `MINECRAFT_TEST_GUEST` and
`MINECRAFT_WIIU_ACCOUNT` unset. Both players need linked accounts on
both systems. The same solo world restrictions apply. Open the Join tab
on Wii U after the host opens the world. The relay checks friendship
and the current listing before reserving the guest slot. Interrupt the
watcher normally to withdraw the listing. Use `pairswitch` to limit
access to one specific guest. Wii U hosting still requires a pair.

Starting with v0.4.17 the paired Switch host needs a linked Wii U account
with an account name. A friend-list entry alone is insufficient. The relay
uses the existing internal account resolver and checks that the name belongs
to the host's Wii U player ID. Keep the resolver private.

If Wii U reports a friends-only error, check the linked accounts and
the relay's final session log. With `prelogin=true` and `login=false`,
the guest received no world data. A two-player roster alone does not
confirm a successful join. Keep the existing friend restrictions in place.

With v0.4.17 a paired Wii U guest joined a friends-only Switch survival
world, respawned after drowning and resumed mining and placing blocks.
The session lasted more than five minutes. A separate Switch superflat
save exposed a horse data mismatch. Use v0.4.18 or later for the horse
field translation. With that fix, a Wii U guest respawned twice and
continued mining and placing blocks on the same save for over five
minutes. Use v0.4.19 or later for Set Day and Set Night notifications.
The superflat preview can still say Normal. Keep these tests on disposable worlds.

With v0.4.12, a paired Wii U guest rejoined a saved Switch world and
played for over five minutes. For the other direction, a developer test
used a simulated Switch guest in a Wii U superflat world. It received
400 terrain columns and block changes. The test stopped in a normal
survival world when it encountered a block ID outside the Switch range.
The experimental reverse relay has a private Switch reservation endpoint
at `/internal/minecraft/host` on TCP 22312. Keep it accessible only to
trusted bridge processes. It takes the source Wii U gathering and a pair
of linked friends. The resulting Switch session is private to the selected
guest. A loopback test exchanged messages over UDP with both active
and passive guests. For a paired trial, a trusted bridge can PUT a
separate listing to `/internal/minecraft/listing` on the private
Switch account listener (TCP 20070). The live client test renews both
every ten seconds and deletes them on exit. Only the paired guest gets
a refresh when the listing changes or expires.
Privacy settings and native Switch activity take precedence. On 2026-12-23, a paired Nintendo Switch Edition 1.0.17 guest in Harbor
joined a saved Peaceful superflat world hosted by Wii U Edition in Quay.
Both players saw each other mine blocks. The guest collected and placed
dirt, left and rejoined, then joined again after the host saved and
reopened the world. The trial received all 400 terrain columns.
To repeat this limited trial, connect both games online first. Run
`minecraft pairwiiu -gathering ID` with the current Wii U gathering ID
on the trusted bridge. Configure the linked Wii U host and Switch guest
as `MINECRAFT_TEST_HOST` and `MINECRAFT_TEST_GUEST`. The bridge requires
the Wii U listener and account resolver settings, private templates,
`MINECRAFT_SERVICE_STATION`, a specific local IPv4 address and free UDP
port in `MC_WIIU_BIND`, and the private `MC_SWITCH_BRIDGE_KEY` and
`NX_INTERNAL_KEY` credentials. The command resolves both Wii U identities
and serves one guest for up to five minutes including discovery. Reopen
Play Game and select Join. Run the command again for each rejoin.

Use a saved Peaceful superflat world with blocks supported by both
editions. The bridge checks terrain as it arrives. It cannot inspect
unloaded areas before the guest joins. If a column or block update
cannot be translated exactly, the session ends without sending that
update. From v0.4.24, both `pairwiiu -watch` and `pairauto` skip that
Wii U gathering for the rest of the process. Open a compatible world
to get a new gathering. A new ID does not guarantee compatibility.

Pairing alone limits admission through the bridge. Native friends can still
join a world through its own console network. For private testing, use
isolated accounts with only the intended participants as friends.

For repeated joins, run one `minecraft pairwiiu -watch` process on the
trusted bridge instead. Use the same two linked accounts and settings.
Enable Online Game on Wii U. The watch looks for one eligible saved
Peaceful superflat world every five seconds between sessions. It skips
ambiguous or occupied worlds and follows a new gathering after a reload.
If the Switch Join tab is empty, reopen Play Game. Watch mode keeps
the connection open past five minutes while the guest remains active
and authorized. Stop it with SIGINT or SIGTERM.

With the saved Peaceful superflat fixture, a Switch Edition guest can
respawn after a fatal fall and resume mining and placing blocks without
rejoining. The preview still describes the level as Normal. Keep this
trial separate from general discovery and normal survival worlds.

Use v0.4.21 or later for Switch guests moving items in their inventory.
Earlier bridges can disconnect on Quick Move. In paired tests, both
editions moved a stack between slots and placed the block. The Wii U
guest remained connected for over ten minutes on a normal Switch save.

For automatic host selection in v0.4.20 or later, run one
`minecraft pairauto` process on the trusted bridge. Stop any directional
watchers for this pair first. Set `MINECRAFT_WIIU_ACCOUNT` and
`MINECRAFT_SWITCH_ACCOUNT` to the two linked core account IDs, keeping
each assigned to its console. Use the Wii U trial settings plus
`MINECRAFT_SWITCH_KEY`, `MINECRAFT_CORE_ADDRESS` and
`MINECRAFT_CORE_INTERNAL_KEY`. The process uses the local Switch services
on TCP 22312 and 20070. Keep both ports private.

Open one supported online world at a time. Close it before swapping
hosts. The Wii U host still needs the tested saved Peaceful superflat
world. The other player can select Join without restarting the bridge.
The list may take a minute to refresh. Other Wii U friends may see
the Switch host's listing. Admission remains limited to the paired guest.

## Minecraft Bedrock on Switch

Deploy playfab v0.4.3 or later before nx-baas v0.62.21 or later.
Set `NX_PLAYFAB_URL` to the internal PlayFab listener on port 22650.
The proxy routes `20ca2.playfabapi.com` to the same service as Core Keeper.
Minecraft logins require a Nintendo service-account token for Switch application
`0100D71004694000`. Player records and tickets are scoped to PlayFab title `20CA2`.

This covers Nintendo service-account login and entity token exchange. The Switch
client login flow still needs confirmation. Xbox sign-in, Realms, Marketplace
and featured server discovery remain outside this integration.

## Grounded on Switch

Grounded (`01006F301AE9C000`) runs across five OpenPak services:

- **`switch-nex` (`grounded`, port base `23240`):** serves Nintendo NEX
  (`0x46D0AE00`, SNI `g46d0ae00-lp1.s.n.srv.nintendo.net`) for login and
  Switch-only `MatchmakeExtension` sessions. Inject the NEX access key at
  runtime via `NEX_ACCESS_KEY_GROUNDED` (or `NEX_ACCESS_KEYS_FILE`) and add the
  Traefik TCP passthrough route (`deploy/nex-grounded.yml`).
- **`nx-baas`:** forwards `db8c6.playfabapi.com` to `NX_PLAYFAB_URL` (`:22650`),
  and streams `as-maine-sharedsave-prod.azurewebsites.net` and
  `as-maine-playground-prod.azurewebsites.net` to `NX_GROUNDED_URL` (`:23580`).
- **`playfab` (`DB8C6`):** serves Nintendo service-account login, player
  profiles, user data, friends (including `XboxInfo.XboxUserId` for Crossplay
  discovery), Xbox account linking, CloudScript Revision 80 game rooms, the
  Party QoS beacon (`PLAYFAB_QOS_ADDR=:3075`), and the embedded PlayFab Party
  1.8.5 DTLS 1.2 / XRNM 1.5 / Cofa 3.9 relay. Set `PLAYFAB_PARTY_ADDR=:22653`,
  `PLAYFAB_PARTY_HOST=<reachable host or IPv4>`,
  `PLAYFAB_PARTY_CERT_DIR=/app/state`, and `XBL_INTERNAL_URL=http://127.0.0.1:23513`
  (plus `XBL_INTERNAL_KEY` if distinct from `WEBSITE_INTERNAL_KEY`), and open UDP
  `22653` through host and cloud firewalls alongside UDP `3075`.
- **`xbl`:** serves Cross-Platform Play XAL/SISU/XSTS (`000000004027A245` →
  TitleId `2105342780`, retail `RETAIL` sandbox), NSAL entries for both `-prod`
  and `-dev` SharedSave/Playgrounds relying parties, MPSD `GameSession01`
  (including `search` and `activity` handles), RTA, social/presence, and
  `POST /internal/v1/xsts/verify` on `XBL_INTERNAL_ADDR` (`:23513`,
  loopback-published as `127.0.0.1:23513:23513` when `playfab` runs on host
  networking). Also set `XBL_INTERNAL_URL=http://openpak-xbl:23513` (and
  matching `XBL_INTERNAL_KEY` / `WEBSITE_INTERNAL_KEY`) on `openpak-website` so
  `/link` can look up and approve device codes.
- **`grounded` (`groundedd`, ports `23580` HTTP / `23581` health + erasure):**
  serves Shared Worlds (`as-maine-sharedsave-prod.azurewebsites.net`) and
  Community Playgrounds (`as-maine-playground-prod.azurewebsites.net`), backed
  by its own PostgreSQL database (`GROUNDED_DATABASE_URL`), persistent save/map
  blob volume (`/app/data`), and `XBL_INTERNAL_URL` for XSTS token exchange. Add
  both Azure hostnames to the signed Switch NetProfile ceiling and
  `netprofile-platforms.yml`.
- **Rewards integration:** set `REWARDS_EVENTS_URL` and `REWARDS_EVENTS_KEY` on
  `switch-nex` (`grounded`), `playfab`, and `grounded` (`groundedd`).
  Switch-only co-op sessions report `game_sessions.grounded` from `switch-nex`,
  Crossplay PlayFab Party sessions report `game_sessions.grounded` from
  `playfab` without double-counting NEX rooms, and `groundedd` reports Shared
  Worlds and Community Playgrounds milestones and upvotes.

Standard Co-op Worlds, Cross-Platform Play, Shared Worlds, Community
Playgrounds, and OpenPak Rewards missions are all hosted by this stack.

## Minecraft Bedrock on Switch

Minecraft (`0100D71004694000`, `v1.26.71+`, PlayFab TitleId `20CA2`) runs
across five OpenPak services (separate from legacy *Minecraft: Nintendo Switch
Edition* `01006BD001E06000` on `switch-nex` port `22310`):

- **`npln` (`NPLN_TITLE=minecraft-bedrock`, tenant `t-b4c1082f-lp1`, ports
  `21132` gRPC/TLS / `21133` health / `24580` session):** serves Nintendo Switch
  NPLN authentication, friends, presence, and local-network Switch multiplayer
  sessions (`t-b4c1082f-lp1.lp1.t.npln.srv.nintendo.net`).
- **`nx-baas`:** forwards both `20ca2.playfabapi.com` and
  `b980a380.minecraft.playfabapi.com` to `NX_PLAYFAB_URL` (`:22650`), and
  streams `*.minecraft-services.net`, `signals.minecraft.net`,
  `launch.minecraft.net`, `marketplace.minecraft.net`, and
  `*.realms.minecraft.net` (including WebSocket upgrades for NetherNet
  signaling) to `NX_MINECRAFT_BEDROCK_URL` (`:23590`).
- **`playfab` (`20CA2`):** serves both `20ca2.playfabapi.com` and custom host
  `b980a380.minecraft.playfabapi.com`, `master_player_account` EntityTokens,
  `LoginWithCustomID`, `LoginWithXbox`, `LoginWithNintendoServiceAccount`,
  `GetTitlePublicKey`, publisher data, Catalog v2, Lobby/Match/PubSub stubs, and
  `POST /internal/v1/entity/verify` for `bedrockd`.
- **`xbl`:** serves MSA device-code sign-in (`00000000441CC96B` → Xbox TitleId
  `2047319603` / `0x7A079E33`, SCID `00000000-0000-0000-0000-00007a079e33`,
  displayed as `Minecraft` on `/link`), NSAL relying parties for
  `*.minecraft-services.net` / `*.minecraft.net`, 40-member MPSD sessions,
  Xbox social/clubs/presence, and `POST /internal/v1/xsts/verify`.
- **`minecraft-bedrock` (`bedrockd`, ports `23590` HTTP+WS / `23591` health +
  erasure):** serves Discovery (`client.discovery.minecraft-services.net`),
  ES384 `MCToken` & 2-link multiplayer certificate chain signing
  (`authorization.franchise.minecraft-services.net`), NetherNet WebRTC
  Signaling + coturn TURN REST credentials
  (`signaling-*.franchise.minecraft-services.net`), Parties & Invites,
  PostgreSQL-backed Screenshot Gallery & Realms Stories, Featured Community
  Servers (`gatherings*.franchise.minecraft-services.net`), and OpenPak
  Rewards-backed Dressing Room cosmetics (original OpenPak Capes and Explorers
  Skin Pack served over `/public/openpak/`). Add `.minecraft-services.net` and
  `.minecraft.net` to the signed Switch NetProfile ceiling (`openpak-policy
  ceiling add`) and `platforms.yml`.
- **Rewards integration:** set `REWARDS_EVENTS_URL` and `REWARDS_EVENTS_KEY` on
  `npln` (`minecraft-bedrock`) and `bedrockd`, plus `REWARDS_WALLET_URL` /
  `REWARDS_WALLET_KEY` on `bedrockd`. Co-op play, world hosting, 4-player
  worlds, gallery uploads, and featured server joins emit Rewards milestones,
  and all 47 original OpenPak Bedrock items across all 7 content types (Capes,
  Skin Packs, Character Creator Persona pieces, Custom Emotes, Resource Packs,
  Playable World Templates, and Behavior Add-Ons) plus 4 mission-linked profile
  badges and 2 profile titles redeem from the player's OpenPak Rewards wallet
  (`migrations/0041_minecraft_bedrock_rewards.sql`,
  `migrations/0048_minecraft_bedrock_full_catalog.sql`), with recurring annual
  UTC `MM-DD` seasonal windows gating Winter, Spring, Summer, and Autumn items.

## Minecraft Legends on Switch

Minecraft Legends (`01007C6012CC8000`, update `v720896` / `1.18.19068.0`,
NEX game server `21222200`, PlayFab TitleId `1401D`, Xbox TitleId
`1639060910` / SCID `00000000-0000-0000-0000-000061b215ae`) runs across five
OpenPak services:

- **`openpak-switch-minecraft-legends` (`switch-nex`, port base `23250` —
  `23250/tcp` auth, `23251/tcp` secure, `23252/tcp` health):** handles
  `g21222200-lp1.s.n.srv.nintendo.net` (Traefik TCP passthrough route
  `deploy/nex-minecraft-legends.yml`), Switch-only `MatchmakeExtension`
  gatherings (`FindByParticipant`, `JoinEchoSession`, `JoinRecapParticipate`),
  and `MessageDelivery` (`0x1B`). Provide the title access key in
  `NEX_ACCESS_KEYS_FILE` under `"minecraft-legends"` and open TCP `23251`
  externally (plus internal `23250-23252` from the container network).
- **`nx-baas`:** forwards `1401d.playfabapi.com` to `NX_PLAYFAB_URL` (`:22650`),
  `*.minecraft-services.net` (including WebSocket upgrades for NetherNet v1
  signaling) to `NX_MINECRAFT_BEDROCK_URL` (`:23590`), and handles Switch
  friend invitations (`five.nintendo.net` + `nx-penne`).
- **`playfab` (`1401D`):** serves `1401d.playfabapi.com` for Nintendo
  service-account login, Xbox account login/linking
  (`/Client/LinkNintendoServiceAccount`, `/Client/UnlinkNintendoServiceAccount`,
  `transferDeviceAccountToXBLAccount` CloudScript), 24-hour entity tokens
  formatted with millisecond precision (`.000Z`), entity data
  (`/Object/GetObjects`, `/Object/SetObjects`), and `POST /internal/v1/entity/verify`.
- **`xbl`:** serves MSA device-code sign-in (`00000000445D26CC` → Xbox TitleId
  `1639060910`, displayed as `Minecraft Legends` on `/link`), RTA presence and
  friends, and 8-member MPSD sessions (`BadgerLobby_4p` / `BadgerLobby_8p`)
  with exact 64-bit `WebRTCNetworkId` preservation.
- **`minecraft-bedrock` (`bedrockd`, ports `23590` HTTP+WS / `23591` health +
  erasure):** serves Discovery (`1.18.*` builds return `playfabTitleId: "1401D"`),
  `authorization.franchise.minecraft-services.net` session start, and NetherNet
  v1 flat WebRTC signaling (`/ws/v1.0/signaling/{networkId}` with `TurnAuthServers`
  `Password` credentials and `Type: 1` peer signal relay) backed by `coturn`.
- **Rewards integration:** set `REWARDS_EVENTS_URL` and `REWARDS_EVENTS_KEY` on
  `bedrockd` (and `switch-nex`) so active multiplayer sessions emit
  `game_sessions.minecraft-legends` for the Minecraft Legends missions,
  *Overworld Banner Bearer* badge, and *Banner Hero* / *Piglin Vanquisher*
  profile titles (`migrations/0049_minecraft_legends_rewards.sql`).

## Core Keeper on Switch

Core Keeper (`010070201D1BA000`, PlayFab TitleId `94845`) runs across three
OpenPak services:

- **`openpak-core-keeper` (NPLN tenant `t-b0546eeb-lp1`, `24570/tcp`):** serves
  NPLN authentication, `Friends`, and `PresenceService` attributes so friends
  discover active hosted worlds under `Join Online Game`.
- **`nx-baas`:** forwards `94845.playfabapi.com` to `NX_PLAYFAB_URL` (`:22650`)
  and handles Switch `myPage` online play invitations (`Invite Players`).
- **`playfab` (`94845`):** serves Nintendo service-account login, entity token
  exchange, the Party QoS beacon (`PLAYFAB_QOS_ADDR=:3075`), and the embedded
  PlayFab Party DTLS 1.2 / XRNM 1.5 / Cofa 3.10 relay (`PLAYFAB_PARTY_ADDR=:22653`,
  `PLAYFAB_PARTY_HOST=<reachable host or IPv4>`, `PLAYFAB_PARTY_CERT_DIR=/app/state`).
  Open UDP `3075` and UDP `22653` through host and cloud firewalls alongside
  TCP `24570`.
- **Rewards integration:** set `REWARDS_EVENTS_URL` and `REWARDS_EVENTS_KEY` on
  `playfab` to report active Core Keeper Party sessions under
  `game_sessions.core-keeper` (including the `first-session-core-keeper`
  mission and `badge-first-core-keeper` badge).

## DOOM + DOOM II on Switch

DOOM + DOOM II (`01008CB01E52E000`, update `v1.0.6` / `393216`, PlayFab TitleId
`A0C71`) runs across two OpenPak services with zero Bethesda.net account
requirement for online multiplayer:

- **`nx-baas`:** forwards `a0c71.playfabapi.com` (including WebSocket upgrades
  for PlayFab PubSub SignalR) to `NX_PLAYFAB_URL` (`:22650`), and serves the
  Switch NSO membership check bridge at
  `POST https://nso-bridge.game.idtech.services/api/token` (verifying the Switch
  NSA JWT and returning `{"claims":{"nintendo":{"hm":true}}}`). Ensure
  `nso-bridge.game.idtech.services` is listed under `switch.exact` in
  `netprofile-platforms.yml` and `.nso-bridge.game.idtech.services` is in the
  signed Switch redirect ceiling (v25+).
- **`playfab` (`A0C71`):** serves `a0c71.playfabapi.com` for Nintendo
  service-account login, title/user data, friends, friend tags, player reports,
  `/CloudScript/ExecuteFunction` room codes (`PushRoomcodeItem`, `GetRoomcode`,
  `DeleteRoomcodeItem`), PlayFab Multiplayer Lobbies (`/Lobby/*`), the PlayFab
  PubSub SignalR hub (`POST /pubsub/negotiate` + WebSocket `GET /pubsub`
  supporting both JSON and MessagePack Hub Protocols for real-time `lobbyChanges`
  and subscription notifications), the Party QoS beacon (`PLAYFAB_QOS_ADDR=:3075`),
  and the embedded PlayFab Party DTLS 1.2 / XRNM 1.5 / Cofa 3.10 relay
  (`PLAYFAB_PARTY_ADDR=:22653`, `PLAYFAB_PARTY_HOST=<reachable host or IPv4>`).
- **Rewards integration:** set `REWARDS_EVENTS_URL` and `REWARDS_EVENTS_KEY` on
  `playfab` so active multi-player DOOM + DOOM II Party sessions emit
  `game_sessions.doom-plus-doom-ii` (daily online session points and the
  first-session badge).

## ASTRONEER on Switch

ASTRONEER (`0100E63013E60000`, NEX server `2EE4D000`, PlayFab TitleId `5EA1`)
runs across three OpenPak services:

- **`openpak-switch-astroneer` (`switch-nex`, port base `23180` — `23180/tcp`,
  `23181/tcp`, `23182/tcp`):** handles `g2ee4d000-lp1.s.n.srv.nintendo.net`
  NEX auth, secure sessions, matchmaking gatherings (`CreateMatchmakeSession`,
  `GetPlayingSession`, `JoinMatchmakeSession`), and NAT traversal (`InitiateProbe`)
  for up to 4-player online co-op.
- **`nx-baas`:** verifies Nintendo service-account tokens via
  `/internal/switch/identity` and delivers Switch `myPage` online play
  invitations (`Invite Friend`).
- **`openpak-astroneer` (`ghcr.io/openpak/astroneer:latest`, `:23560` HTTP /
  `:23561` health, volume `/app/state`):** serves `5ea1.playfabapi.com`
  (`LoginWithNintendoServiceAccount`, `GetTitleData`, `GetTitleNews`,
  `GetCatalogItems`, `GetStoreItems`, `GetUserInventory`, `GetPlayerCombinedInfo`,
  `PurchaseItem`, `GetUserData` / `UpdateUserData`, `ExecuteCloudScript`).
  Configure `NX_INTERNAL_URL`, `REWARDS_EVENTS_URL`, `REWARDS_EVENTS_KEY`,
  `ASTRONEER_REWARDS_GAME=astroneer`, and `ASTRONEER_STATE_DIR=/app/state` to
  link EXO Outfitters QBITS (`QB`) 1:1 to OpenPak Rewards points across the
  full 605-item `v1.47.12.0` catalog (37 base + 568 unlockables including 49
  bundles with automatic bundle expansion; no real-money QBITS packs).
- **Rewards integration:** set `REWARDS_EVENTS_URL` and `REWARDS_EVENTS_KEY` on
  `openpak-switch-astroneer` to report online co-op sessions under
  `game_sessions.astroneer` (including `first-session-astroneer` and
  `badge-first-astroneer`).

## Moving Out 2 (Switch)

Moving Out 2 (`010065D018172000`, `v1.3.315`) pairs the Team17 backend
(`openpak-t17`, `ghcr.io/openpak/t17:latest`) with Photon Fusion ClientServer
relay (`openpak-photon`, AppId `650d98d6-15a5-4d4d-ab55-542bf261e522`):

- **Routing:** terminate TLS in Traefik for `directory.t17service.com`,
  `xplay.t17service.com`, and `game.t17service.com` and forward HTTP/WebSocket
  traffic to `openpak-t17:22630` (health and account erasure live on `:22631`).
- **Database (`T17_DATABASE_URL`):** persists player BAAS/T17 handle mappings
  (`t17_accounts`), Rewards session clocks (`t17_session_clock`), player storage
  slots such as `RecentlyMetPlayers_v1` (`t17_storage`), pending session invites
  (`t17_invites`), and Cross-Play social state (`t17_friends`,
  `t17_friend_invites`, `t17_blocks`).
- **Auth verification:** set `T17_JWKS_URL` and `T17_JWKS_HOST` to your
  `nx-baas` JWKS endpoint so `POST /prod/auth/get-token` verifies Switch BAAS
  `id_token` signatures.
- **Rewards integration:** set `REWARDS_EVENTS_URL`, `REWARDS_EVENTS_KEY`, and
  `REWARDS_EMIT_DATABASE_URL` on `openpak-t17` to report
  `game_sessions.moving-out-2`, `moving_out_2_sessions_hosted`, and
  `moving_out_2_full_crew` (do not map Moving Out 2 in `OPENPAK_PHOTON_REWARDS`,
  as `openpak-t17` is the authoritative session reporter).

## Switch title updates

If you use the Switch NEX drain timer, put per-title image pins in the base
Quadlet or its `.container.d/*.conf` files. The updater skips titles whose
last image setting differs from its configured release image. Reload the user
manager after changing a pin and check `sh deploy/drain-update.sh --dry-run`
before restarting an idle title.

## Storage and rewards delivery

Monitor free space on the filesystems holding PostgreSQL and object storage.
Leave space for backups, database maintenance and temporary uploads. An object
store can refuse new uploads while existing files still download normally.
Test a small upload, read it back and remove the test object after recovery.

When adding Switch BAAS, back up its entire database, including presence
renewals. Track table sizes including PostgreSQL TOAST storage. Repeated
updates to a large JSON document can use much more space than the current
records occupy.

For Achievements and Leaderboards with rewards enabled, set
`REWARDS_EMIT_DATABASE_URL` to the event database address reachable from
each container. To wire live game servers to the achievements service
(`openpak-achievements:20221`), set `XBL_ACHIEVEMENTS_ADDR` on `xbl` (covering
Minecraft, Minecraft Dungeons, Minecraft Dungeons II, Minecraft Legends, and
Grounded), `DEMONWARE_ACHIEVEMENTS_ADDR` on `demonware` (Crash Team Racing
Nitro-Fueled), and `ASTRONEER_ACHIEVEMENTS_ADDR` on `astroneer`, paired with
`ACHIEVEMENTS_INTERNAL_KEY` (or the per-service `*_ACHIEVEMENTS_KEY`). On a private container network use the database service name
and its internal port. Verify both processes report a durable queue in
PostgreSQL. If many game servers share the emit database, a transaction pool can reduce
idle database sessions. Route only the emit URL through it. Enable support for
protocol-level prepared statements and verify durable delivery before migrating
more clients. If a client is buffering events in memory, restore connectivity
and check delivery before restarting it.

### Shared wallet administration

Set `PAKKA_REWARDS_URL` and `PAKKA_REWARDS_ADMIN_KEY` on Pakka. Keep the
admin key on the server. Use the operator command `pakka rewards missions ACTOR_ID`
to review existing missions and `pakka rewards metrics ACTOR_ID` to check
event limits. Supply the acting administrator's OpenPak account ID.

To enable automatic credit, review the complete mission definition and set
`auto_claim` to true. Submit it with
`pakka rewards missions ACTOR_ID MISSION_ID < mission.json`. This replaces
the definition. Preserve prerequisites, item grants, dates and point values.
Existing eligible progress can pay on the next refresh. Test with an isolated
account before changing a live mission. Setting the flag back to false leaves
prior payments intact.

For games that issue incremental cosmetic currency, review the metric before
setting `points_per_unit`. Use a server-verified sum with a stable event ID.
A rate of one adds one point per verified unit. Leave the rate at zero for
ordinary progression, balance reads and activity already paid by missions.
The daily unit cap multiplied by the rate must be at most 1,000. Events
crossing the cap wait for review. Set the rate explicitly to zero to disable
new awards. Omitting it preserves the current setting.
