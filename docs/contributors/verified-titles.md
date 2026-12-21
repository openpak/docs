# Verified titles

The record of online results observed on real hardware and OpenPak emulators, newest first. Each entry separates the owner's device test from server-side evidence; untested features stay explicit. Method: [Bringing a game online](online-compatibility.md). Served catalogue: [openpak.org/titles](https://openpak.org/titles).

| Game | Platform / build | Backend | Verified result | Last verified |
| --- | --- | --- | --- | --- |
| Diablo II: Resurrected (`0100726014352000`) | Switch v1.0.35.0 (`2293760`, build `721F42EA94FE5F6F1AF00BA3836032A88FB576DC`, `3.4.95035`) + v1.0.34.0; Harbor desktop (`--netns auto`, two consoles) | `openpak-battlenet` (`v0.10.15`, clean-room 5-act Zig `/d2engine` + Switch UPD wire adapter on 21500/21501/21503) + `openpak-rewards` (`v0.39.0`) | Verified live end-to-end on two Harbor consoles against prod: Battle.net sign-in, Postgres character persistence, public `Game Creator` / `Game List` / `GameDetail`, two-player Act I co-op movement, in-game parties (`0x4F` → `0x8B`/`0x8D`) with live `game_sessions.diablo-ii-resurrected` and `d2r_party_sessions` Rewards credits, Act I town NPCs/healing (`1/50 → 50/50`), Personal Stash (`0x41 → 0x77 0x10`), Waypoint menu (`0x63`), sustained 3+ minute Blood Moor exploration with sliding room windows (`0x07`/`0x08`) and quest-state init (`0x52`/`0x5E`), and live monster combat (`0x05`) with Fallen kill and HUD XP progression (`25 → 50 XP`). Ground item drops (`0x9C`/`0x9D`), physical Switch hardware, and Acts II–V remain unverified (`openpak/prds#678`). | 2026-12-21 |
| Dinkum (`0100A5A020D5E000`) | Switch v1.0.7.13 (update `0100A5A020D5E800` v393216); Switch + Harbor desktop (`--netns auto`, two households) | NPLN `1.43.3` (`t-35b7d576-lp1`, `openpak-dinkum` on 21122/21123/22230) + `QuicConnectionP2pPlugin` (no Pia) + `nx-baas`/`nx-penne` Friend Invites | Binary-verified all online flows (`Assembly-CSharp` + `Mirror` + `npln.dinkum`, no Leaderboard/UGC/Hydro/BCAT) and verified live end-to-end on two Harbor households: hosting `Friends Only` (`publicMatchmaking`, Room Code `SSEQJV`), Friend List Discovery (`Open Games → Friends Only` showing `Bea / Bay 1/4` via `NsaFriendsPresenceClient` + `GetGameSessionShortAlias` + `BatchGetGameSessions`) joining live into co-op, and native Friend Invites (`StartFriendInvitation` → `nx-baas /v2/invitation_groups` → `nx-penne` toast → HOME `Online Play Invites` → `PushToFriendInvitationStorageChannel` → `TryPopFriendInvitationNotificationInfo` → auto-join). Server adds instant `SubscribePresences` push, stale short-alias eviction, `privateMatchmaking` / `privateMatchmakingMax2Test` privacy & capacity, and Rewards emitters (`openpak/prds#673`). | 2026-12-20 |
| Risk of Rain Returns (`0100D1801A0F4000`) | Switch v1.0.3 (update `0100D1801A0F4800` v196608); Switch + emulator | Switch NEX (`g45559e00`, `switch-risk-of-rain-returns` on 23000/23001/23002) + Pia 5.19 P2P | Full online matchmaking surface binary-verified against `main.nso` (`0x6D/0x26`, `0x27`, `0x28`, `0x2C`, `0x34`, `0x01`/`0x02`) and console-verified hosting/joining + two-way NAT punch; Quickplay vs Custom Lobby `GameMode` isolation, Public (`policy=95`) vs Friends-Only (`policy=98`) filtering and access control, `HoldForOpening` convergence, `PublicLobbies` projection, and mode/squad Rewards emitters implemented (`openpak/prds#672`). No online leaderboards (Providence Trials scores are local save data). | 2026-12-20 |
| Pokémon Violet (`01008F6008C5E000`) | Switch 4.0.0, Harbor desktop (`e2e7d811a9`) | NPLN `v0.16.2` | Entered Online Mode, opened the news page, disconnected and reconnected. The server created the player document on first sign-in and read it on reconnect. Scarlet, physical hardware and multiplayer features remain unverified. | 2026-12-14 |
| Rivals of Aether (`0100D2700DE7C000`) | Switch 2.1.5.5 (version `000a0000`); Harbor desktop (`v0.3.10`), two `--netns` households | Switch NEX (`switch-rivals-of-aether`, `v0.15.2`) + bare-NEX P2P | Online Casual 1v1: host creates, joiner auto-joins, `GetParticipantsURLs` (`0x15/0x10`) returns peer stations only, NAT probes cross both ways; both fighters enter Merchant Port with synced timer (`7:57` → `7:14`), real-time movement and ~37–42 ms ping on both consoles | 2026-12-02 |
| Nidhogg 2 (`0100C8700B0B6000`) | Switch 1.0.0 (version `00000000`); Harbor desktop (`v0.3.10`), two `--netns` households | Switch NEX (`switch-nidhogg-2`, `v0.15.2`) + bare-NEX P2P | Online Find an Opponent: host creates, joiner browses, joins and fetches host stations (`0x15/0x29`), NAT probes cross both ways; shared outfit lobby (`FRAME LAG = 4`) and live synced match (`GO!`, `06:57` → `06:35`) with both fighters moving on both consoles | 2026-12-02 |
| Castle Crashers Remastered (`010001300D14A000`) | Switch 1.0.7 (version `00070000`); Harbor desktop, two consoles, one PC | Switch NEX (`switch-castle-crashers-remastered`) + Pia P2P | Play with Anyone: host creates, joiner auto-joins, NAT probes both ways; both players in character select and the first level together for over two minutes | 2026-11-03 |
| Lethal League Blaze (`01003AB00983C000`) | Switch 1.23 (version `00030000`); Harbor desktop, two consoles, one PC | Switch NEX (`switch-lethal-league-blaze`) + Pia P2P | Online free for all: host creates, joiner auto-joins, both fighters on one stage, mirrored on both consoles | 2026-11-03 |
| SpeedRunners (`0100C8B00C4AE000`) | Switch 1.0.0 (version `00000000`); Harbor desktop, two consoles, one PC | Switch NEX (`switch-speedrunners`) + Pia P2P | Quick Match: shared lobby and level vote, both runners spawned in one race | 2026-11-03 |
| PAC-MAN 99 (`0100AD9012510000`) | Switch 1.1.0 (version `00020000`); Harbor desktop, two consoles, one PC | Switch NEX (`switch-pac-man-99`) | Both consoles matched into one 99-player room; the countdown ran out and the match started with both players | 2026-11-03 |
| PlateUp! (`01003F901A83E000`) | Switch 1.5.2 (content 1572864), audited against 1.6.0-A44A (content 1703936); Harbor | NPLN GameSession/Gamesync, QUIC P2P, LeaderboardService | Switch online entry and hosting; Harbor connects to the Switch-hosted session; v1.6.0-A44A transport parity & `LeaderboardService` implemented (live leaderboard playtest pending) | 2026-12-19 |
| Monopoly for Nintendo Switch (`01007430037F6000`) | Switch 1.0.5 (version `00050000`), two consoles | Switch NEX (`g2e041d00`, `switch-monopoly` on 23090/23091/23092) + Pia P2P | Two-player online lobby: host creates, joiner browses, joins and exchanges stations; NAT probes cross in both directions | 2026-10-12 |
| Full Metal Furies (`010079300AD54000`) | Switch + Harbor, version `00050000` | Switch NEX (`g2c82ee00`, `switch-full-metal-furies` on 23120/23121/23122) + Pia P2P | Two-player co-op works Harbor ↔ Switch: host creates, joiner browses, joins with the session key, fetches stations; NAT probes cross both ways, punch `rtt=102ms`; clean leave/idle teardown | 2026-10-13 |
| Heroes of Hammerwatch — Ultimate Edition (`0100D2B00BC54000`) | Switch v524288 (version `00080000`), two machines | Switch NEX (`g2075e100`, `switch-heroes-of-hammerwatch` on 23110/23111/23112, websocket carriage) + Pia P2P | Invite → join into the host lobby, NAT punch at 100ms, both heroes moving in real time in one shared world; ambient time-of-day stays per-client (night host, day joiner) | 2026-10-13 |
| PICO PARK (`01004EA00DF70000`) | Switch update v1.0.8, content 524288 (version `00080000`), two consoles | Switch NEX (`g2c3c9a00`, `switch-pico-park` on 23080/23081/23082), bare-NEX virtual sockets, device-to-device P2P | Host creates, joiner browses, joins with the session key, fetches stations, NAT probes cross both ways; two-player gameplay works | 2026-10-13 |

