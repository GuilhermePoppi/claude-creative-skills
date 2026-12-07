---
name: openverse-sounds
description: Searches and downloads Creative Commons sounds, SFX, ambiences and music from Openverse (aggregates Freesound, Jamendo, Wikimedia), keeping license credits. Use when someone asks for a free or royalty-free sound effect, ambience or track, or mentions Openverse.
---

# Openverse: CC sound library

Public API, no key (anonymous limit ~100 requests/day, 5 per minute).

## Search

```bash
curl -s "https://api.openverse.org/v1/audio/?q=TERM&page_size=10&license_type=commercial&length=short" \
 | python3 -c "import json,sys;[print(r['id'],r['license'],r['duration'],r['title'],r['url'],sep=' | ') for r in json.load(sys.stdin)['results']]"
```

Useful filters:
- `license_type=commercial`: safe for client work (always use it on paid jobs)
- `license=cc0`: no attribution needed
- `length=short|medium|long` (short < 30 s)
- `category=sound_effect|music|podcast`
- `source=freesound` (best source for SFX)

`duration` is in milliseconds.

## Download

Default destination: `./sfx/openverse/<project>/`. File name: `<function>_<first 8 chars of id>.mp3` (e.g. `click_3f2a91bc.mp3`, `whoosh_0b7d55e1.mp3`).

```bash
mkdir -p sfx/openverse/PROJECT && curl -sL "URL" -o sfx/openverse/PROJECT/NAME.mp3
```

License other than CC0 → add a line to `CREDITS.txt` in the same folder: title, author (`creator`), license, `foreign_landing_url`.

## Taste

- One sound per function across the whole piece (one click, one whoosh, one pop), so the sound design reads as a system.
- Prefer physical timbres (paper, wood, fabric, air) over synthetic blips.
- Openverse is a free library and leans generic: use it for ambiences and raw material. Signature sounds are still worth designing for the piece.
