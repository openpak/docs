# Verified titles

The record of online results observed on real hardware and OpenPak emulators, newest first. Each entry separates the owner's device test from server-side evidence; untested features stay explicit. Method: [Bringing a game online](online-compatibility.md). Served catalogue: [openpak.org/titles](https://openpak.org/titles).

| Game | Platform / build | Backend | Verified result | Last verified |
| --- | --- | --- | --- | --- |
| Diablo II: Resurrected (`0100726014352000`) | Switch 1.0.35.0, firmware 23.0.1, Harbor desktop | `openpak-battlenet` v0.18.266 | Private games showed scroll drops from the backpack and cursor, pickup, combat damage, death, return to town and restored equipment after rejoining. | 2026-12-30 |
| Diablo II: Resurrected (`0100726014352000`) | Switch 1.0.35.0, firmware 23.0.1, Harbor desktop | `openpak-battlenet` v0.18.261 | One host observed a guest walk, run, reverse direction and follow a moving player in the Rogue Encampment. | 2026-12-30 |
| Diablo II: Resurrected (`0100726014352000`) | Switch 1.0.35.0, firmware 23.0.1, Harbor desktop `8351d3e077` | `openpak-battlenet` v0.18.188 | Two private games. Observed Fallen movement and attacks, lethal damage, respawn, item and encounter audio, and a 20/20 tome retained after drop, pickup and rejoin. Remastered graphics distorted after respawn. | 2026-12-28 |
| Diablo II: Resurrected (`0100726014352000`) | Switch v1.0.35.0 (`2293760`, build `721F42EA94FE5F6F1AF00BA3836032A88FB576DC`, `3.4.95035`) + v1.0.34.0; Harbor desktop (`--netns auto`, two consoles) | `openpak-battlenet` (`v0.10.35`, clean-room 5-act Zig `/d2engine` + Switch UPD wire adapter on 21500/21501/21503) + `openpak-rewards` (`v0.39.0`) | Verified live end-to-end on Harbor against prod: Battle.net sign-in, Postgres character persistence (Softcore/Hardcore/Classic/Expansion, Classic → Expansion conversion, Nightmare difficulty `Champion` title), public and passworded two-player co-op with in-game parties (`0x4F` → `0x8B`/`0x8D`) and shouts, all five Acts and all five Town Waypoints (`I–V`), indoor/outdoor zones and seamless Cathedral transition, skill casting (Fire Ball Lv20) and Sorceress Teleport, ground item drops (`0x9C` with grouped-stat encoding), pickup (`0x16` → `0x9D`), quick-equip/unequip (`0x56`/`0x58`), 10×10 Personal Stash cross-session item persistence (`C2S 0x54` → `1.14d 0x18` persisted in `d2r_characters` JSONB across Save & Exit + rejoin), Town Portals (`C2S 0x26` on Tome of Town Portal → `S2C 0x51`/`0x60`/`0x82` glowing Blue Portal labeled with owner's Nintendo display name warping Cold Plains → Rogue Encampment), Mercenaries (Kashya Hire list `0x4F`/`0x4E` with `Hireling.txt` Rogue Scout names `Aliza`–`Paige`, `C2S 0x36` hire, `S2C 0x81` `subtype=7` HUD portrait + `Mercenary` tab + Postgres persistence across restart), Ladder Seasons & Leaderboards (`SetSeasonInfo season=1`, `GetLeaderboardIds`, BGS `LeaderboardService` `0x90f1f83d` methods `11..16` resolving real Nintendo display name via BAAS/NSA ID), Catacombs Level 2 → 3 → 4 dungeon stairs (`0x40`), live Act I boss kill (Andariel `class=156`), and all 5/5 D2R Rewards metrics (`game_sessions.diablo-ii-resurrected`, `d2r_party_sessions`, `d2r_levels_gained`, `d2r_bosses_slain`, `d2r_acts_cleared`) live in prod DB. Physical Switch hardware playtest remains unverified (`openpak/prds#678`, `openpak/prds#741`). | 2026-12-22 |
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

## Diablo II: Resurrected — 2026-12-30

### Inventory and combat on v0.18.266

In a private game, a level 1 Sorceress dropped a Scroll of Identify
from the backpack with Y. Its ground label appeared and A restored the
second scroll. Another attempt after rejoining used A to hold the scroll,
moved the cursor away from its cell and used Y to drop it. The cursor
cleared and pickup restored both scrolls. Neither attempt used a full bag.

In the Blood Moor, enemies closed on the character. Life fell from 40 to
zero. The death prompt appeared and Plus returned the character to the
town waypoint with 40 life. The staff was absent from the equipment panel
after death and back in place after Save and Exit and a new private game.
An earlier session returned to character selection unexpectedly near the
town exit. The cause remains unresolved.

With SDL3 output, the first drop and pickup stayed below −85 dBFS RMS
with Items and Combat at zero. After changing the game audio settings,
both actions produced measurable output. During a separate nine-second
combat sample, 180 consecutive 50 ms windows ranged from −53.8 to −30.5
dBFS RMS. This was the game mix. Individual sounds were not isolated.
The 126 combat frames had gaps up to 121 ms and no unit IDs, so they
cannot rule out intermittent jumps, freezes or missing animation cues.

### Peer movement on v0.18.261

In a private Normal game, the host saw a Barbarian controlled by a
lightweight second client cross a room boundary in town. The walk took
about 1.33 seconds and the return run took about 0.85 seconds. In five
repeat trials the guest received a return command 720 ms into a walk.
The host saw the guest turn before the destination and stop on return
in all five trials. The guest also followed the moving host at a walk
and a run and stopped nearby.

One earlier start was delayed. Some earlier recordings had frame gaps
of up to 720 ms. The cause of the delay is unknown. This check covered
the host's view in town only. It did not measure monster movement,
the guest's screen or physical Switch performance.

## Diablo II: Resurrected — 2026-12-28

A level 1 Softcore Barbarian entered the Blood Moor twice in a private
online game. In remastered view, Fallen closed in and life fell from
55 to 34 to 0. In legacy view, successive frames showed the pack moving
and attacking as life fell through 52, 43, 31 and 16 to 0. Continue
returned the character to the Rogue Encampment at 55/55 both times.

In camp, Y dropped a full Tome of Town Portal from the backpack. Its
ground label appeared and A recovered it. After both deaths, Save and
Exit and a second private game, the tome still contained 20 scrolls.

The isolated audio output peaked at −84.3 dBFS during an idle interval,
−22.7 on drop, −23.8 on pickup and −19.2 during the second encounter.
Music, interface, skills, ambience and combat were muted. Item and
monster volume remained at 100. These readings establish sound activity
during those events. They cannot identify every individual sound.

On a Quadro P1000 with driver 580.196.11, stretched geometry obscured
the scene after respawn and on rejoin. ZL + Minus restored a usable
legacy view during play. The roster also showed distortion. These
observations cover one emulator setup and one area. Intermittent
position jumps elsewhere and physical Switch behavior remain unverified.

## Diablo II: Resurrected — 2026-12-22

- **Test setup:** Two Harbor desktop consoles (`--netns auto`) running Switch update `v1.0.35.0` (`2293760`, build `721F42EA94FE5F6F1AF00BA3836032A88FB576DC`, `3.4.95035`) with Harbor's built-in CA trust patches (`openpak/harbor` `deabc3712b`, `9a5eba026f`; Switch patcher `openpak/switch-patcher` `01b0b62`) connected live to production `openpak-battlenet` (`v0.10.35`) and `openpak-rewards` (`v0.39.0`, migration `0057`).
- **Sign-in, character modes & persistence:** Both accounts signed into Battle.net and D2R services; online characters persisted across restarts in Postgres JSONB (Softcore, Hardcore, Classic, Expansion, and Season 1 Ladder characters, Classic → Expansion conversion, Nightmare difficulty with `Champion` title, HP/XP/level/gold/items/merc state).
- **Public & passworded co-op, parties & shouts:** Host created public and passworded games via `Game Creator`; joiner discovered games in `Game List`, inspected `GameDetail`, and joined into shared 3D gameplay with real-time movement mirrored on both consoles, in-game parties (`C2S 0x4F` → `S2C 0x8B`/`0x8D` showing `IN YOUR PARTY`, portraits, and minimap markers), and character shouts.
- **All five Acts, Waypoints, dungeons & combat:** Verified Rogue Encampment NPCs/healing (`1/50 → 50/50 HP`), Personal Stash UI (`C2S 0x41 → S2C 0x77 0x10`), all five Act Town Waypoints (`I–V`, `S2C 0x63`), outdoor/indoor zones and seamless Cathedral transition, skill casting (Fire Ball Lv20) and Sorceress Teleport, ground item drops (`S2C 0x9C` with grouped min/max damage stat encoding and rare name indices), pickup (`C2S 0x16 → S2C 0x9D`), and quick-equip/unequip (`C2S 0x56`/`0x58`).
- **Personal Stash persistence, Town Portals, Mercenaries & Ladder (`v0.10.31`–`v0.10.35`):**
  - **Personal Stash cross-session persistence:** Transferred `Tome of Town Portal` (`Quantity: 20 of 20`) into the 10×10 Personal Stash (`C2S 0x54` → `1.14d 0x18`), confirmed `container: 4` persisted in prod Postgres `d2r_characters`, performed a full Save & Exit + joined a fresh online game, reopened Personal Stash, verified the Tome remained in `(0, 0)`, and transferred it back to Inventory.
  - **Town Portals:** Cast `Tome of Town Portal` in Cold Plains (`C2S 0x26` → `1.14d 0x20`), spawned glowing Blue Portal labeled `ROGUE ENCAMPMENT (<owner>)` (`S2C 0x51` class 59 + 12B `0x60` + 80B `0x82`), and stepped through (`C2S 0x41`) to warp cleanly from Cold Plains (`area=3`) into Rogue Encampment (`area=1`). Both linked ends and bidirectional travel (`2 → 1 → 2`) pass in `d2engine` integration tests; visual rendering of the return portal inside town immediately after a same-act warp remains a minor follow-up polish item.
  - **Mercenaries:** Opened Kashya's Hire list (`S2C 0x4F` + 6× `0x4E` with `Hireling.txt` `NameFirst` IDs `3411..3416` → `Aliza`, `Amplisa`, `Annor`, `Abhaya`, `Elly`, `Paige` Lv29 with Fire/Cold Arrow + Inner Sight + Exploding/Freezing Arrow), hired `Aliza` (`C2S 0x36`), persisted to prod Postgres `d2r_characters`, restarted D2R, rejoined a fresh game, and verified `Aliza` auto-restored via 24B `S2C 0x81` (`subtype=7` `PETTYPE_HIRELING`, `hireDescId=0`, `nameId=3411`) with top-left HUD portrait, health bar, and full `Mercenary` equipment/stats tab (`Aliza`, Rogue, Inner Sight / Fire Arrow / Exploding Arrow) across Waypoint and Town Portal transitions.
  - **Ladder Seasons & Leaderboards:** Verified `Leaderboard.SetSeasonInfo` (`season=1` → `THE CURRENT LADDER SEASON IS 1.`), `GetLeaderboardIds`, and BGS `LeaderboardService` (`0x90f1f83d`, methods `11..16`, 0-based `Rank.position`, `0x2114ac0` rank payload carrying Switch BAAS/NSA ID in field 5) live on the Ladder tab — resolved real Nintendo Account display name with zero errors (`Rank 1 | <display name> | BAR | Level 1`).
- **Dungeon stairs & Act I boss kill:** Verified same-act warp transitions (`C2S 0x40` → `S2C 0x07`/`0x15(flag=1)`/`0x08`), player alignment init (`S2C 0xA8` `STATE_ALIGNMENT=0x69` / `STAT_ALIGNMENT=172=2`), `LvlWarp.txt` preset offsets, `S2C 0x51` object mode/placeholder sanitization (`Mode0=0` → `mode=2`, `Draw=0` filtered), and non-`MonStats` preset filtering (`>= 734`) live through Catacombs Level 2 → Catacombs Level 3 → Catacombs Level 4 (`area=35→36→37`, zero crashes), culminating in slaying Andariel (`class=156`, `act=1`) with live loot drops (`Crude Large Shield`, `Voulge`, `Superior Composite Bow`, `Composite Bow`, `Large Shield`, `Belt`).
- **Rewards end-to-end:** Confirmed all 5/5 D2R Rewards metrics live in production `rewards` `metric_counts`: `game_sessions.diablo-ii-resurrected`, `d2r_party_sessions`, `d2r_levels_gained`, `d2r_bosses_slain`, and `d2r_acts_cleared` (9 missions and 5 items shipped in `openpak-rewards v0.39.0`).
- **Deployment:** `openpak-battlenet` (`ghcr.io/openpak/battlenet:latest` at `v0.10.35`, digest `sha256:14470d47479aacac4d74515950fb47618b79ea8f78f3a1877e59c3f144eddbd3`, clean-room 5-act Zig `/d2engine` reading runtime-mounted `/var/lib/battlenet/d2data`, zero proprietary data in git or GHCR images) on ports 21500/21501/21503; `openpak-rewards` (`v0.39.0`).
- **Still unverified / deferred:** Physical Switch hardware playtest; return Town Portal 3D visibility in town immediately after a same-act warp.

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
