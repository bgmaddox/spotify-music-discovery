# Cover-art style — the Claude-playlist visual system

Read this before generating any playlist cover (via `cli.py generate-cover`). It's the
visual counterpart to the `🤖 ` name prefix: a consistent look so the user's Claude-built
playlists read as one curated collection. Lock the **style**, vary the **content**.

Generation is free/keyless via Pollinations (`cover_art.py`); upload is
`cli.py set-playlist-image`. Covers are square (1:1). Always run from the local CLI or
Pi (needs the app's write token), never the read-only MCP.

## The chosen direction: "Painterly worlds"

Each cover is a textured oil painting of an evocative scene matched to the playlist's
mood, with the *composition* mirroring the recipe that built it. Painterly hides AI
artifacts (garbled hands/instruments) far better than photoreal — lean into it.

## Prompt template

```
<subject/scene from the playlist's content>,
<composition rule from the recipe — see below>,
textured painterly impasto oil painting, soft cinematic light,
<palette mapped to genre/mood>, 1:1 album cover composition,
no text, no words, no lettering
```

Keep the last line verbatim every time — Pollinations otherwise sprinkles garbled text.

## Layer 1 — style (CONSTANT, the brand)

`textured painterly impasto oil painting, soft cinematic light, 1:1 album cover
composition, no text, no words, no lettering`. Don't drift from this — it's what makes
the set cohere.

## Layer 2 — content (varies per playlist)

Subject + palette from the playlist's genre and mood. Palette guide:

| Genre / mood            | Palette                                  |
|-------------------------|------------------------------------------|
| Americana / country     | warm amber, gold, burnt orange, dusk     |
| Indie / electronic      | neon blue, violet, cool city dusk        |
| Blues / roots           | deep indigo, brown, river twilight       |
| Hip hop / rap           | concrete grey, brass, warm streetlight   |
| Jazz / bossa            | candlelit amber, deep teal, smoky        |
| Christmas / winter      | cold blue, warm hearth gold, snow        |

Pick a subject that *says* the genre without text — instruments, landscapes, light,
weather, architecture. Avoid faces/figures (AI mangles them).

## Layer 3 — composition (mirrors the RECIPE — the meaningful bit)

| Recipe                  | Composition rule                                          |
|-------------------------|----------------------------------------------------------|
| Morph (A→B→C)           | left-to-right panoramic gradient journey across scenes   |
| Bridge (A↔B)            | two distinct elements meeting / fusing in the center     |
| Energy arc              | a rising-then-falling form (dawn→noon→dusk, swelling wave)|
| Deep cuts (anti-hits)   | subterranean, nocturnal, hidden-underground imagery       |
| Discovery ladder        | a path winding outward from a warm glowing center        |
| Occasion / mood set     | a single immersive scene of that occasion (dinner, drive) |
| Live cuts (Recipe 22)   | one immersive stage/venue scene — instruments and light, no crowd |
| Instrument portrait (30)| the instrument itself, single and central, against a horizon that shifts across scenes left-to-right |
| Producer / label (31)   | one room, empty — the single space every record on the playlist passed through |
| Wordless (33)           | a performance space with the performer absent — the vacant center is the subject |
| Sound of a place (17)   | the place at its own eye level — its ordinary built environment, the famous view refused |
| Answer songs (23)       | two matching elements facing each other across a divide — call and response, mirrored |
| Class of 19XX (24)      | one frozen instant of that year — a single still scene, everything in frame from the same moment |

## Conventions

- **Seed:** record the `--seed` used per cover so a cover can be regenerated identically.
  Only Pollinations honours it; Cloudflare Workers AI (the default backend since 2026-11-06)
  rejects `seed`, so for those covers record "seed n/a (cloudflare)" and keep the file.
- **Cloudflare renders the impasto style more faithfully than Pollinations did** (first run,
  Talking Back: real brushwork, no watermark). It takes "mirrored" literally — expect exact
  bilateral symmetry if the prompt asks for it.
- **One subject, uncluttered.** A single strong image beats a busy collage at thumbnail size.
- **No text, ever** — the playlist name carries the words; the cover is pure atmosphere.
- **Landmarks are an attractor — name the place and you get the postcard.** The Recipe 17
  Paris cover (2026-08-29) asked for banlieue tower blocks and got a giant centered Eiffel
  Tower, garbled text and all, because "Paris" was in the prompt. Fix: drop the city name and
  every landmark noun, and describe the built environment literally (slab blocks, sodium
  streetlights, motorway). Seed 4471 landed it; seed 9314 is the cautionary one.
- **Rooms and interiors resist the painterly style.** Empty-room and stage subjects come back
  photoreal no matter how the style line is weighted (four attempts on the Recipe 33 cover,
  2026-08-15, all photoreal). Instruments, landscapes and weather take the impasto treatment
  readily. If a composition rule calls for a space, expect to fight for it or accept the drift.
- **Vary the subject across covers, not just the palette.** "Instrument leaning against a wall
  in warm light" is the generator's default attractor and two playlists in a row landed on it —
  they read as the same record at thumbnail size. Check the previous cover before generating.
- **Cloudflare/FLUX forges painter's signatures.** Both 2026-11-14 holiday covers came back
  with a fake signature in the bottom-left corner ("Ssrin 2019"), despite the no-text line.
  Check the corners. The fix: crop a 90% square anchored away from the signature, then upscale to 1024.
- **Paired covers:** for a playlist pair (Thanksgiving/Christmas), use the same scene and swap
  the season. The prompt keeps the subject nouns identical and changes only weather and palette.
