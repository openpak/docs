# Running your own network

OpenPak's own code is free software under the **AGPL-3.0**. Anyone may run their own network
from it: for a household, a community, or to develop against.

There are two different things you can do:

| | Your own network | A federation node |
| --- | --- | --- |
| What it is | A separate, independent network with its own accounts | A relay box for the main OpenPak network, in your region |
| Accounts and friends | Your own | Stay on openpak.org |
| Needs approval | No | Yes, by OpenPak |
| Clients | Need to be pointed (and signed) for your network | Unchanged; players are sent to your node automatically |
| Guide | This page and [deploying](deploy.md) | [Becoming a federation node](become-a-node.md) |

If what you want is to make OpenPak faster for players near you, a
[federation node](become-a-node.md) is almost always the better choice.

## The name and logo

Anyone may run the software under the AGPL, but only OpenPak and its approved federation nodes
may use the name "OpenPak" and the OpenPak logo. An independent network must use its own name
and logo. It may say that it is "based on OpenPak software".

## Your obligations under the AGPL

If you run a modified OpenPak service for other people over a network, the AGPL requires you
to offer those users the source code of your modified version. Forked components (emulators,
the Wii U/3DS/Wii/DS services built on other projects) keep their own licences; check each
repository's `LICENSE`.

## What a network needs

At minimum:

| Piece | Role |
| --- | --- |
| **PostgreSQL** | Storage for the core and for most services. Migrations apply on startup. |
| **`account`** | The account core. Reachable only on your internal network. |
| **`website`** | Sign-up, sign-in, the account portal, the mobile API, the network profile and the admin pages. |
| **A TLS terminator** | In front of everything public (for example Traefik). The website must never be served on a console-facing hostname. |

Then, for each console family you want to serve, its adapter and the services it needs (for
example `nx-baas` for the Switch, `nn-account` and `nn-friends` for the Wii U and 3DS, the `wfc-*`
services for the Wii and DS), and the game servers for the games you want. The optional
platform-neutral services (`saves`, `news`, `mods`, `chat`, `connectivity`) each add a feature.
See the [architecture](../contributors/architecture.md) and the [port plan](../contributors/ports.md).

## What is different from openpak.org

Running the servers is the easy half. The clients are built to trust **openpak.org**, and that
is deliberate:

- **The signed redirect ceiling** is verified against OpenPak's pinned public key and fetched
  from the pinned `openpak.org` origin. A separate network needs its own signing key, its own
  ceiling, and client builds that pin them. See
  [signed redirect ceiling](../contributors/signed-ceiling.md).
- **Console trust.** Consoles trust the OpenPak certificate authority that the setup tools
  install. A separate network needs its own CA, its own certificates for the console-facing
  names, and setup tools built with that CA.
- **Server address.** Some clients can be pointed elsewhere without a rebuild (for example
  OpenPak Switch Patcher for the Switch reads a server address from `/switch/openpak/server.txt`), but the
  trust points above still need your own builds.

!!! note "Not ready yet"
    A complete, documented path for building every client for an independent network is not
    ready yet. Today, running your own network is practical for development and for people
    comfortable building the clients themselves.

## Images

During the alpha, OpenPak's container images are not public, so build images from each
repository's `Dockerfile`. [Deploying](deploy.md) shows how.

## Security basics

- Generate every secret yourself: at least 32 random bytes each (`openssl rand -base64 48`).
  Never reuse the placeholders from `example.env`.
- Keep the core's gRPC, every internal key, metrics and pprof off the public internet.
- Keep admin access closed by default: the website's admin pages open only for the account ids
  you list in `WEBSITE_ADMIN_ACCOUNT_IDS`.
- Keep the redirect-ceiling signing key off every server.

## Running Pakka on core

Deploy one Pakka instance on the core server. Bind its host port to
`127.0.0.1:24800`. Collect remote capacity and service failure alerts over
SSH through NetBird. Use a dedicated key with a forced read-only command,
pin the remote host key and disable forwarding. Keep the private key on the
core host outside the container. Remote servers need no Pakka credentials
or HTTP listener. Verify that core accepts a fresh capacity report before
retiring any old remote instance.

## Upgrading Pakka storage

Back up PostgreSQL before upgrading and stop old writers before starting the new service.
Pakka creates `pakka_chat_messages` at startup. The next message in each older
conversation moves its history into this table in one transaction. Conversation
deletion removes those messages too. Updated publisher drafts use individual
records in `pakka_docs` that take precedence over the original queue snapshot.
Older binaries cannot read these updates. For rollback, stop writes and reconcile
new activity with the backup before restoring.