## Diablo II: Resurrected — 2026-12-21

- **Test setup:** Two Harbor desktop consoles (`--netns auto`) running Switch update `v1.0.35.0` (`2293760`, build `721F42EA94FE5F6F1AF00BA3836032A88FB576DC`, `3.4.95035`) with Harbor's built-in CA trust patches (`openpak/harbor` `deabc3712b`, `9a5eba026f`; Switch patcher `openpak/switch-patcher` `01b0b62`) connected live to production `openpak-battlenet` (`v0.10.15`) and `openpak-rewards` (`v0.39.0`, migration `0057`).
- **Sign-in & persistence:** Both accounts signed into Battle.net and D2R services; online characters (`Freya` Lv1 Amazon, `Kord` Lv1 Barbarian) persisted across restarts in Postgres JSONB including HP and XP state.
- **Public lobby & two-player co-op:** Host created a public Act I game via `Game Creator`; joiner discovered it live in `Game List`, inspected the live `GameDetail` player list, and joined into a shared 3D Rogue Encampment with real-time movement mirrored on both consoles.
- **In-game parties & Rewards:** Sending a party invite (`C2S 0x4F`) and accepting (`S2C 0x8B`/`0x8D`) displayed `IN YOUR PARTY`, top-left party portraits, and minimap party markers on both consoles, and credited `game_sessions.diablo-ii-resurrected` and `d2r_party_sessions` in the production `rewards` database for both test accounts.
- **Town & wilderness gameplay:** Verified Rogue Encampment NPCs (Warriv, Kashya, Akara, Charsi, Gheed), Akara dialog and healing (`1/50 → 50/50 HP`), Personal Stash UI (`C2S 0x41 → S2C 0x77 0x10`), Waypoint menu (`S2C 0x63`), 3+ minutes of uninterrupted Blood Moor exploration with sliding room windows (`S2C 0x07`/`0x08`, `VIEW_RADIUS=90`, zero room-guard drops) after adding quest-state initialization (`S2C 0x52`/`0x5E`), and live melee combat (`C2S 0x05 → 1.14d 0x05`) culminating in a Fallen kill (`class=19 mlvl=1`) with live HUD experience bar progression (`25 → 50 XP`).
- **Deployment:** `openpak-battlenet` (`ghcr.io/openpak/battlenet:latest` at `v0.10.15`, clean-room 5-act Zig `/d2engine` reading runtime-mounted `/var/lib/battlenet/d2data`, zero proprietary data in git or GHCR images) on ports 21500/21501/21503; `openpak-rewards` (`v0.39.0`) with 9 D2R missions and 5 items.
- **Still unverified / deferred:** Physical Switch hardware playtest; D2R 3.4 Huffman item bitstream encoding for ground/owned item drops (`S2C 0x9C`/`0x9D` are stripped so classic 1.14d drops do not trigger client asserts at `0x4707dc`); Acts II–V playthrough, Act boss kills (`d2r_bosses_slain`), level-up Rewards trigger (`d2r_levels_gained`), Nightmare/Hell difficulties, Hardcore, and Ladder modes.

