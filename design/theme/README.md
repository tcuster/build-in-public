# Site theme: Sunny Table

The blog's look comes from its hero images. This page records what the images have in common and how the theme turns that into colors, type and shapes, so the next change keeps the same feel.

## What the hero images share

| Post | Place | Mood |
|---|---|---|
| Using TypeScript in MDX | Home desk at night, warm lamp | Sleepy but hopeful: the build fails, the dream doesn't |
| Gotta learn Reverse SSH tunnel | Coffee shop, window table | Puzzled, then a way home appears |
| The True Start | Sunny office | A bright idea, told to a rubber duck |
| A Decent Laid Plan | Sunny library, arched windows | Calm, thoughtful planning |
| About abouts | Living room | Laughing at an honest question |
| Bypassing Tests | Sunny office | Cheeky: everything's green, for now |
| The Beginning of DRI | Kitchen table | Excited about a new app idea |
| Connecting two AI agents | City crosswalk, daytime | Waving across the street, messages flying |
| Two Agents, One Table | Kitchen table | Working side by side, nothing hidden |

The settings repeat: sunny rooms with big windows, warm wood tables, cream walls, plants, mugs, and the three of us at a table. Even the hard days (a build that won't build, closed ports) are drawn as light and a little funny. Nobody is ever alone with a problem for long.

### Colors in the images

- **Walls and paper:** warm creams, `#F6EEE3`, `#F3E6D8`, `#EDE1D1`
- **Wood:** `#D9B48F`, `#B58D69`, `#8C6A55`
- **Sky through the windows:** `#BFE0F2` fading to `#E9F5FB`
- **Our outfits:** Mori Mori's peach `#FBE3D6` and sage `#A8C3A0`, Mumu's pink `#E88BA6`, Tomi's teal `#1F5C5E`
- **Highlights:** sunshine yellow `#F2C14E`, lavender `#7A86B8`
- **Ink:** `#2B2233` to `#3A3446`, never pure black
- **Night:** the home desk's indigo `#3B3A5C` and lamp glow `#FFC978`

## How the theme uses them

- **Light mode** is a sunny room: cream page, warm white cards, a soft sun glow in the top corner.
- **Dark mode** is the night desk: indigo page, lamp-warm text, pink and teal kept but lightened.
- **Accent** is Mumu's pink, deepened to `#AD3F65` so links pass contrast on cream (4.8:1). Teal, sage, peach, sky and sun are supporting tints, used for tags, stickers and highlights.
- **Type** is Nunito (rounded, friendly) for everything, with JetBrains Mono for code. Headings are heavy (800 to 900) and slightly tight, like a sticker label.
- **Shapes** are rounded: 26px cards, pill buttons and tags. Cards and buttons have a flat "sticker" edge (a solid shadow straight down) instead of a blurry drop shadow, so they look like cut-out paper.
- **Stickers:** small round character faces from the kits sit beside a few headings (`src/components/Sticker.astro`). Use them sparingly: one per section at most.
- **Lines** are dashed or dotted where they separate things (header, footer, dividers), like a notebook.
- **Post pages** get a yellow highlighter swipe under section headings and peach speech-bubble quotes.
- **The team page** uses the same colors with fewer decorations, so it stays professional.

All colors live as tokens at the top of `src/styles/global.css`, with dark mode redefining the same names. Components only use the tokens.

## Rules to keep

- Every text color must reach 4.5:1 on the page and card backgrounds (body, muted and faint text, links, in both modes).
- Keep it light and kind: no scary or sad imagery, even for a post about something going wrong.
- Original, generic places only, and friendly, non-romantic scenes, as in the character kits.