Use one publisher instance. Check drafts with status `uncertain` against the
destination and audit history before resolving them. An interrupted approval
may already have reached players.

## Community test environments

Community is an optional pilot across the account website, chat service and
Pakka. Keep it disabled outside an isolated test environment until you have a
moderation team, a published data policy and a working appeal route. Use matching
revisions of all three services, a private database and synthetic participants.
The chat repository's deployment guide covers the service settings and membership
setup. Check [Community data use](../players/privacy.md#community-pilot) before
enabling model processing. The existing friend chat does not require the pilot.

### Testing the standalone Community app

The standalone Community app uses Fluxer and OpenPak sign-in. Keep its
database, media and account links together in an isolated restore. Leave
public routing closed while testing. The existing Companion chat service
uses a separate backend.

If you run a separate Firebase relay for Android notifications, give the
relay its own health check. A container that reuses the Community image
can inherit a check for the full server. Check local listeners and sockets
without contacting Google on every poll. Verify TLS connectivity separately,
then test delivery with an opted-in account. Keep sender credentials in the
Community server and out of the relay.

For Android UnifiedPush, verify that the Community push sender can reach
the distributor chosen on the phone. A working Firebase connection does
not cover UnifiedPush. If your server uses an isolated network, allow only
the intended HTTPS destinations. Configure each distributor independently.
Keep the endpoint returned by the phone when switching providers.

The optional OpenPak gateway serves `push.openpak.org` on the Community
listener. Configure `OPENPAK_NTFY_SOCKET` with a private ntfy Unix socket,
`WEBPUSH_KEY_FILE` for the website sender and `COMMUNITY_VAPID_PUBLIC`
with the Community sender's public key. Use a five-minute in-memory cache,
disable the ntfy web UI and TCP listener, and leave upstream forwarding off.
Forward the original hostname over HTTPS without caching or buffering.
Verify `/v1/health`, check that unauthenticated publishing is forbidden,
then test encrypted delivery with a synthetic subscription. This restricted
gateway provides topic JSON streams and signed Web Push publishing only.
It does not expose a general ntfy server or automatically change existing
devices. Keep push endpoints and subscription
keys out of logs. Test delivery and dismissal on a device with a disposable
account before advertising support for a distributor.

For automatic enrollment, set `COMMUNITY_FLUXER_AUDIENCE=all` on
the website after verifying your restored account links. Keep the
server isolated while the private directory enrolls eligible accounts.
OpenPak handles sign-in. Enforce single sign-on, close local registration
and clear old sessions and push subscriptions on the restored copy.
Match accounts by issuer and subject. Verify the enrolled directory
against a fresh eligibility check before opening network access.

Leave `COMMUNITY_FLUXER_ERASURE` unset and `erasureBinding` off on live
systems. The test receiver records the identity of a closed account and
removes its Switch sign-in and alert grants. It leaves permanent deletion
pending. It cannot yet confirm removal of messages or files. Test only
with disposable accounts and a separate private socket directory. Keep
the sign-in directory mounted read-only on the Community server.

During the binding test, check both browser and mobile sign-in. Once
cleanup is pending, an outdated directory response must not restore
membership or issue a new session. Verify that a second player can still
sign in and read their own messages.

Update the website before the Community server. Share only the private
directory socket with the server. It handles the token exchange, signing
keys and profile lookup for the OpenPak provider. Keep the socket off
public routes. The browser still needs HTTPS access to OpenPak for
sign-in and consent and to Community for the return page.

For a smaller test directory, use `test:` followed by a comma-separated
list of stable OpenPak account IDs. Players outside this group keep
existing memberships but cannot sign in. Both settings enforce the same
age, supervision and account restrictions.

Before packaging Community for desktop, run
`python3 -B tool/check_community_views.py --website PATH --revision SHA --catalog FILE`
in the Community checkout. Use the website checkout, the deployed website
commit and Pakka’s `internal/helpforum/catalog_data.json`. This checks the
shared Fluxer views, Pakka artwork and guide titles across all ten video
languages. Verify the picker in **Help videos** after building.

When picture sharing is enabled, Community imports each member’s OpenPak
picture, including their assigned preset. A directory refresh checks up to
128 pictures and gives up to eight places to new or reinstated members.
Other members keep their place in the rotation. An unsuccessful import
can retry when the rotation reaches that member.

Update the Android test build and the Community server together. The
OpenPak return address stays on the Community website. The mobile page
then opens `org.openpak.community://auth/sso/callback`. Older test
builds use the same address as stock Fluxer and need an update. Check
that Community opens after sign-in with both apps installed, and that
ordinary browser sign-in stays in the browser.

Before distributing an Android Community Play build, run
`python3 tool/check_android_bundle.py --play "$AAB" "$BUILD_NUMBER"`
from the Community checkout with `BUNDLETOOL_JAR` set. The check covers
the sign-in callback, notification services and 16 KB alignment of
64-bit native libraries. Also [test on a 16 KB Android device](https://developer.android.com/guide/practices/page-sizes)
and verify delivery with the intended Firebase project.

The installed Community web app starts at `/app`. Both `/` and `/app`
open Updates on an ordinary visit. The sign-in flow carries the intended
destination through OpenPak. Check that opening a direct conversation
link still leads to that conversation. Repeat with an expired session.
After OpenPak approves sign-in again, the web app should reopen the
conversation if the account still has access. An explicit logout should
clear the destination.

Before building the web app for
another instance, set the Updates path in `scripts/fluxer-native/mobile-web.mjs`
to match the Android client. Verify channel permissions separately.
The web app also checks the Pakka account ID in `scripts/fluxer-native/publisher.mjs`.
After changing builds, refresh the installed app and check the avatar and
OpenPak label on two consecutive original Updates posts. Verify that a
forwarded copy and a sender with the same nickname have no official label.

The Android test client opens Updates on a normal launch and when the
player taps Home. Configure the official server and channel IDs in
`lib/core/community_ids.dart` before building for another instance.
Check that a player with access sees Updates and a player without access
lands on Friends. If the app is still syncing permissions, tap Home again
after sync. Verify that tapping a message notification opens its conversation.
With two saved accounts, tap an alert for the other player and then one
for the active player while the first account is still loading. Check that
the newer conversation opens. Repeat with an expired second session.
A failed switch should leave no conversation queued for a later sign-in.
Expire a session with a direct conversation open. Sign back in as the same
player and check that the app returns to the conversation. Repeat with
another player and check that the previous conversation stays closed.
A fresh launch should still open Updates.
Set the Pakka bot ID in the same file. Check for the OpenPak badge on each
original Pakka post in Updates, including consecutive posts. Confirm that
webhooks, forwarded copies and direct messages do not receive it. Compact
mode can hide avatars while retaining the badge.

The experimental Switch build opens a read-only text feed after pairing.
Match its Updates channel and Pakka bot IDs to your deployment. A matching
display name alone will not make a message appear. Verify that only the bot
has an explicit posting exception. Check administrator privileges separately.
On a disposable copy, test posting and editing an announcement, then check
that an ordinary member can read it but cannot post, edit or delete it.
The applet uses A to read a post, X to open the inbox and Y in the inbox
to return to Updates. The feed and expanded posts show the bundled Pakka
avatar, UTC publication time when supplied in Z format and an edit marker
for revised posts. Direct messages never receive this badge. Open the web
client for announcement attachments.

In Android test builds, set the calendar ID alongside the Updates ID in
`lib/core/community_ids.dart`. The shortcut from Updates requires a forum
in the configured guild. The return shortcut accepts a text or announcement
channel. Both require View Channel and Read Message History on the
destination. Check that removing either permission hides the shortcut.
Verify the reply visibility notice in public event threads and its
absence in direct messages.

For shared DM alerts, install the Community API and message service from
the same build. Check a send followed by an immediate retry with the same
nonce. Expect a single message and at most one alert per device. A fresh
send with identical text and a new nonce should still notify. Check that
retrying a muted send after unmuting stays silent. The server remembers
send identifiers for a limited time. Refresh the conversation before
retrying a send with an uncertain result.

The Switch calendar uses the member endpoint
`GET /api/v1/channels/{forum}/threads/search?archived=false&limit=25`
with `X-Fluxer-Features: channel_threads`. Configure the expected guild,
calendar forum and Pakka owner IDs together. Verify that members can reply
to active posts but cannot start official posts. Confirm that a second
member sees a public reply and that unrelated members cannot read a DM.
The applet shows up to 25 active, unlocked events and the latest 25
messages per discussion. Use the web app for older posts.

The experimental Switch client uses Fluxer device pairing. Both the
console and the approving browser need HTTPS access to Community.
Forward WebSocket upgrades at `/gateway` on the same host. After
approval, the console checks that the gateway and the OpenPak sign-in
identify the same Community account before enabling direct messages.
A private desktop browser tunnel alone cannot connect a Switch. The QR
opens the sign-in page. The player enters a separate code there. Never
share a code, session token or approval screenshot. Test cancellation,
expiry and account revocation before enabling player access. Console
sign-in and in-game notifications remain unverified.

In the Switch test build, press X twice from Updates to reach Friends.
Press Y for Requests. Check that your own tag appears at the top. Press
Y again to send a request using the other player's full tag. On the other
account, select the incoming request with A, verify the tag and press A
to accept or B to cancel. A sent request should never offer acceptance.
Check that the new friends can open a direct conversation.
With that conversation open, send, edit and delete a message from the
other account. Each change should appear without pressing a button.
The applet checks again every ten seconds if it misses an event. Close
the applet and confirm the game resumes.

Before enabling direct message reports, deploy the OpenPak Community
server adapter with the selected-message check. Use a disposable instance
and test accounts. Report one message between two unrelated messages.
Verify the stored evidence contains just the chosen message and its own
media. An account outside the conversation must be denied. A receipt
confirms submission only. Verify staff access and follow-up separately.

For a private staff queue during outages, install the website repository's
`scripts/fluxer-native/deploy/report-queue.sql` as the database owner.
Give a dedicated reviewer role read access to
`public.openpak_pending_message_reports` only. Verify it cannot read
`fluxer_kv`. Review urgent groups first. Each row shows the earliest
pending receipt, number of submissions and priority. The receipt may
change as staff resolve reports. Evidence access requires separate
authorization. This queue does not send notifications or apply penalties.

To include current incident summaries in Pakka's private staff feed,
run Pakka's `scripts/refresh-fluxer-reports.sh` every minute as the
restricted reader. Pass the snapshot filename and mount its dedicated
directory read-only in Pakka. Set `PAKKA_FLUXER_REPORT_SNAPSHOT` to the
mounted file. Check moderation permissions before enabling this option.
The feed shows up to 50 groups with urgent cases first. Check the full
queue if the feed is unavailable or the snapshot is over two minutes old.
Keep database credentials with the exporter.

Enable the Staff pilot and sign in to OpenPak Staff with two-step
verification. Choose **Community reports** to see pending groups.
A reviewer who has no other Staff role can only view this queue,
check their session and sign out. A regular player session cannot open
the queue. If Pakka is unavailable, the view clears previous results.
A successful refresh with no pending groups displays an empty queue.

Use the dedicated `POST /api/v1/me/community/staff/reports` route for
reviewers. Configure the Fluxer adapter's `reviewers` object with the
approved human role IDs in `roles` and distinct channel IDs in `logs`
and `moderation`. Deny everyone View Channel on both private text channels.
Grant reviewers View Channel, Read Message History and Manage Channels
on both. Share a dedicated owner-only directory at `/run/openpak-review`
with the website, read-only on the website side. Set the website's
`COMMUNITY_FLUXER_REVIEW_SOCKET` to `/run/openpak-review/review.sock`.
Check that a removed role and an individual channel denial each block
the next request. The general staff activity route excludes these reports.

### Staff investigations and conversation history

Enable the Staff pilot and configure the authenticated ticket bridge to Pakka.
Forward `POST /api/v1/staff/threads` through the Staff gateway. Configure
Pakka's triage monitor, persistent storage, channel model and signed investigation
webhook. Keep the callback and ingest endpoints private. Only the website
supplies actor and scope information to the bridge.

In **Activity log**, staff with service access can select **Investigate with
T3 Code** on an eligible error and confirm the request. The website looks up
the event again and sends a limited summary. The request asks for a proposed
fix. Repeating it for the same event returns the existing investigation.
**Threads** shows retained briefs, delivery references and updates. A linked
external thread holds the full discussion. **Ask Pakka** saves a private
conversation for the requesting staff member. Ticket drafts and investigations
require current ticket access. Player chat histories are excluded.

Right-click a queue entry for contextual actions. To remove an addressed
Discord bug from **Needs attention**, open it, choose **Mark addressed** and
record a reason. The case moves to **Resolved**, where staff can reopen it.
This changes the Staff queue only. Verify permissions, lock-screen privacy
and delivery with controlled cases before rollout.

On Switch, press Y to read an incoming direct message and X to review
a report. Use Up or Down to choose a reason. B cancels and A submits.
The report includes attachments even when the console cannot display
them. Use the web app to inspect media first. Reporting leaves the player
unblocked.

Use two test accounts for blocking. In Inbox, Friends or Requests, select
the other player and press ZL. Check the tag and press B to cancel.
Repeat and press A to block. Verify the other player cannot send a new
direct message and that earlier messages remain. Press ZR from any of
those lists to see blocked players. Select the player with A and confirm
with A. Check that unblocking leaves the two players off each other's
friends list until they accept a new request.

Test one returning player and one new player. Confirm neither can open
someone else's direct messages or staff channels. Check that removing
eligibility ends access and restoring it preserves the original account.
Keep a verified backup before widening access.

### Testing the Fluxer event calendar

Pakka can supply Community events directly. Set
`PAKKA_FLUXER_CALENDAR_SOURCE=pakka` to use its event watchers without
Discord or the older Chat calendar. The publisher must be enabled.
For official Mario Kart 8 cups, set `PAKKA_FLUXER_MK8_ORIGIN` for Wii U and
`PAKKA_FLUXER_MK8D_ORIGIN` for Switch. Set `PAKKA_FLUXER_S3_ORIGIN` for
Splatoon 3 stage rotations. Use trusted HTTP or HTTPS game service origins
without credentials. Each source is optional.

Keep `PAKKA_FLUXER_CALENDAR` unset until the test forum is ready. Use a
forum named **calendar** with Upcoming, Live, Ended and Cancelled tags.
Only Pakka should be able to start posts. Allow players to reply. Test
one event, a schedule edit and a cancellation with a private destination.
Check that a feed outage leaves existing posts open until their scheduled
end. The default `chat` source still uses the private Chat calendar.

For an on-device test through the OpenPak Community hostname, the website
can temporarily route requests from one public address to an isolated
Fluxer instance. Use a dedicated test network. All devices sharing its
public address can reach the sign-in page. OpenPak still checks each
account. Configure the trusted proxy, private socket and expiry as described
in the website repository's SSO guide. Check discovery from inside and
outside the test network and again after expiry. This option is off by
default and does not enable a public launch.

### Community pilot access rules

Use PostgreSQL 15 or newer and a separate database for the pilot. On the
website set `COMMUNITY_CHAT_URL` and `COMMUNITY_CHAT_KEY` to the isolated
instance and its internal credential. Keep the existing friend chat settings.
Set `COMMUNITY_ACCOUNT_IDS` on the website and OpenVerse to the invited
account UUIDs separated by commas for an invitation-only pilot, or set
`COMMUNITY_OPEN_ENROLLMENT=1` (on the website, which forwards open-enrollment
headers to chat and OpenVerse's native bridge, and optionally on OpenVerse to
enable the web Community shortcut for all signed-in writable accounts). Enrol
pilot accounts in the pilot database
and remove them from both access lists when access ends. The website still
checks age, status and supervision. Check `/healthz/community` on the website
for pilot service health. Keep the pilot connection and key configured while
it holds data so account erasure still reaches the separate database, even
for players removed from the invitation list.

With an administrator account,
select a channel and check current access for a role or enrolled member.
Category rules apply first, then channel rules. At each level a member
exception takes priority over role decisions. A denial wins a tie between
roles. Choose Inherit to remove an exception. Moderation is limited to
staff and private history requires access to the channel. Test with
separate accounts before opening a category. Verify the change log, search,
history, follows and removal of access on each client.

For optional event cards, configure the read-only game service origins in
the chat service. Use sources that return official public tournaments and
public rotation schedules. Check planned, live, ended and unavailable states
with synthetic events before inviting players. Leave an origin unset to
disable its feed. No publishing or game administration key is required.

### Updates

To enable reviewed announcements, configure a dedicated publishing key on
chat and Pakka, enable the announcement category in the publisher and keep
the publish route private. In the website staff queue, draft a test update
with revision 1. Have a different administrator approve it, then check the
Updates channel. Use the next revision of the same key for corrections.
Remove the dedicated key to stop new publications.

### OpenVerse report routing

Update OpenVerse and the website bridge before rolling out native report controls. Both services check the signed-in viewer and target. The flag requires reaction access to someone else’s content. Read-only posting policies can remain in place.

Reports use the existing OpenVerse moderator queue and its duplicate handling. Review them there. They do not generate a separate Community staff ticket. No new schema or credentials are required.

### OpenVerse author deletion

Deploy OpenVerse before the website bridge and Community clients. No migration is required. The native feed exposes author deletion only for writable destinations and authenticated owners. The bridge verifies the account binding before requesting deletion. OpenVerse verifies the viewer, community and post again, uses the existing store removal operation, and cleans up local attachments and emoji. Keep the existing clip directory writable. Verify with a disposable post and reply in a test instance. Check that a second account cannot delete either item, and that shared links lose the preview after refresh.

### OpenVerse emoji reactions

Deploy OpenVerse first with `OPENVERSE_DATABASE_URL` and `COMMUNITY_VERSE_KEY`. Grant the database role permission to create the `openverse_reactions` table on startup. Then upgrade the website with `COMMUNITY_VERSE_URL` and the matching key so account erasure reaches OpenVerse. Update clients last. Check that an emoji added to a test reply on the web appears selected in the app and can be removed there. Hearts continue to use the console Yeah feature.

### Private message reactions

Roll out chat before the website and update clients last. No schema change is needed. Use two permitted test accounts to add the same emoji to a DM and a private group message, then add a second emoji. Verify that removing one leaves the other intact after a reload. Legacy DM clients display only the first reaction per person and replace their whole set on write.

### Community mentions

The website migration `0032_verse_mentions` stores account-scoped post references for 30 days. Expired records are purged hourly and at startup. Configure the native OpenVerse integration and account handle resolution before testing. With two eligible test accounts, post a mention in a shared public test community. Check unread state on the second account, open the original, then verify that blocking the author hides the entry. No extra service is required.

Apply the chat update before the website migration `0033_private_mentions`. The chat response includes a new group message ID only on a fresh send. Test with two eligible accounts. Mention a joined member and verify that leaving and rejoining does not recover the old preview. No separate private message text store is needed.

### Private calls

For optional mobile alerts, mount the Firebase service account file read-only on the website and set `FCM_CREDENTIALS_FILE` to its path. Keep that file out of app builds. The Community workflows read public Firebase client settings from repository variables `FCM_PROJECT_ID`, `FCM_SENDER_ID`, `FCM_ANDROID_APP_ID`, `FCM_ANDROID_API_KEY`, `FCM_IOS_APP_ID` and `FCM_IOS_API_KEY`. For iOS configure APNs in Firebase and sign with push entitlements. Unsigned CI bundles cannot receive alerts as built. Test with two consenting accounts and a signed build. Opt in on one phone, close the app, call it, tap the notification and check that joining requires Answer. Repeat with Do Not Disturb or a muted group and verify no alert arrives.

For Staff, enable the Staff pilot and forward the dedicated presence, account history and alert routes through the Staff gateway. Presence expires after 90 seconds. Mobile background alerts require the website Firebase service account and separate registrations for the Staff app. Supply the Android and signed Apple workflows with their respective client configurations, `STAFF_GOOGLE_SERVICES_BASE64` and `STAFF_GOOGLE_PLIST_BASE64`. Configure APNs and a push-enabled Apple profile. Subscriptions are session-bound and held in website memory. Register again after a restart. Confirm that a revoked moderator receives no further case alerts. Without registration, use foreground alerts.

Route the native live WebSocket and voice endpoints to the same website instance. The website tracks active calls in memory and checks DM access with the account service and group membership with the chat service. A website restart ends active calls. To test response synchronization, sign in on two clients with one account and call it from a consenting friend. Decline on one client and check that both banners disappear. Repeat with a group and verify that the other participants stay connected. Keep the existing STUN and TURN configuration for clients behind restrictive networks. Test with two consenting accounts and verify that an unrelated account cannot join using the call ID.

The website migration `0031_private_call_history` creates a table for per-account call metadata. Expired entries are hidden after 720 hours and purged on startup and hourly. Check that the website can delete rows. History is saved on normal room closure, so an interrupted call can be missing after a restart.


### Community files

Allow up to 1,500,000 bytes for the native Community JSON endpoint and 4,500,000 bytes for the form-encoded website endpoint. Keep these authenticated routes out of caches. Include attachment storage in database capacity planning. Pakka screens the post text only.