## PlateUp! — 2026-10-12

- **Owner confirmation:** “it works and harbor can connect to it as well.”
- **Host evidence:** Switch authentication at 17:34:52 UTC; session creation
  tracked to `SUCCEEDED` at 17:34:55; direct Gamesync connection, session
  stream and document writes followed.
- **Join evidence:** a second account authenticated and called
  `JoinGameSession` at 17:35:36 UTC into the Switch-created session. Both
  participants requested ICE allocation at 17:35:37. No RPC error or
  unimplemented service appeared in the inspected host/join window.
- **Deployment:** `openpak-plateup`, tenant `t-a8f1d737-lp1`; tenant/health
  ports 21128/21129 and direct Gamesync TCP 24560. Public TLS/gRPC checks pass.
- **Stack division:** this Switch build selects NPLN lobbies/Gamesync and
  QUIC peer transport. Photon is an alternative platform path, excluded by
  the Switch selection. NPLN also handles the Switch leaderboard API.
- **Update v1.6.0-A44A & leaderboards (2026-12-19):** Static audit of Switch
  update `1.6.0-A44A` (content `1703936`, NintendoSDK `16.2.9`) confirmed
  unchanged NPLN transport (`t-a8f1d737-lp1`) and recovered the exact
  `nn.npln.leaderboard.v1.LeaderboardService` wire schema (`UpdateHolder`,
  `RegisterScore`, `BrowseLeaderboard`). Ascending weekly speedrun leaderboards
  with Postgres/file persistence, account erasure, `GET /api/v1/leaderboards.json`,
  and `leaderboard_new_best.plateup` Rewards reporting are now implemented in
  `openpak/npln`.
