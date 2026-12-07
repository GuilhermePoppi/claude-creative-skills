---
name: json-image-prompts
description: Builds image-generation prompts as structured JSON and expands them into batches of variations by permuting a few fields. Use when someone needs many coherent images of the same product or scene to pick the best ones from (product photos, apparel mockups, e-commerce catalog, UGC-style or phone-photo creatives), or wants existing prompts reviewed, fixed or converted to JSON. Triggers: JSON prompt, structured prompt, prompt variations, image batch, mockup, product photo, UGC, phone photo, catalog, Nano Banana, Gemini, Seedream, Flux, Imagen, Midjourney.
argument-hint: "[scene or product] [how many variations]"
---

# JSON image prompts

Generate large, internally consistent batches of images so a person can pick a few.
Productivity does not come from writing many prompts. It comes from **locking almost everything and permuting very little**.

## First: does the model respect JSON?

Many models do not read structure; they flatten JSON into plain text.
Even then JSON stays useful, as **authoring discipline and a permutation engine**, not as fine control. Never promise control the model does not have.

> **For Nano Banana / Gemini the answer is known: prose, not JSON.** Google recommends a narrative paragraph and never documents JSON. **Author in JSON, send the prose version.** `variations.py` writes both. Details and sources in `references/nano-banana.md`.

For any other model, test once before trusting it:

1. Same scene, same seed, two generations: one with JSON, one with the same content as prose.
2. Nearly identical results → the model flattened it.
3. Flip a single field (e.g. `lighting` from window light to sodium vapor), keep the rest. If only that changes, the model follows fields. If everything changes, it does not.

Record the verdict per model and reuse it.

## Schema

Use these fields in this order. Leave out anything undecided: an empty field is noise, and **over-specification produces incoherence**, not precision.

```json
{
  "subject":        "what, in one concrete sentence",
  "subject_detail": "material, exact color, finish, condition",
  "scene":          "where, and what is around it",
  "surface":        "what the object rests on",
  "composition":    "framing, angle, how much of the frame it fills",
  "camera":         "device, focal length, height, tilt",
  "lighting":       "one source, direction, temperature, quality",
  "color":          "palette, dominant, overall temperature",
  "texture":        "grain, noise, artifacts, imperfections",
  "mood":           "emotional register, no quality adjectives",
  "constraints":    ["what must not appear"],
  "aspect_ratio":   "1:1",
  "seed":           123456
}
```

**Writing inside fields**

- Concrete phrases, not quality adjectives. `"window light from the left, hard shadow on the right"` works; `"beautiful lighting"` says nothing.
- One decision per field. Two light sources in `lighting` give incoherent light.
- Never write text that should be printed in the image. See *Artwork and type*.
- `constraints` as a short literal list. A long negative list dilutes.

## Variations

**Lock the product. Permute the context.** Never varies within a batch: `subject`, `subject_detail`, `aspect_ratio`. Varies: `scene`, `surface`, `lighting`, `camera`, `composition`.

Two or three axes per batch, at most. Five axes produce hundreds of images that differ in everything and teach nothing. The point is comparison, and comparison needs one thing to change at a time.

```bash
python3 scripts/variations.py base.json axes.json --out batch/ --limit 60
```

`--fixed-seed N` uses the same seed everywhere to isolate the effect of each field.

## Vocabulary that changes the result

**Camera**: focal length really changes perspective. 24mm distorts and widens, 35mm is the natural eye, 50mm is neutral, 85mm compresses and isolates. Height and tilt matter more than the camera body name.

**Light**: name **one** source, its direction and quality: side window, late-afternoon sun, sodium vapor, warehouse light, open shade.

**Composition**: top-down (flat lay), eye level, low angle, close-up. Say how much of the frame the subject fills; that decides whether it reads as a thumbnail.

**Avoid**: `8k`, `hyperdetailed`, `masterpiece`, `award winning`, `octane render`, `trending on artstation`. In current models they push toward polished-render aesthetics, the opposite of a photo.

## Phone-photo realism

Describe the **technical signature**, not the phone brand. "Shot on iPhone" tends to pull Apple's polished ad look instead of a casual photo.

What makes a real phone photo:
- wide depth of field, almost everything in focus
- flat dynamic range, lifted shadows
- aggressive sharpening with slight edge halos
- visible shadow noise, noise-reduction smear
- slightly crooked, handheld framing
- one uneven light source with the room's color cast
- small imperfections: dust, lint, a finger near the edge

What gives AI away even with a good prompt: symmetrical folds, everything sharp *and* bokeh at once, a background too clean, composition too centered, pure `#000` black, over-sharpening.

**Post sells the effect.** Grain, slight chromatic aberration, JPEG recompression, downscale and upscale, white-balance drift. A clean generated image never passes as a photo.

## Artwork and type on products

**Do not generate the print with the scene.** The model will not reproduce the exact font or artwork, and generated type melts in the details.

Generate the scene with a **blank** product, then composite the art: mask the area → displacement map from the fabric's own luminance → normal blend at 92–96% so the texture comes through → the same grain over everything.

If a real photo of the product exists, composite onto it. No generation matches real drape and material.

## Apparel and e-commerce

- State the fit explicitly: slim, regular, oversized. Getting it wrong causes returns.
- Finishing details that show: collar type and rib width, straight or curved hem, sleeve hem.
- Real color sampled from the garment, never pure black or pure white.
- Square for marketplaces, subject filling 40%+ of the frame: storefronts show ~200 px thumbnails.
- Before publishing a generated image in a listing, check the platform's rules on synthetic images and labeling. They vary and they change.

## Deliverable

For each batch, return:
1. the base JSON with locked fields
2. the permuted axes and the resulting count
3. the generated files in a folder
4. which fields are hypotheses to test, and how to read the result

Do not hand over hundreds of files without a way to read them. The value is in the comparison.

## Files

- `scripts/variations.py`: expands base + axes into N JSON files, with an index holding a prose version of each.
- `examples/base.json` + `examples/axes.json`: a black t-shirt in three settings, 3 × 2 × 2 = 12 variations.
- `references/nano-banana.md`: what Google actually documents about prompting Gemini image models.
