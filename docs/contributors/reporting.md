# Reporting bugs

Clear reports from real consoles and games are the most useful contribution OpenPak can get
during the alpha.

## Where to report

For a public report on Discord, [search the Bugs forum](https://discord.com/channels/1563490410607677582/1584910120129794158)
and follow the [posting guide](../players/chat-rules.md#reporting-a-bug).
If a repository issue already exists, include its link.


| Problem | Where |
| --- | --- |
| A game does not work | An issue in the repository that serves it. The game's entry on [openpak.org/titles](https://openpak.org/titles) says which service that is. |
| The website or your account | An issue in [`website`](https://github.com/openpak/website) or [`account`](https://github.com/openpak/account). |
| A console setup tool or an emulator | An issue in that repository (for example [`switch-patcher`](https://github.com/openpak/switch-patcher/issues) or [`harbor`](https://github.com/openpak/harbor/issues)). Report OpenPak fork problems to the fork, not upstream. |
| Not sure | Sign in and use [openpak.org/help](https://openpak.org/help); the team moves it to the right place. |
| A security problem | **Never in public.** See below. |

The organisation's [CONTRIBUTING](https://github.com/openpak/.github/blob/main/CONTRIBUTING.md)
and [SUPPORT](https://github.com/openpak/.github/blob/main/SUPPORT.md) pages say the same, in
more detail.

## Issue forms and what to include

Every `github.com/openpak` repository inherits three structured issue forms:

- **Bug report:** for broken features, crashes or connection errors.
- **Game compatibility / test report:** for structured online test results from real consoles or
  OpenPak emulators.
- **Protocol / compatibility research:** for bounded investigations with a written evidence
  objective.

Include:

- The console or emulator, and its exact version (for an emulator, also OS, GPU driver, and
  whether it is a release or nightly build).
- The system firmware version (for Switch hardware: Atmosphère and Switch Patcher versions).
- The game title, title ID, exact update version and region.
- The error code or exact message shown on screen.
- What you did just before it happened, network topology (LAN vs. separate WAN), and whether it
  repeats.
- Redacted logs and screenshots, if you have them.

**Privacy and redaction rule — never attach:** passwords, session cookies, auth tokens, email
addresses, `prod.keys`, `PRODINFO`, firmware, game files, console dumps, or raw unredacted packet
captures.

Maintainers triage issues on a best-effort weekly cadence during public alpha (see
[Contributor backlog and triage](backlog.md#weekly-triage-and-reporting-process)).

## Security issues

Report vulnerabilities privately, following the
[security policy](https://github.com/openpak/.github/blob/main/SECURITY.md):

- Preferred: GitHub's **Report a vulnerability** button on the affected repository's Security
  tab (private vulnerability reporting).
- Or email [contact@openpak.org](mailto:contact@openpak.org) with `[Security]` in the subject.

Include the affected service, what an attacker can do and how to reproduce it. A proof of
concept against your own account is fine. Do not access other people's accounts or data, do not
degrade the service for others, and do not keep data you come across. Security reports take
priority, with a best-effort acknowledgement target within 7 days.