- **Still unverified:** sustained restaurant gameplay, Harbor hosting with
  Switch joining, leave/rejoin, reconnect, and live client verification of
  weekly speedrun leaderboard submissions/reads on v1.6.0-A44A.

Detailed [flow, capture and deployment evidence](https://github.com/openpak/npln/blob/main/titles/plateup/docs/online-flow.md).

## Monopoly for Nintendo Switch — 2026-10-12

- **Owner confirmation:** “its working!”
- **Host evidence:** two proved consoles logged in (title `01007430037F6000`,
  version `00050000`, no `UNPROVEN` fallback) and held ticketed secure
  sessions at 21:18:30/21:18:45 UTC. Host created gid `872035`
  (`max=6 open=true`) at 21:19:54; an earlier browse found 0 sessions and
  the post-create browse found 1.
- **Join evidence:** joiner browsed, joined gid `872035` at 21:20:01
  (`count=1`, full-session echo with key), fetched host stations
  (`0x15/0x29`), both sides ran `replaceURL`, and NAT probe requests
  crossed in both directions with `InitiateProbe` pushes each way
  (21:20:06). Session-part updates followed (21:20:20). No RPC error or
  unimplemented call appeared in the inspected host/join/NAT window.
- **Deployment:** `openpak-switch-monopoly` (image `ghcr.io/openpak/switch-nex:latest`
  at tag `v0.3.39`), auth/secure/health on 23090/23091/23092; Traefik SNI
  `g2e041d00-lp1.s.n.srv.nintendo.net` serves the wildcard cert; secure TCP
  23091 admitted before the host REJECT. Health `ok monopoly` 200; nexprobe
  passes both login methods with the `65c92799` access key.
- **Stack division:** NEX carries login, matchmaking, station exchange and
  NAT traversal. Ubisoft's own HTTPS (`public-ubiservices.ubi.com`:
  profiles, challenges, leaderboards, events) was never called in this
  window and stays out of scope.
- **Still unverified:** a sustained full board game to results,
  leave/rejoin and reconnect, and any Ubisoft-gated entry path.

