# birdokulo – brand kit

Every falkOSS project has its own name, logo, colours and look; falkOSS appears only as publisher.

## The design

- **Mark – the golden eagle's eye** (*birdokulo*: *birdo* bird + *okulo* eye – a bird's eye, the view from above):
  a straw-yellow iris with a dark umber rim and a small black pupil, cut flat at the top by the straight ridge of the
  brow – the eagle's stare, without drawing a bird. It is drawn as an instrument, not as a nature print: the iris is a
  segmented measuring ring, a reticle runs through the pupil and carries a scale where it leaves the eye – the eye
  that finds the address. The pupil sits a little forward: the eagle looks ahead.
- **Small mark** (16–48 px): the plain eye – solid iris, heavier rim and brow, no reticle.
- **One colour** (`mark-black`, `mark-white`): brow and eye solid, the pupil cut out, a gap between brow and eye.
- **Wordmark** – `birdokulo` in the system's monospace font, bold, nothing else;
  nine letters, set at a fixed 0.6 em each. OPEN: outlines instead of a font.
- **Colours** – near-black granite ground, paper for the brow and text, one accent: **straw**, the iris of an adult
  golden eagle. Deliberately paler and yellower than falkOSS's amber and notenwart's brass.

| Colour | Hex | Use |
|---|---|---|
| Granite | `#15171A` | ground |
| Paper | `#EEEAE2` | brow, text on dark – 15.0 : 1 on granite |
| Ink | `#1B1D20` | brow, text on light – 16.9 : 1 on white |
| Straw | `#E8C46A` | the one accent: the iris – 10.7 : 1 on granite |
| Straw (on light) | `#8A6410` | the accent as text or line on light – 5.4 : 1 on white |
| Umber | `#5C3A1A` | the rim of the iris – 6.0 : 1 against straw (only next to straw, not as text) |
| Pupil | `#0B0B0C` | the pupil – 11.7 : 1 on straw |
| Steel | `#6B747C` | reticle and rules on dark – 3.8 : 1 on granite (graphics only); on light `#646C74`, 5.3 : 1 |
| Reed | `#8B929A` | muted text on dark – 5.7 : 1 on granite |

Contrast is the WCAG ratio, computed from the hex values.

## The name

```
birdo  (Esperanto: bird)
okulo  (Esperanto: eye)
birdokulo – a bird's eye
```

*birdokulo* is Esperanto: *birdo* (bird) and *okulo* (eye) – a bird's eye, the view from above that sees every street
and every house. Say *bir-do-KU-lo*. On the command line it is `birdokulo`, with `birdo` – Esperanto for bird – as a short alias. **OPEN**: the
compound is not in a dictionary yet; to be confirmed (PIV or a speaker) before it is published.

Everything here is generated: edit `generate.py` (the drawing) – `brandkit.py` (the export) stays as it is – then run
`python3 generate.py` (needs `rsvg-convert` from Homebrew `librsvg`). It writes `svg/`, `png/` and `web/`.

| Use | File |
|---|---|
| GitHub organisation avatar | `png/social/github-avatar-500.png` |
| GitHub social preview, link previews | `png/social/birdokulo-social-1280x640.png` |
| Website head (copy to the website) | `web/` – favicon.svg (follows light/dark), favicon.ico, apple-touch-icon.png, icon-192/512.png, social.png, site.webmanifest |
| Headers, documents, profile | `svg/birdokulo-lockup-on-dark.svg`, `-on-light.svg` (PNG: `png/lockup/`) |
| Wordmark alone | `svg/birdokulo-wordmark-on-dark.svg`, `-on-light.svg` |
| Mark alone (transparent) | `svg/birdokulo-mark-on-dark.svg`, `-on-light.svg`; one colour: `-black.svg`, `-white.svg` |
| App-like icon | `png/icon/` (rounded), `png/icon-square/` (edge to edge), `png/icon-small/` (16–48 px) |

## Where it is used

This repository is the brand's one source; the others carry copies of what they show and are updated by copying,
never edited there:

| Repository | Copies |
|---|---|
| `birdokulo/website` | `web/`, the lockup and mark on dark (`assets/`) |
| `birdokulo/.github` | the lockups in the organisation profile |
| `birdokulo/birdokulo` | `web/favicon.*` and the lockup on dark in `docs/assets/`; `web/favicon.svg` in the web app's `web/public/` (if there is one) |

## Rules for the design (as for all falkOSS projects)

- One accent colour, near-black or a clear light ground; straight edges where it fits; no glow, neon or gradients
  unless the project's idea needs them.
- A small variant for 16–48 px that still reads.
- A wordmark as outlines (no font needed where it is shown); fonts only under a free licence (e.g. SIL OFL), never
  loaded from a font service – fonts go to `fonts/` with their licence, and into `REUSE.toml`.
- The name is always lowercase.

## Licences and rights

| Files | Licence |
|---|---|
| `generate.py`, `brandkit.py`, this README | [MIT](LICENSES/MIT.txt) |
| the artwork: `svg/`, `png/`, `web/` | [CC BY-ND 4.0](LICENSES/CC-BY-ND-4.0.txt) |

The artwork may be copied and passed on – also in apps distributed through app stores and in other software – as it
is and naming falkOSS; changed versions may not be passed on. The licence covers the artwork's copyright, not the
name: birdokulo's name and brand belong to falkOSS – Falcon Lake Open Source Software gUG (haftungsbeschränkt) i. G., the publisher of birdokulo. They may be used to refer to birdokulo,
not for other products or in a way that suggests endorsement. **OPEN**: trademark search and registration, and a
review of these terms by someone who knows the law.
