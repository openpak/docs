# Developer API

[Open the API workspace](https://developer.openpak.org/) and sign in with your
OpenPak account. If you need access, copy your account ID from
[Developer access](https://openpak.org/account/developers) and give it privately
to a website administrator. Never send a password, session cookie or access token.

Administrators can grant and revoke workspace access on the same page. This permission
is independent of Community roles. Revoking a grant blocks subsequent workspace requests.
A downloaded contract stays on the recipient's device.

## Find a request

Choose **Core v1**, **Open sites** or **Network v2** in the top navigation.
Search for a path or expand an operation to see parameters, payloads and responses.
Each JSON operation includes synthetic examples. Download the OpenAPI files for use in another client.

- [Core v1](https://developer.openpak.org/openapi.yaml) covers accounts, friends, invitations,
  Community, chat, voice, mods, saves, rewards, support, console linking, rankings and more.
- [Open sites](https://developer.openpak.org/sites.yaml) covers site-specific public APIs
  (OpenSplat Splatoon 1/2/3, OpenVerse, OpenCrossing), companion web pages and downloads
  (OpenMaker, OpenKart, OpenSmash), service status, Rewards themes, Atom feeds, and emulator downloads.
- [Network v2](https://developer.openpak.org/registry.yaml) describes the build client registry.
  This requires separate build credentials.

Signing in to the workspace unlocks the reference. Each API applies its own authentication.
Requests sent from the client can **change live data**. Use a test account and start with
a public read. Keep bearer tokens out of screenshots and shared collections. Some routes
need staff, service or site credentials. Use the appropriate authorized client for those
routes, large downloads and WebSockets.

## Build a title applet

Start with the companion catalogue. Use the returned slug and features to decide what
to show. The title catalogue at `/api/v1/titles` serves a different purpose (including
title IDs for mods). The separate mods service (`/api/v1/titles/{title_id}/mods`,
`/api/v1/mods/*`, `/api/v1/submissions`, `/api/v1/me/submissions` and
`/api/v1/me/favourites*`) is currently offline and returns HTTP 502; the title
catalogue and companion endpoints remain available.

```sh
curl -fsS https://openpak.org/api/v1/companion/titles
curl -fsS https://openpak.org/api/v1/companion/titles/mario-kart-8-deluxe/rankings
```

The second call returns a board selector and entries. Board IDs are strings.
Use `GET /api/v1/rankings/{slug}/{board}?limit=20&offset=0` for paged rows.
Some games have no scores yet. Render an empty state when the boards list is empty.
A missing feature may return 404. Treat 502 and 503 as temporary service failures.

| Site | Applet integration |
| --- | --- |
| OpenCrossing | Use the public read-only JSON API on [crossing.openpak.org](https://crossing.openpak.org/) (`GET /api/v1/items`, `/api/v1/items/{code}`, `/api/v1/items/{code}/image`, `/api/v1/counts`) for *Animal Crossing: New Horizons* Custom Designs, Dream Islands, and Happy Home Network listings. |
| OpenKart | Use companion rankings for each supported game. Link to the [site](https://kart.openpak.org/) for Weekend Cups, ghosts, and tournaments. |
| OpenMaker | Discover rankings by slug, including `super-mario-maker-2`. Open the [course browser](https://maker.openpak.org/browse) for course details and thumbnails. |
| OpenSmash | Link to [smash.openpak.org](https://smash.openpak.org/) for *Super Smash Bros. Ultimate* Shared Content pages (`/item/{code}`, `/creator/{pid}`) and payload downloads (`/item/{code}/download`). |
| OpenSplat | The [site](https://splat.openpak.org/) exposes Wii U schedules, matches, and festivals (`/api/{stages,matches,splatfest}`), [Splatoon 2](https://splat.openpak.org/splatoon2) rotations, Salmon Run shifts, League Battle rankings, X Power leaderboards, Splatfest results, Annie's Gear Shop, and PlayLog battle history (`/api/s2/{schedules,league,xpower,splatfest,shop,shop/order,history}`), and [Splatoon 3](https://splat.openpak.org/splatoon3) stage rotations, Salmon Run / Big Run / Eggstra Work shifts, Challenges, leaderboards, Splatfest standings, and GesoTown & OpenPak Rewards gear orders (`/api/s3/{schedule,fests,leaderboards,shop,shop/order}`). Friends, gear ordering, and battle history require the site's own session. |
| OpenVerse | Use the public read-only JSON API on [verse.openpak.org](https://verse.openpak.org/) (`GET /api/v1/communities`, `/api/v1/communities/{id}`, `/api/v1/communities/{id}/posts`, `/api/v1/posts/{id}`, `/api/v1/posts/{id}/replies`, `/api/v1/users/{id}`, `/api/v1/users/{id}/posts`, plus session-authenticated `GET /api/v1/feed`). Signed-in Community clients can also publish, reply, react, and report through Core v1 `POST /api/v1/me/community/verse`. |
| Community | Look under `/me/community`, `/me/friends`, `/me/invitations` and `/me/live` in Core v1. Visibility depends on membership and player settings. |

For a native client using the account API, a successful `POST /api/v1/token` returns
201. A 202 response requires `POST /api/v1/token/2fa` with the challenge and a code.
Use the resulting bearer only with the intended OpenPak API. Revoke it with
`DELETE /api/v1/token`. A website SSO cookie cannot replace this bearer.
Browser clients should check cross-origin support before committing to a hosting model.

## Import the collection

While signed in, choose [Download Postman collection](https://developer.openpak.org/openpak.postman_collection.json).
Import the JSON file into a Postman v2.1 compatible client. It contains the same operations
as the three references, grouped by feature, with sample request bodies and saved
JSON responses. Additional examples are available in the browser reference.

1. Open **Companion titles** and send the public title list request.
2. Select a title with rankings. Set the local variable `slug` to the returned slug,
   for example `mario-kart-8-deluxe`.
3. In **Rankings**, request the game's boards. Set the local variable `board` to an
   ID from that list. Send the board request. Enable `limit` and `offset` when paging.
4. For player-only operations, set `openpakToken` privately in the client. A workspace
   session is independent of the test player's token. Clear it when testing is complete.

**Send requests individually.** Running a whole folder can change an account,
spend rewards or delete data. Example credentials, signatures and IDs are synthetic.
Select files yourself for uploads. Special-purpose credentials and site cookies are
never included in the export. For a route that accepts both JSON and media, the
collection starts with JSON. Use the reference to select other formats.

## Choose the right identifier

| Value | Where it comes from | Where to use it |
| --- | --- | --- |
| `slug` | `GET /companion/titles` | Companion features and ranking boards |
| `board` | `GET /rankings/{slug}` | One board, scoped to that game |
| `game` in a Community JSON body | Numeric catalogue row with a linked OpenVerse community | Community posts or compatibility reports |
| `title_id` | Console-specific identifier in the catalogue | Mods and title-specific datasets. Preserve leading zeros |
| `peer` | A visible player’s account ID | Player cards, conversations and calls |
| `code` | A voice-room response | Room lookup and signaling |

All paths in this table are relative to `https://openpak.org/api/v1`.
Open site paths have their own origins. For example, on OpenMaker the path parameter
`game` is a site code such as `smm2`. OpenKart uses `mk8d` for Mario Kart 8 Deluxe.

## Handle responses

A companion ranking returns `entries` with a numeric `value`. A paged leaderboard
returns `rows` with a numeric `score`. Both can include `display`, the formatted
value suitable for a player. Check the board's unit and ordering before comparing scores.

| Response | Client behavior |
| --- | --- |
| 101 | Continue with the documented WebSocket protocol. Re-fetch current state after reconnecting. |
| 202 | Read the operation's response. Authentication can require a second factor, while storage moves continue asynchronously. |
| 204 | Finish without parsing a body. |
| 304 | Reuse the cached resource associated with the ETag sent in `If-None-Match`. |
| 401 or 403 | Check the credential type, expiry and account permissions. Signing in to the workspace alone does not grant API privileges. |
| 410 | Check whether the endpoint was retired or the requested resource withdrawn. |
| 429 | Respect `Retry-After` when present. |
| 502 or 503 | Show a service error and retry reads with backoff. An unreachable catalogue does not mean there are no entries. Mods routes currently return 502 while the mods service is offline. |

For a rewards purchase, generate one `Idempotency-Key` per purchase and reuse it only
when retrying that purchase. Do not retry other writes automatically after a timeout.
When listing lobbies, preserve anonymous slots and distinguish an unavailable game
from an available game with no rooms. Keep staff-only fields out of player views.
