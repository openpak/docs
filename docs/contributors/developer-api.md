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
Download the OpenAPI files for use in another client.

- [Core v1](https://developer.openpak.org/openapi.yaml) covers accounts, friends, invitations,
  Community, chat, voice, mods, saves, rewards, support, console linking, rankings and more.
- [Open sites](https://developer.openpak.org/sites.yaml) covers site-specific reads,
  service status and emulator downloads.
- [Network v2](https://developer.openpak.org/registry.yaml) describes the build client registry.
  This requires separate build credentials.

Signing in to the workspace unlocks the reference. Each API applies its own authentication.
Requests sent from the client can **change live data**. Use a test account and start with
a public read. Keep bearer tokens out of screenshots and shared collections. Some routes
need staff, service or site credentials. Use the appropriate authorized client for those
routes, large downloads and WebSockets.

## Build a title applet

Start with the companion catalogue. Use the returned slug and features to decide what
to show. The mods catalogue at `/api/v1/titles` serves a different purpose.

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
| OpenKart | Use companion rankings for each supported game. Link to the [site](https://kart.openpak.org/) for ghosts and tournaments. |
| OpenMaker | Discover rankings by slug, including `super-mario-maker-2`. Open the [course browser](https://maker.openpak.org/browse) for course details. |
| OpenSplat | The [site](https://splat.openpak.org/) exposes Wii U schedules, matches and festivals. Friends and history use the site's own session. Check the companion catalogue separately for Switch titles. |
| OpenVerse | Use `POST /api/v1/me/community/verse` with an eligible account and the game or channel selector. For example, `{"action":"fresh","channel":"english"}` requests recent posts. |
| Community | Look under `/me/community`, `/me/friends`, `/me/invitations` and `/me/live` in Core v1. Visibility depends on membership and player settings. |

For a native client using the account API, a successful `POST /api/v1/token` returns
201. A 202 response requires `POST /api/v1/token/2fa` with the challenge and a code.
Use the resulting bearer only with the intended OpenPak API. Revoke it with
`DELETE /api/v1/token`. A website SSO cookie cannot replace this bearer.
Browser clients should check cross-origin support before committing to a hosting model.
