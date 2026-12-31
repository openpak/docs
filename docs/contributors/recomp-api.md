# Recomp & Native-Port API

OpenPak supports statically recompiled console games and native game runners ("recomps") as a
first-class third-party client class on the OpenPak network. Because a recompiled Switch binary
speaks the same game protocols on the wire (`acbaa`, `switch-nex`, `npln`, `nn-nncs`, `nx-bcat`),
players on Windows, macOS, Linux, Android, and iOS can cross-play directly with real CFW consoles
and Harbor using one OpenPak account.

This API is plain HTTPS + JSON + OAuth 2.0 PKCE (`S256`) with **no GPL library dependency**, so
MIT, BSD, MPL, and GPL projects can integrate cleanly.

## 1. Registering a `client_id`

Production sign-in and game-token minting are locked to **registered `client_id`s** (`recomp-<slug>`).
Each registration binds:

- **`client_id` / `slug`:** canonical identifier `recomp-<slug>` (lowercase `[a-z0-9_-]`, max 32 chars,
  e.g. `recomp-horizons`, `recomp-nxnative`, `recomp-droidplay`, `recomp-opensmash`).
- **`display_name`:** player-facing project name shown on the OAuth consent page, in cross-console
  friend presence (e.g. *"Playing Animal Crossing: New Horizons on Project Horizons"*), and on
  `openpak.org/titles` as **`<Project Name> (Recomp)`**.
- **`repo_url`:** public HTTPS source repository URL (BYOC / bring-your-own-copy projects only; no
  ROMs, keys, or firmware).
- **`oses`:** supported host OSes (`windows`, `macos`, `linux`, `android`, `ios`).
- **`redirect_schemes` (optional):** custom mobile URI schemes for Android/iOS (e.g. `horizons` for
  `horizons://openpak/callback`). RFC 8252 loopback URIs (`http://127.0.0.1:<port>/...` and
  `http://[::1]:<port>/...`, port `1024..65535`) are automatically allowed for all registered clients.

To request a `client_id` for your project, reach out on the OpenPak Discord or open an issue on
GitHub with your project name, repository URL, target game(s)/versions, and supported OSes.

## 2. OAuth 2.0 + PKCE (`S256`) Sign-in

Never prompt for OpenPak passwords inside a recomp. Open the user's browser to OpenPak's OAuth
consent flow:

1. Generate a high-entropy `code_verifier` (43–128 chars, `[A-Za-z0-9-_]`) and
   `code_challenge = base64url(SHA-256(code_verifier))`.
2. Start a temporary loopback listener on `http://127.0.0.1:<ephemeral-port>/callback` (or use your
   registered mobile URI scheme).
3. Open:

   ```text
   https://openpak.org/oauth/authorize
     ?client_id=recomp-<slug>
     &response_type=code
     &redirect_uri=http://127.0.0.1:<port>/callback
     &scope=identity+friends+presence+game:switch+bcat
     &state=<random-state>
     &code_challenge=<challenge>
     &code_challenge_method=S256
   ```

4. Exchange the returned authorization `code` at `POST https://openpak.org/oauth/token`
   (`application/x-www-form-urlencoded`):

   ```text
   grant_type=authorization_code
   &client_id=recomp-<slug>
   &code=<code>
   &redirect_uri=http://127.0.0.1:<port>/callback
   &code_verifier=<verifier>
   ```

   Response (`200 OK`):

   ```json
   {
     "access_token": "opra_...",
     "refresh_token": "oprr_...",
     "token_type": "Bearer",
     "expires_in": 3600,
     "scope": "bcat friends game:switch identity presence",
     "client": "recomp-horizons"
   }
   ```

5. Refresh expired access tokens with `grant_type=refresh_token` (`POST /oauth/token`). Refresh
   tokens rotate on every use; replaying a previously rotated token revokes the token family.
6. On sign-out, call `POST https://openpak.org/oauth/revoke` with `token=<access_or_refresh_token>`.

### Available scopes

| Scope | Permission |
|---|---|
| `identity` | Read OpenPak handle, display name, and linked Switch identity (`pid`, `baas_id`, `friend_code`) |
| `friends` | Read friend list & pending requests, and send/accept/decline/remove requests |
| `presence` | Publish online/in-game status, client slug, and host OS |
| `game:switch` | Mint short-lived (1 hour) Switch BAAS `id_token`s for game servers |
| `bcat` | Read public title BCAT event files |

## 3. Client & OS Identification (`X-OpenPak-Client`)

Send this header on every API call (and optionally include `"os"` in JSON bodies):

```http
X-OpenPak-Client: recomp-<slug>/<version> (<os>)
```

Examples:

- `X-OpenPak-Client: recomp-horizons/1.2.0 (android)`
- `X-OpenPak-Client: recomp-nxnative/0.9.4 (ios)`
- `X-OpenPak-Client: recomp-opensmash/0.5.0 (linux)`

Valid `<os>` tokens: `windows`, `macos`, `linux`, `android`, `ios`.

