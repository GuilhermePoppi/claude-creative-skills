# Nano Banana (Gemini Image): what Google actually documents

Checked in September 2026 against Google's official docs (ai.google.dev, developers.googleblog.com, blog.google, cloud.google.com/blog). Sources at the end. Split into **official**, **third-party tested** and **folklore**.

## JSON does not help here. Prose does.

**Official, verbatim:**
> "Describe the scene, don't just list keywords. The model's core strength is its deep language understanding. A narrative, descriptive paragraph will almost always produce a better, more coherent image than a simple list of disconnected words."

Google **never** recommends JSON for image generation. Every official example is a prose paragraph.

**The only visible controlled test** (Chase Jarvis, Dec 2025) compared JSON against the same information as prose on Nano Banana Pro. His conclusion, verbatim:
> "Skip the JSON. It's a placebo. It gives you the illusion of control without the results."

Why: the model does not execute JSON, it tokenizes it. Brackets, quotes and colons become non-visual noise competing with content tokens. Training was on natural-language captions, not structured data.

Claims that JSON improves adherence ("3% variance vs 20%") come from marketing blogs with no method, sample or images. **Folklore.**

**What this means for the skill:** JSON stays the source of truth for **permuting** and **locking** fields, but what you send to Nano Banana is the **prose version** (`prose` in `_index.json`). Author in JSON, send prose.

## Camera specs work, and Google documents which

**Official:** camera angle, lens type, focal length in mm, and f-stop. Verbatim examples:
> "Captured with an 85mm portrait lens, resulting in a soft, blurred background (bokeh)."
> "A low-angle shot with a shallow depth of field (f/1.8)"

**Camera brand is an official lever too**, and it is the direct route to amateur looks:
> "Dictate the exact camera type to change the visual DNA of the image. Ask for the shot to be taken on a GoPro for an immersive, distorted action feel, a Fujifilm camera for authentic color science, or a cheap disposable camera for a raw, nostalgic flash aesthetic."

**Film stock too:**
> "as if on 1980s color film, slightly grainy"

**Not documented anywhere:** ISO, shutter speed, specific camera body models. Nothing says they are ignored; they just never appear.

**Honest caveat:** no public controlled test isolates focal length or aperture. Documented by the vendor and consistent in the community, but not verified science.

## Official photorealistic template

> "A photorealistic [type of shot] of a [subject description] in a [setting description]. [Description of the light]. Shot from a [camera angle] with a [lens type]."

There is a parallel official template for **product photos** (studio light, softbox, angle, "ultra-realistic, with sharp focus on…") aimed at e-commerce.

## References: official limits

| Model | Objects (high fidelity) | Character consistency | Style |
|---|---|---|---|
| Gemini 3.1 Flash Lite Image | up to 14 | — | — |
| Gemini 3.1 Flash Image (**Nano Banana 2**) | up to 10 | up to 4 | up to 3 |
| Gemini 3 Pro Image (**Nano Banana Pro**) | up to 6 | up to 5 | — |

Maximum total images mixed: 14.

**Community (not measured, but consensus):** 14 is a technical ceiling, not a quality target. Fidelity drops past ~6 references. Stay within the model's high-fidelity number.

**Naming references: the official convention is plain prose, not tags:**
> "Reference inputs: When using uploaded images, clearly define the role of each. (e.g., 'Use Image A for the character's pose, Image B for the art style, and Image C for the background environment.')"

**Official gotcha:** with several images of different aspect ratios, the model adopts the ratio of the **last** image sent.

**Fixing drift, official:** if features start to slip after many edits, restart the conversation with a detailed description.

**Text in images, official:** generate the text first, then ask for the image with that text.

## Weaknesses

**Official, verbatim:**
> "Rendering small text, fine details, and producing accurate spellings may not work perfectly."
> "Advanced editing tasks like blending or lighting changes can sometimes produce unnatural artifacts."
> "While usually reliable, character consistency across edits may vary."

Reported, without reliable numbers:
- Tendency toward over-sharpening, plastic skin, halos around text.
- Logos and brand marks distort in edits and composites: relevant for brand artwork.

## Amateur look

**Google documents nothing about amateur, casual or UGC aesthetics.** The official direction is the opposite: "ultra-realistic", "sharp focus", studio light.

The amateur recipe is community convention, consistent across independent guides: explicitly instruct **against** polish: natural imperfection, domestic setting, off-center composition, "not a professional photo".

The one official hook that fits: **"cheap disposable camera for a raw, nostalgic flash aesthetic"**. Documented and worth testing.

## Sources

Official: ai.google.dev/gemini-api/docs/image-generation · developers.googleblog.com (Gemini 2.5 Flash Image, Aug 2025) · blog.google (Nano Banana Pro prompt tips, Nov 2025) · cloud.google.com/blog (Ultimate prompting guide for Nano Banana, Mar 2026)

Independent test: chasejarvis.com, "Does JSON Prompting Actually Work? Tested with Nano Banana"
