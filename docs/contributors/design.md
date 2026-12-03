# The OpenPak look

One design across three surfaces: the website, the console link pages and the phone app. They are
built with completely different tools and must still read as one product, so this page is the
part that has to stay in step. It is not a style guide anybody has to admire.

## Tokens, and the one rule about them

The palette is plain custom properties that flip with the reader's system setting. **Nothing
hardcodes a colour.**

| Token | Light | Dark | For |
| --- | --- | --- | --- |
| `paper` / `paper-2` / `raised` | `#f1f4f8` / `#e7ecf3` / `#ffffff` | `#0f141d` / `#151c28` / `#1a2232` | page, inset, card |
| `ink` / `ink-2` / `muted` | `#0f172a` / `#334155` / `#5b697d` | `#f1f5f9` / `#cbd5e1` / `#8b9bb2` | text, secondary, quiet |
| `line` / `line-2` | `#dce3ed` / `#c2ccdb` | `#243044` / `#33435d` | borders, control borders |
| `cursor` / `cursor-2` | `#0891b2` / `#22d3ee` | `#22d3ee` / `#7ef2ff` | selection ring (hover/focus/current) |
| `accent` (+ `-weak`, `-line`) | `#1d4ed8` | `#60a5fa` | Signal Pak cobalt |
| `ok` / `warn` / `bad` (+ `-weak`, `-line`) | `#0d8a4b` / `#b45309` / `#dc2626` | `#34d399` / `#fbbf24` / `#fb7185` | state |

Where they live:

| Surface | File |
| --- | --- |
| Website | `website/web/src/input.css` (built by Tailwind; run `./scripts/css.sh`) |
| Console link pages | `nx-baas/link.go`, `pageCSS` — inline, because a console may not reach the site |
| App | `app/lib/theme.dart`, `Tokens.light` / `Tokens.dark` |

Three copies is a deliberate cost: each surface must work when the others are unreachable.
**When one moves, move all three** — a mismatch is visible the moment someone opens the app
beside the site.

## The tinted row

The one shape worth learning. Every list of things-with-a-state uses it: name on the left, pill
on the right, and **the tint carries the state so the pill carries the fact**.

```
┌──────────────────────────────────────────────┐
│  Stardew Valley                  ● 2 players │   green  = working
└──────────────────────────────────────────────┘
┌──────────────────────────────────────────────┐
│  Wii U                          ● Being built│   amber  = on its way
└──────────────────────────────────────────────┘
┌──────────────────────────────────────────────┐
│  PSP                              ● Planned  │   grey   = nothing claimed
└──────────────────────────────────────────────┘
```

- **green** — working, online, live.
- **amber** — being built, waiting on you. Most of a roadmap lives here; without it, unfinished
  work has to borrow a colour that means something else.
- **red** — not answering. Keep it for that, or it stops meaning anything.
- **grey** — *nothing is being claimed*: planned work, an offline friend, an expired invitation,
  a server this deployment does not check. Grey is not "slightly wrong".

Because the tint says how a thing is, the pill is free to say **what** it is — a player count,
a title, a time — instead of repeating the colour in words. The pill also carries a dot, so the
state survives for anyone who cannot rely on the tint.

Implementations: `.state-row` (website `input.css`), `.row` (`nx-baas/link.go`), `StateRow`
(`app/lib/widgets.dart`).

## Rules that keep costing us when broken

1. **Mobile first.** The narrow layout is the design; wider screens add to it. The site was
   desktop-first with patches, which is why fixing one page never fixed the next.
2. **No font under 16px on an input.** Below that iOS zooms on focus and leaves the page
   scrolled sideways — a layout bug the reader cannot undo.
3. **44px touch targets**, 60px on a console where a stick is doing the aiming.
4. **Long strings wrap** — friend codes, title ids, tokens. Horizontal scroll is the one thing a
   phone user cannot work around.
5. **No JavaScript for any journey.** The site's menu is a `<details>` element for this reason.
6. **The logo is one file.** `website/web/static/icon.svg`, copied into the app and rasterised
   for launcher icons; a redrawn copy diverges the moment the real one changes, silently.

## Looking before shipping

Neither the site nor the link pages can be judged from source. Both render to files:

```sh
cd website && PREVIEW_DIR=scratch/preview go test -count=1 ./internal/pages/ -run WritePreview
cd nx-baas && PREVIEW_DIR=scratch/link    go test -count=1 -run DumpLinkPages .
chromium --headless --window-size=390,900 --screenshot=scratch/s.png file://$PWD/scratch/preview/status.html
```

390px and 1280px for everything, plus 1280×720 for the console page. Checking desktop is not
optional: the row-note bug that put every badge at a different x was invisible on a phone.