Server profile and provenance: [Monopoly notes](https://github.com/openpak/switch-nex/blob/main/docs/monopoly.md).

## Full Metal Furies — 2026-10-13

- **Owner confirmation:** "game was played between harbor and switch."
- **Host evidence:** two proved consoles logged in (title
  `010079300AD54000`, version `00050000`, no `UNPROVEN` fallback) and
  held ticketed secure sessions at 10:00:37/10:00:46 UTC over the
  websocket carriage (method 0x6). Host created gid `914033`
  (`max=4 open=true`) at 10:00:51; an earlier browse found 0 sessions
  and the post-create browse found 1.
- **Join evidence:** joiner browsed, joined gid `914033` at 10:01:02
  (`count=1`, full-session echo with key), fetched host stations
  (`0x15/0x29`), both sides ran `replaceURL`, and NAT probe requests
  crossed in both directions with `InitiateProbe` pushes each way.
  The punch succeeded (`rtt=102ms`). Session-part updates followed
  (10:01:07–10:01:33). No RPC error or unimplemented call appeared in
  the inspected host/join/NAT window.
- **Teardown:** host closed at 10:02:33; joiner took the leave
  notifications (3007/4000) and idled out at 10:04:33. Clean
  lifecycle, no ghost session.
- **Deployment:** `openpak-switch-full-metal-furies` (local arm64
  binary mount), auth/secure/health on 23120/23121/23122; Traefik SNI
  `g2c82ee00-lp1.s.n.srv.nintendo.net` serves the wildcard cert;
  secure TCP 23121 admitted and persisted. The SNI and CONNECT key
  (`c093ff57`) are console-measured by this trace.
- **Still unverified:** a sustained full co-op run to results, 3–4
  player sessions, reverse hosting (joiner hosts), leave/rejoin and
  reconnect.

Server profile and provenance: [Full Metal Furies notes](https://github.com/openpak/switch-nex/blob/main/docs/full-metal-furies.md).

## Heroes of Hammerwatch — Ultimate Edition — 2026-10-13

- **Owner confirmation:** both heroes moving in real time in one shared
  world. The only divergence is ambient time-of-day (night on the host,
  day on the joiner) with both device clocks identical (13/10/2026
  09:13 on each).
- **Host evidence:** proved Switch login on method 0x6 (no `UNPROVEN`),
  title `0100D2B00BC54000` version `00080000`, websocket carriage end
  to end. Host created gid `876463` (`max=4 open=false`) at 07:16:10
  UTC; NAT moderate; `replaceURL` stored the host's post-NAT stations.
- **Join evidence:** the invite travelled OpenPak's invitation layer
  (Penne/five `invitation_groups`, inbox polls, mark read — all 200).
  Joiner login, secure connect and Register (cid=2), joined gid
  `876463` at 08:10:08 UTC (explicit join with full-session echo),
  fetched host stations (`0x15/0x29`), both sides ran `replaceURL`,
  `InitiateProbe` pushed both ways and the punch succeeded
  (`rtt=100ms`). No RPC error or unimplemented call in the
  host/join/punch windows.
- **Deployment:** `openpak-switch-heroes-of-hammerwatch` (image
  `ghcr.io/openpak/switch-nex:latest` at tag `v0.3.42`),
  auth/secure/health on 23110/23111/23112; Traefik SNI
  `g2075e100-lp1.s.n.srv.nintendo.net` serves the wildcard cert; secure
  TCP 23111 admitted before the host REJECT; health 23112 in the host
  voice-gathering URLs. External probes pass both login methods over
  the websocket carriage with the CONNECT-verified `1203b5eb` key.
  No version exception: installed v524288 equals the gated latest.
- **Stack division:** NEX carries login, matchmaking, station exchange
  and NAT traversal; gameplay state syncs device-to-device. Ambient
  time-of-day is per-client and cosmetic — nothing the matchmaking
  server sends drives it.
- **Still unverified:** a full dungeon run, 3–4 player sessions,
  reverse hosting (joiner hosts), leave/rejoin and reconnect.

Server profile and provenance: [Heroes of Hammerwatch notes](https://github.com/openpak/switch-nex/blob/main/docs/heroes-of-hammerwatch.md).

## PICO PARK — 2026-10-13

- **Owner confirmation:** two-player gameplay works.
- **Host evidence:** proved Switch login on method 0x6 (friends=3, no
  `UNPROVEN`), title `01004EA00DF70000` version `00080000`, ticketed secure
  session at 09:06:18 UTC. Host created gid `914015` (`max=2 open=true`) at
  09:06:25; NAT moderate.
- **Join evidence:** joiner login (nx-baas `400 Bad Request`, `UNPROVEN`
  name fallback) with ticketed secure session at 09:06:32, browse found the
  1 open session at 09:06:34, joined gid `914015` at 09:06:37 with the
  32-byte session key in the `0x1E` answer (`resp=50B`). Joiner fetched host
  stations (`0x15/0x29`, gid-only, `resp=267B`) at 09:06:40; NAT probe
  requests crossed in both directions (`targets=1 stations=2`) at 09:06:41
  with further probe activity after. No RPC error or unimplemented call in
  the host/join/station/punch windows.
- **Deployment:** `openpak-switch-pico-park` (image
  `ghcr.io/openpak/switch-nex:latest` at tag `v0.3.45`),
  auth/secure/health on 23080/23081/23082; Traefik SNI
  `g2c3c9a00-lp1.s.n.srv.nintendo.net` serves the wildcard cert; secure TCP
  23081 admitted before the host REJECT. Health `ok pico-park` 200.
- **Stack division:** NEX carries login, matchmaking, station exchange and
  NAT traversal; gameplay syncs device-to-device over the bare-NEX virtual
  sockets (no Pia SDK banner; legacy public station shape). The `0x1E`
  join answers the session key as a Buffer per the NEX IDL — the bare bool
  and the full session it replaced were both unparseable game-side.
- **Still unverified:** 3–8 player lobbies, reverse hosting, leave/rejoin
  and reconnect.

Server profile and provenance: [first-batch notes](https://github.com/openpak/switch-nex/blob/main/docs/nex-first-batch.md).
