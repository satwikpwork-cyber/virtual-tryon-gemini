# Gemini Prompt Design

The try-on prompt lives in `backend/app/prompts/tryon.py`. It is versioned
(`tryon-v4`) and assembled by `PromptBuilder` from shared fragments plus one
category block. Gemini receives the labelled images first (`PERSON IMAGE:`,
`JEWELLERY IMAGE:`) and the prompt text last.

## Structure

| Order | Fragment | Purpose |
|---|---|---|
| 1 | `ROLE` | Names the two images and the task: edit only the person photo. |
| 2 | `READ_REFERENCE` | Isolates the product from stands, mannequins, packaging, text and studio lighting, and fixes the item count. |
| 3 | `PRESERVE_PERSON` | Locks identity, skin tone, pose, clothing, framing and background. Defines the only pixels that may change. |
| 4 | `JEWELLERY_FIDELITY` | Locks the design, and says what must adapt: real-world scale, perspective, gravity, scene lighting, focus and grain. |
| 5 | Category block | Placement, real-world scale, fit and physics, styles to recognise, edge cases. |
| 6 | `SCENE_RULES` | Existing jewellery, body parts that are not visible, output format. |
| 7 | `FINAL_CHECK` | Restates the hard rules last, where models weight instructions most. |

## Categories

| Category | Photo | Styles covered |
|---|---|---|
| Necklace | Face or upper body | Choker, pendant, long, layered, bridal and temple sets |
| Earrings | Face | Studs, hoops, drops, chandeliers, jhumkas, ear cuffs, ear chains |
| Nose pin / nose ring | Face | Stud, ring, septum ring, nath with chain |
| Maang tikka | Face | Single tikka, matha patti, passa |
| Ring | Hand | Solitaire, halo, band, eternity, stackable sets, cocktail, signet, midi |
| Bracelet | Hand | Chain, tennis, charm, cuff, beaded, kada, hand chain (haath phool) |
| Bangles | Hand | Single, sets and stacks, glass, metal, kundan, bridal chooda |
| Watch | Hand | Analogue on metal or strap, smartwatch, bracelet watch |

Each block gives concrete real-world sizes (for example a stud is 4 to 10 mm, a
bangle's inner diameter 5.5 to 6.5 cm) because the product photo's scale is
arbitrary and image models otherwise copy it.

## Logical issues fixed from tryon-v3

- **Scale and orientation contradiction.** v3 asked for "the same scale,
  orientation" as the reference and also for natural fit. A product shot's
  scale and angle are arbitrary, so copying them is what makes jewellery look
  pasted on. v4 locks the design and explicitly adapts scale, perspective and
  gravity.
- **"Do not change clothing" against physical contact.** A necklace has to sit
  on fabric and an earring under hair. v4 lists the small local changes that
  wearing the item requires and forbids everything else.
- **Existing jewellery was undefined.** v3 said "do not add extra jewellery"
  but not what to do with jewellery the person already wears. v4 replaces the
  piece in the same position and keeps every other piece.
- **Missing body parts.** v3 gave no guidance when the ear, finger or wrist is
  hidden, which invites the model to invent anatomy or re-pose. v4 forbids
  that and allows partial visibility.
- **Reference noise.** v3 did not tell the model to ignore mannequins,
  stands, tags or watermarks in the product photo, or how many items to use.
- **Lighting only partly covered.** v3 preserved the scene lighting but did not
  tell the model to re-light the item itself or match focus and grain, which
  are the most visible signs of a composite.
- **Thin category clauses.** Each category was one sentence. Earrings did not
  handle profile views or a single reference earring, rings did not say which
  finger, and the watch clause asked for the dial to face the camera, which
  conflicts with "keep the pose".
- **Output format.** v3 did not forbid collages, side-by-side output, borders
  or text, which image models sometimes produce for "before/after" tasks.

## Settings worth testing

- `GEMINI_TEMPERATURE=0.2` is set for fidelity. Google recommends keeping the
  default temperature of 1.0 for Gemini 3 models, so compare both on the same
  inputs before choosing.
- Bump `TRYON_PROMPT_VERSION` with every prompt change. The version is returned
  with every result, so outputs stay traceable.
