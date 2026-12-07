# claude-creative-skills

[Claude Code](https://claude.com/claude-code) skills I use daily as a creative director working on generative media, motion and social video. Each one turns a piece of production know-how into something an agent can follow.

| Skill | What it does |
|---|---|
| [`json-image-prompts`](skills/json-image-prompts) | Structured image prompts + batch variations by permuting 2–3 fields. Phone-photo realism, product/apparel rules, and a sourced note on why Nano Banana wants prose, not JSON. Includes `variations.py`. |
| [`motion-taste`](skills/motion-taste) | A motion design quality bar distilled from 10 reference films: narrative arc, typography, easing, pace, sound, a banned list of "looks AI-made" tropes and a pre-render checklist. |
| [`openverse-sounds`](skills/openverse-sounds) | Finds and downloads Creative Commons SFX, ambiences and music from Openverse with license filters and automatic credits. No API key. |

## Install

```bash
git clone https://github.com/GuilhermePoppi/claude-creative-skills
cp -r claude-creative-skills/skills/* ~/.claude/skills/
```

Claude Code picks them up automatically. Mention the task ("make 12 product photo variations", "review this motion piece", "find a paper whoosh SFX") or call them by name (`/json-image-prompts`).

## Try the batch generator without Claude

```bash
cd skills/json-image-prompts
python3 scripts/variations.py examples/base.json examples/axes.json --out batch/
# 12 variations in batch/, plus batch/_index.json with a prose version of each
```

## License

MIT