Reporting the host OS lets OpenPak automatically verify your project's per-OS cells
(`Windows`, `macOS`, `Linux`, `Android`, `iOS`) on `https://openpak.org/titles` from live online
playtime, and displays the player's platform cleanly in presence. The server always binds the
`client` slug from the authenticated OAuth `client_id` so one project cannot spoof another.

## 4. REST Endpoints (`https://openpak.org/api/recomp/v1/...`)

### Public endpoints (no bearer required)

| Method & Path | Purpose |
|---|---|
| `GET /api/recomp/v1/endpoints` | Discovery document returning Switch server & secondary NAT-check targets (`switch.server`, `switch.nat`, IPv6 variants, redirected Nintendo domains, and OAuth URLs). Never hardcode server IPs. |
| `GET /api/recomp/v1/tls-pins` | Returns `{"pins": ["<base64-sha256-spki>", ...], "updated_at": "..."}` over HTTPS so recomp `nn::ssl` pinners survive certificate rotation without shipping a new build. |
| `GET /api/recomp/v1/status` | Service health summary (`overall`, `services[]`) for in-game status screens. |
| `GET /api/recomp/v1/clients` | Public list of active registered recomp projects (`client_id`, `slug`, `display_name`, `compat_label`, `repo_url`, `oses`). |
| `GET /api/recomp/v1/bcat/{title}` | BCAT manifest for a 16-hex Switch title ID. |
| `GET /api/recomp/v1/bcat/{title}/{dir}/{file}` | Raw BCAT delivery file. |

### Authenticated endpoints (`Authorization: Bearer <access_token>`)

All authenticated endpoints require an active OpenPak account with a verified email address.

| Method & Path | Scope | Request / Response |
|---|---|---|
| `GET /api/recomp/v1/me` | `identity` | Returns `account_id`, `handle`, `display_name`, `pid`, `baas_id`, `friend_code`, `username`, `country`. Auto-provisions the Switch identity on first sign-in. |
| `POST /api/recomp/v1/switch/id-token` | `game:switch` | Body: `{"title_id": "01006f8002326000", "os": "android"}` (both optional if `os` is in `X-OpenPak-Client`). Returns `{"id_token", "expires_in": 3600, "pid", "baas_user_id", "friend_code", "nickname"}`. Pass `id_token` directly to the game's `nn::account` BAAS token hook. |
| `GET /api/recomp/v1/friends` | `friends` | Returns `{"friends": [...], "incoming": [...], "outgoing": [...]}` with each friend's `pid`, `name`, `friend_code`, and live `presence` (`status` 0/1/2, `app_id`, `platform`, `client`, `label`). |
| `POST /api/recomp/v1/friends/request` | `friends` | Body: `{"friend_code": "SW-1234-5678-9012"}` or `{"pid": ...}`. |
| `POST /api/recomp/v1/friends/accept` | `friends` | Body: `{"pid": ...}` or `{"friend_code": "..."}`. |
| `POST /api/recomp/v1/friends/decline` | `friends` | Body: `{"pid": ...}` or `{"friend_code": "..."}`. |
| `POST /api/recomp/v1/friends/remove` | `friends` | Body: `{"pid": ...}` or `{"friend_code": "..."}`. |
| `POST /api/recomp/v1/presence` | `presence` | Heartbeat every 45–60 seconds (90–120s server lease). Body: `{"namespace": "switch", "title_id": "01006f8002326000", "state": "online" \| "online_play" \| "offline", "os": "android", "app_detail": ""}`. Updates Switch/Harbor friend lists, cross-console presence, and core playtime sessions. |

## 5. DNS Redirection & TLS Pinning (Switch)

When OpenPak online mode is enabled:

1. Resolve `nncs2-*.n.n.srv.nintendo.net` (and secondary NAT-check hosts) to `switch.nat` from
   `/api/recomp/v1/endpoints` (UDP 10025).
2. Resolve all other `*.nintendo.net`, `*.nintendo.com`, `*.nintendowifi.net`, and
   `*.nintendo.co.jp` hosts to `switch.server` from `/api/recomp/v1/endpoints`.
3. In your `nn::ssl` HLE layer, verify the peer certificate's SubjectPublicKeyInfo (SPKI) SHA-256
   base64 hash against the pins returned by `GET https://openpak.org/api/recomp/v1/tls-pins` (refetch
   at most once per minute on mismatch). Never disable TLS verification.
4. Keep tokens out of logs and never commit personal account token files.

## 6. Operator Registration API (OpenPak Admins)

OpenPak operators register and link recomp clients using the catalog key (`WEBSITE_CATALOG_KEY`) or
an admin session + `X-CSRF-Token`:

- `GET /api/recomp/v1/admin/clients` — list all registered clients and title links.
- `POST /api/recomp/v1/admin/clients` — create or update a registered `recomp-<slug>` client.
- `PATCH /api/recomp/v1/admin/clients/{id}/status` — set `"active"` or `"suspended"` (immediately
  blocks token use and new grants).
- `POST /api/recomp/v1/admin/titles` — link a registered `client_id` to a `/titles` `request_id`
  with optional `target_version` and `notes`.
- `DELETE /api/recomp/v1/admin/titles/{request_id}/{client_id}` — unlink a recomp from a title.
