# Building and running a service

Every repository's README is the authority for that repository. This page explains the common
pattern; for exact per-repository commands and test checks, see
[Repository quickstarts](quickstarts.md).

## What you need

- **Go** (the version in each repository's `go.mod`) for most services.
- **PostgreSQL** for services that keep state. Migrations apply automatically at startup.
- **Podman or Docker** for test databases and container builds.
- Some game servers are C# (.NET); emulators and console clients use their own toolchains
  (CMake/Ninja, devkitPro, Flutter). Their READMEs say what.

## Updating dependencies

Use the Go version declared by each module. The NEX protocol libraries and the
patched NEX module require Go 1.25 or newer. When updating a nested module,
run the checks in that directory and again in its parent service.

For JavaScript projects, use the Node version from the repository's build or CI
configuration. Judd and the Xbox 360 Black Ops II server use Mongoose 9, which
requires Node 20.19 or newer. Use Node 22.23.4 or newer in the 22.x line for
OpenSplat and Node 24 for the Miiverse workspace.

Run `npm ci` from the directory containing the lockfile. In a workspace, run it
at the workspace root so the shared packages and generated clients are available.
Check the lockfile with `npm audit --package-lock-only` and run the project's
build and tests before publishing. Review any package overrides when upgrading
their parent dependency.

## Run a Go service

The core services follow one shape. For the account core:

```sh
git clone https://github.com/openpak/account
cd account
cp example.env .env          # then fill in the required values
set -a; source .env; set +a
go run ./cmd/account
```

`example.env` lists every variable with a comment, marks which are required, and uses
placeholder secrets you must replace. **Never commit `.env`.** Secrets that are shared between
services (for example the core's internal key) must match on both sides.

Most services then need the core. A minimal local stack is:

1. PostgreSQL.
2. `account`, the core (HTTP and internal gRPC).
3. `website`, pointed at the core with the same internal key (`CORE_INTERNAL_KEY` must equal
   the core's `ACCOUNT_INTERNAL_KEY`).
4. Whatever adapter or game server you are working on.

The [port plan](ports.md) gives every service a fixed block of ports, so a local stack does not
collide with itself. [Deploying](../self-hosting/deploy.md) has a compose file for the core
pieces.

## Tests

For Go services the clean-checkout definition of done (matching CI, independent of any local
`go.work`) is:

```sh
GOWORK=off go vet ./...
GOWORK=off go test -race ./...
```

Services with a database also have integration tests behind a build tag, run against a
throwaway PostgreSQL:

```sh
docker run -d --name openpak-pg-test -e POSTGRES_PASSWORD=test \
  -e POSTGRES_DB=account_test -p 54329:5432 postgres:18-alpine
GOWORK=off go test -tags integration -race -count=1 ./...
```

The integration tests drop and recreate the schema of the test database. Never point them at a
database you care about.

## Shared Go code

Shared code lives in library repositories (for example `nx-common`, `x360-common`,
`xb-common`). A service consumes one with a `replace` directive and a committed `vendor/` tree,
so it builds on its own, in CI and on your machine, without a sibling checkout. If you work on
several modules at once, a local `go.work` is fine; CI ignores it.

## Looking at pages without a console

Console-facing pages (such as the Switch link pages) and the website can be rendered to files
by a test, so they can be checked in a browser at the sizes that matter: a phone (390 px wide),
a desktop (1280 px) and, for console pages, 1280×720. The repository README gives the exact test
name.

## Emulators and console clients

These build with their upstream toolchains, described in each README:

| Repository | Build |
| --- | --- |
| `harbor` | CMake and Ninja (desktop), Gradle (Android), following Eden's build guide |
| `switch-msg` | Run `make test` on Linux for player selection, notification delivery and TLS cleanup. Build with `make msgd` using devkitA64 and libnx with `switch/services/ovln.h`. Host tests cannot rule out a HOME freeze with a suspended game. |
| `switch-patcher` | devkitA64 in a container: `podman run --rm -v "$PWD":/src -w /src docker.io/devkitpro/devkita64 make`; `make test` checks the logic on the host |
| `wiiu-patcher` | devkitPPC and wut, or the repository's container build |
| `3ds-patcher` | `docker/build.sh` builds the toolchain image and the app |
| `app` | Flutter: `flutter pub get`, `flutter test`, `flutter run` (add `--dart-define=OPENPAK_BASE_URL=...` for a local stack) |
| OpenPak Community (private test client) | Linux x64 uses Flutter 3.50.2, Rust, GTK 3 and WPE WebKit 2.0. Prepare the OSS profile in a fresh checkout. Follow the Community README to build and run `tool/package_community_linux.sh` with Bash, GNU tar and zstd. The installer checks the runtime libraries and WPE helpers. |

Some emulator forks depend on the shared `openpak-client` library, which is not public yet;
their READMEs say when that blocks an outside build.

To verify changes to friend lists and requests in the shared client, run
these commands from the library checkout. The API contract tests cover
incoming and outgoing requests, empty account lists and compatibility
with older servers. They run without a console or a live player account.

```sh
cmake -S . -B build-sdk -DOPENPAK_BUILD_QT=OFF -DBUILD_TESTING=ON
cmake --build build-sdk --parallel 2
ctest --test-dir build-sdk --output-on-failure
```

## Verify an Android release

Each [Android release](../players/account.md#f-droid-on-android) includes
signed APKs, a source archive and `SHA256SUMS`. Download the files into
an empty directory. Use `sha256sum -c SHA256SUMS` to verify all assets.
Use `apksigner verify --print-certs FILE.apk` to check the APK and compare
its signer certificate SHA-256 digest with the OpenPak Android release
certificate below.

```text
4e905a4e9caab23d9a85345b4320e85f263ee32fe7020c5833d3842e79c1cb06
```

The attached Community archive ending in `-source.tar.gz` includes the
pinned submodule sources. GitHub's automatic source archives omit them.
When building from Git, initialize submodules before following the recipe.

## Companion screenshots

From the current Companion checkout, run `COMPANION_SCREENSHOT_DIR="$HOME/companion-shots" npm run test:browser` in `electron/` with Chromium installed. Choose a directory outside the checkout for files you want to keep. Leave `COMMUNITY_STAGING_URL` unset for the local fixture. The test captures Home, Friends, Titles, Saves and Account at 390 × 844 using demo data. The Account capture keeps private details closed.

## Companion for F-Droid

Use the [Companion source tag](https://github.com/openpak/app/tree/fdroid-companion-v0.49.3)
for version 0.49.3 (197310483). On Debian, install `xz-utils` before
extracting the pinned Node.js archive. Check its SHA-256 against the
[recipe](https://github.com/openpak/app/blob/fdroid-companion-v0.49.3/fdroid/org.openpak.companion.yml).
Build from a disposable copy of `electron` named `fd-build`. Run
`bash build-fdroid.sh` inside that copy with Gradle 8.11.1 on PATH.
The output is an unsigned APK for catalogue review.

## Community for F-Droid

Use a disposable checkout of [Community mobile](https://github.com/openpak/community-mobile)
at `fdroid-community-v2027.1.3` with both submodules initialized. Follow the [catalogue build instructions](https://github.com/openpak/community-mobile/tree/fdroid-community-v2027.1.3/tool/fdroid).
The build rewrites dependency overrides in that checkout.
Install the host tools on a Debian build worker before running the recipe.

```bash
apt-get update
apt-get install -y build-essential cmake ninja-build pkg-config protobuf-compiler xz-utils
```

Before submitting an update, test the recipe against its pinned public
commit with the submodules initialized. Each entry under `rm` must match
at least one path in that checkout. A stale entry can pass metadata lint
and still stop the build before Flutter starts.

For a universal Community APK, use a disposable Flutter checkout for
the catalogue build. The recipe limits Gradle to one worker and runs
Flutter assembly tasks serially. Limiting Gradle alone still allows three
Dart compilers to run at once. Check that the Flutter assembly option
still applies when changing SDK versions.

For every architecture in the APK, check that the video player ships with
both mpv and the MediaKit Android helper. Run the following commands from
the checkout, setting `apk` to the unsigned build you are testing.

```bash
apk=build/app/outputs/flutter-apk/app-stableunifiedpush-release.apk
python3 tool/fdroid/check-media.py "$apk"
python3 tool/check_support.py --apk "$apk"
python3 tool/check_android_distributor.py "$apk"
```

Check that the Android license screen reflects the playback libraries
in the F-Droid build. Keep the third-party notices in the APK. In the
application settings, verify that the documentation label and the link
both use `docs.openpak.org`.

Include a playback test in release checks. Open a video attachment in
Community, wait for a visible frame, then close it and play it again.
A standalone decoder test can pass even when an Android library is absent
and the app cannot open the video.

Test encrypted notifications on an Android device with the Community
process closed. Use a disposable account. Test the built-in OpenPak provider on a fresh install and confirm that an upgrade retains an existing UnifiedPush selection.
Send one message addressed to the signed-in account. Check that the alert
hides the sender and text by default. Tap it and verify that it opens the
intended conversation. Repeat with **Message previews** enabled and check
the sender and text. In a local test fixture, also send payloads with a
different recipient and a missing recipient. Neither should show an alert.
Keep the live registration and delivery checks separate from offline tests.

For Android background delivery, close the app process between each event
on a disposable emulator. Confirm that the handler actually finished for
each event, including those expected to stay silent. A read acknowledgement
must dismiss the notification. Replay the same message after another
process restart and check that it stays silent. Send a newer message to
the same conversation and verify it appears. Check the system notification
list as well as the visible text in the notification shade.

## Preparing Android catalogue changes

For each app, keep the English listing in the app repository under
`fastlane/metadata/android/en-US`. Put phone screenshots in
`images/phoneScreenshots/` and release notes in `changelogs/<versionCode>.txt`
under that directory. Use a clean test profile without real account data.

Follow the [new app checklist](https://gitlab.com/fdroid/fdroiddata/-/blob/master/.gitlab/merge_request_templates/Default.md).
Prepare a separate catalogue change per app with just its
`metadata/<applicationId>.yml`. Verify that the source tag can be fetched
anonymously. In a clean fdroiddata checkout, set `app` to
`org.openpak.companion` or `org.openpak.community` and run the checks below.

```bash
fdroid lint "$app"
fdroid rewritemeta --list "$app"
fdroid checkupdates --auto "$app"
git diff --exit-code -- "metadata/$app.yml"
```

Check the version code and name against the APK from that same revision.
Inspect the generated catalogue listing for the correct icon, support
link, screenshot and release notes before requesting inclusion.

Use the full commit hash in each fdroiddata build. Keep the version tag
pattern for automatic updates. Both apps require an OpenPak account and
use fixed servers, so include the
[TetheredNet disclosure](https://f-droid.org/en/docs/Anti-Features/#tethered-network-services).
Verify that the generated index shows it on every APK.

### Community release checks on GitHub

For releases after 2027.1.3, merge the reviewed sources into each
repository’s main branch first. Branch pushes do not build Community apps.
Use one version across the Android release properties, catalogue recipe
and desktop `version.txt`. Create the two tags at the reviewed commits:

- In `community-mobile`, `fdroid-community-vYYYY.M.N` builds three Android packages.
- In `community-desktop`, `vYYYY.M.N` builds the desktop packages and checks
  Windows, both Mac architectures and Linux in one workflow run.

The tag must match the version in the checkout. Rerun a failed job on the
original tag for transient failures. Use a new version for source changes.
Signing and draft preparation are separate from builds. After Android
signing and publication, record the desktop run ID, source revision,
artifact IDs and both sets of digests in `.github/community/inputs.json`.
Update the release notes and dispatch **Prepare Community downloads** from
main. It verifies the tag, launch jobs and downloads before staging a draft.

For 2027.1.3, the [Android release branch](https://github.com/openpak/community-mobile/tree/android-release-2027.1.3)
pins the app commit separately from the workflow. Use the release tag for
the application source. The build jobs have read-only access. Each runs the
catalogue recipe for one architecture, scans the unsigned APK and checks
the packaged notification components, labels and release notes. The ARM64
job also verifies the source archive against both submodules and the app.

Before signing, check the candidate run, commit and SHA-256 digests. Only
the signing job should have access to signing credentials. Compare the
signing certificate to the previous release, then check every asset in the
draft against its digest before publishing the release. Verify the public
download links and the contents of `SHA256SUMS`.

### Community architecture checks

For separate Community downloads, multiply the base Android version code
by ten and add the offset below. Keep the build entries and F-Droid
`VercodeOperation` expressions in the same order.

| Flutter target | Android ABI | Offset | Example for base 3217 |
| --- | --- | --- | --- |
| android-arm | armeabi-v7a | 1 | 32171 |
| android-arm64 | arm64-v8a | 2 | 32172 |
| android-x64 | x86_64 | 3 | 32173 |

Set `CurrentVersionCode` to the highest derived code. Keep the same version
name across all three builds and provide a changelog file for every derived
code. Check that the generated index lists just one ABI per APK and that
a phone supporting both ARM variants gets the higher 64-bit code.

Before changing the packaging scheme, compare the proposed codes with
installed versions and check the signing certificate. Returning to the
unscaled base code would prevent upgrades from the larger derived codes.

### Checking Android translations

For the localized Companion and Community candidates, check English,
German, Spanish, French, Italian, Japanese, Korean, Dutch, Polish,
Portuguese and Russian. Switch languages in each app and check sign-in,
calendar navigation, profile actions and message controls. Use the same
test data in each language so changes to names or message text are easy
to spot.

In Community, run `flutter test test/features/forum/openpak_language_test.dart`.
Check that the webhook hint includes the localized channel settings path and
that the camera and microphone permission prompts use the current app name.
In Companion, run `npm run test:ui -- src/test/i18n.test.tsx` from `electron/`
to check message keys and placeholders.

Check the localized short and full descriptions under
`fastlane/metadata/android/<locale>` in both source trees. Each package
version code needs a matching changelog in every locale. After generating
the catalogue, verify each language in the summary, description and
release notes for every build. Listing translations can be checked
separately from installing an APK.

At 320 logical pixels wide, check that the Community calendar keeps the
month arrows together. Open a day and then an event. Verify the public
sharing preview in the selected language and cancel without posting.
Filter the games list to one result and check the count. In Lobbies,
check the private room and friend labels with synthetic data.
