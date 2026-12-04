# CLAUDE.md — Spotify Music Discovery

Personal single-user music-discovery toolkit. Spotify's algorithmic endpoints are
deprecated for this app, so the recommendation reasoning lives in the Claude Code
session, not in a Spotify endpoint. Python is a dumb sensing + acting layer.

## Where things are
- **What's built and why:** `HISTORY.md` (phases 0–6, the Pi MCP deploy, history layers,
  the timeline page, Apple Music layer, canon lists). Backlog: `IMPROVEMENTS.md`.
- **Discovery recipes:** `RECIPES.md`; playlist journal: `PLAYLIST_NOTES.md`.
- **Pi deploys** (MCP server, `/discovery` showcase, `/discovery/history` timeline):
  `DEPLOY_MCP.md`.

## Gotchas
- **Read data through the accessors, never the raw files:** `cli.py taste-snapshot`,
  `history-snapshot [--year]`, `canon-snapshot`. The raw dumps are huge, and the GDPR
  export carries IPs/device strings. Reason from the merged `history_summary.json`
  (Spotify + Apple), never Spotify-only counts. CoComelon and friends are household plays
  (`config/household_artists.txt`) — not taste signal.
- **Log discoveries with `log-add --new-only`** so already-known artists aren't recorded as
  finds; spot-check its "skipped" line when a pick looks familiar. Filter new candidates
  against both the taste dump and the ledger.
- **Timeline redeploy:** `apple-build` → `history-build` → `enrich-meta` → `timeline-build`
  → `timeline-inject` → `scp docs/history.local.html rachett:/var/www/discovery/history.html`.
  Never scp `docs/history.html` — it's the data-free template.
- When adding a playlist to `PLAYLIST_NOTES.md`, also add it to the `PLAYLISTS` array in
  `docs/recipes.html` and redeploy (`scp docs/recipes.html rachett:/var/www/discovery/index.html`).
- Name normalization lives in `name_match.py` — reuse it, don't write a second one. Both
  sides of album matching must use `album_name_key()`.
- Weak fields stay null, never guessed (Apple has no `shuffle`/`reason_start`). Never put a
  raw user-agent in anything deployed.
- The Spotify Web API can't flip a playlist public/private or move it into a folder — both
  are client-only.

## Run
```bash
.venv/bin/python cli.py -h       # one entry point for every primitive
.venv/bin/python probe.py        # re-verify the deprecated endpoints are still dead
.venv/bin/pytest -q
```
Redirect URI is `http://127.0.0.1:8889/callback` — port 8889 because an SNL Jupyter server
holds 8888.

## Conventions
- Secrets in `.env` (gitignored); see `.env.example`. Redirect URI must be the
  loopback IP `http://127.0.0.1:8889/callback` (see Run),
  not `localhost`.
- Spotipy token cache is `.cache` (gitignored).
- **Never** call `/v1/recommendations`, `/v1/audio-features`, `/v1/audio-analysis`,
  `/v1/artists/{id}/related-artists`, or featured/category playlists — they 403/404
  for this app (re-confirm via `probe.py`).
- Keep Python dumb: it fetches JSON and acts. No recommendation logic in Python —
  that belongs in the Claude session (Mode A). See `plans/claude_initial_plan.md` for phases.
- **Reading taste data: use `cli.py taste-snapshot`, never `Read` the raw
  `data/taste_*.json`.** The raw dump is ~55k tokens of mostly-unused metadata; the
  snapshot is ~2k and carries everything a session needs — top long-term artists, top
  genres, recent plays, and `known_artists` (the full deduped name set for filtering
  candidates to genuinely-new artists). Don't hand-write a `python -c` extractor for this.
- Every track Claude proposes MUST be verified via Spotify `search` before it is
  surfaced or added to a playlist.
- **When building playlists, never add tracks to Liked Songs** — playlist-add only.
  The Python tool (`build_playlist`) already does this correctly. If building live via
  Claude's Spotify connector, create + add items only; do **not** call `add_to_library`.
- **Playlist naming:** prefix every Claude-built playlist name with `🤖 ` so they all
  group together. The Spotify Web API can't create folders or move playlists into them
  (client-only feature), so the user keeps a "Claude" folder and drags new playlists in
  — the prefix makes them trivial to find and multi-select. Applies to both
  `build_playlist` and the connector.
- **Playlist descriptions:** write a brief (1–2 sentence) summary of the actual
  playlist — the artists, mood, era, or theme that makes it interesting. Never use a
  generic "Claude curated" label or describe the tooling. Cap ~300 chars.
- **Playlist notes journal:** after building a playlist, append a human-readable
  summary to `PLAYLIST_NOTES.md` (newest first) — the recipe/angle used, the taste
  rationale, the sequencing, cover seed, and possible tweaks. This is the story version
  the user reads later; `data/discovery_log.jsonl` stays the machine record. Mirror the
  in-chat summary; keep entries to the existing template.
- **Playlist covers:** the Claude-built playlists share a "Painterly worlds" visual
  system so they read as one collection (the visual counterpart to the `🤖 ` prefix).
  **Read `knowledge/cover_style.md` before generating any cover** — it fixes the style
  (textured impasto oil, no text) and maps palette→genre and composition→recipe.
  **Backend:** `cover_art.py` tries **Cloudflare Workers AI** (FLUX.1 schnell, keys
  `CLOUDFLARE_ACCOUNT_ID`/`CLOUDFLARE_AI_TOKEN` in `.env`, free 10k neurons/day ≈ 170 covers)
  first, then falls back to Pollinations (keyless, now often 402s; watermark auto-cropped).
  Cloudflare **rejects `seed`**, so its covers aren't reproducible — the file in `covers/` is
  the record. Force one with `--backend cloudflare|pollinations`. Flow:
  `cli.py generate-cover "<prompt>" --out covers/<name>.jpg` → `cli.py set-playlist-image <id> covers/<name>.jpg`.
  Generated covers live in the gitignored `covers/` folder (regenerable, already on Spotify).
  Runs from the local CLI or Pi (needs the write token), never the read-only MCP.

## Mode
Building Mode A (Claude-Code-native). Mode B (standalone Anthropic API) is a later,
additive option — only then add `anthropic` to requirements and an `ANTHROPIC_API_KEY`.
