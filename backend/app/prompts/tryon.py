"""Prompt fragments for the jewellery try-on.

The prompt is assembled by ``PromptBuilder`` in this order:

1. ROLE: what the model is and what the two input images are.
2. READ_REFERENCE: how to isolate the product from the reference photo.
3. PRESERVE_PERSON: what must not change in the person's photo.
4. JEWELLERY_FIDELITY: what must not change in the product, and what must
   adapt (scale, perspective, lighting) so it looks worn rather than pasted.
5. The category block: where the piece goes, how big it is in real life, how it
   behaves physically, and the common styles and edge cases for that category.
6. SCENE_RULES: existing jewellery, body parts that are not visible, and the
   output format.
7. FINAL_CHECK: the hard prohibitions, restated last.

Bump ``TRYON_PROMPT_VERSION`` whenever any fragment changes, so every stored
result can be traced to the exact instructions that produced it.
"""

from dataclasses import dataclass

from app.models.gemini import JewelleryCategory

TRYON_PROMPT_VERSION = "tryon-v4"

ROLE = (
    "You are a high-end commercial jewellery retoucher producing a photorealistic "
    "virtual try-on. You receive two images. PERSON IMAGE is a real photograph of "
    "a person. JEWELLERY IMAGE is a product photograph of the item to try on. "
    "Edit ONLY the PERSON IMAGE so that the same person is wearing that exact "
    "item, and return a single photograph that looks as if it had been taken "
    "with the item already on."
)

READ_REFERENCE = (
    "How to read the JEWELLERY IMAGE: use only the jewellery itself. Ignore its "
    "background, display stand, bust, mannequin, hand or model wearing it, box, "
    "packaging, price tags, labels, watermarks, logos and any text. If the "
    "reference shows a pair or a set (for example two earrings or several "
    "bangles), keep the same count, unless the item-type instructions below say otherwise. If it shows several different products, use "
    "only the most prominent one. Studio reflections and shadows in the "
    "reference belong to the studio, not to the item: do not copy them."
)

PRESERVE_PERSON = (
    "Keep the person unchanged: the same identity and facial features, skin "
    "tone, hairstyle, makeup, expression, pose, body proportions, clothing, "
    "camera angle, framing and background. Do not beautify, retouch, slim, "
    "lighten or smooth the person in any way. The only pixels you may change "
    "are the ones the item covers, the contact shadows and reflections it "
    "casts, and the smallest local adjustments that physically wearing it "
    "requires, such as a strand of hair falling in front of an earring or "
    "fabric meeting a necklace chain."
)

JEWELLERY_FIDELITY = (
    "Reproduce the item's design exactly: shape, proportions between its parts, "
    "number and arrangement of stones, metal colour and finish (yellow, rose or "
    "white gold, silver, oxidised, polished, matte), gemstone colours and cuts, "
    "enamel, engraving, texture and every visible detail. Never redesign, "
    "simplify, add to, or invent missing parts of it. "
    "What must adapt is how it sits in this photo: scale it to its real-world "
    "size relative to this person's body (the product photo's scale is "
    "arbitrary), turn and foreshorten it to match the body's angle and the "
    "camera's perspective, and let flexible parts such as chains and drops hang "
    "with gravity. Re-light it with this scene's light: the direction, softness, "
    "colour temperature and intensity of its highlights, reflections and "
    "shadows must come from the person's environment. Match the photo's focus, "
    "depth of field, sharpness, noise, grain and colour grading, so the item is "
    "exactly as crisp or soft as the skin around it."
)


@dataclass(frozen=True, slots=True)
class CategoryPrompt:
    """Everything the prompt says about one jewellery category."""

    name: str
    expected_photo: str
    placement: str
    scale: str
    physics: str
    styles: str
    edge_cases: str

    def render(self) -> str:
        return "\n".join(
            [
                f"ITEM TYPE: {self.name}.",
                f"Expected photo: {self.expected_photo}",
                f"Placement: {self.placement}",
                f"Real-world scale: {self.scale}",
                f"Fit and physics: {self.physics}",
                f"Styles to recognise: {self.styles}",
                f"Edge cases: {self.edge_cases}",
            ]
        )


CATEGORY_PROMPTS: dict[JewelleryCategory, CategoryPrompt] = {
    JewelleryCategory.NECKLACE: CategoryPrompt(
        name="necklace",
        expected_photo=(
            "a face or upper-body photo in which the neck and at least part of "
            "the collarbone area are visible."
        ),
        placement=(
            "around the neck, centred on the body's midline as seen from this "
            "camera angle, with the clasp hidden behind the neck."
        ),
        scale=(
            "chain thickness and pendant size must be in proportion to the neck "
            "and collarbones. A typical pendant is 1 to 3 cm, and a choker sits "
            "about 2 to 3 cm above the collarbones."
        ),
        physics=(
            "the chain drapes in a smooth curve under gravity and follows the "
            "neck and chest contours. It passes behind the neck, so the back "
            "part is hidden, and it is partly hidden by long hair where hair "
            "falls in front of it. The pendant hangs at the lowest point of the "
            "chain and lies on the skin or the clothing with a soft contact "
            "shadow. On a turned head or body the chain follows that rotation."
        ),
        styles=(
            "choker (tight at the base of the neck), princess or pendant length "
            "(resting on or just below the collarbones), long or opera length "
            "(falling onto the chest), layered necklaces (keep every layer and "
            "the spacing between them), and heavy bridal or temple sets (wide "
            "collar shape that sits flat on the collarbones). Keep the length "
            "shown in the reference."
        ),
        edge_cases=(
            "If the neckline of the clothing is high, the necklace sits on top "
            "of the fabric and does not show skin that the clothing covers. If "
            "the person already wears a necklace, replace it with the new one "
            "rather than layering both. If the reference is a pendant without a "
            "chain, add a plain fine chain in the same metal colour and nothing "
            "else."
        ),
    ),
    JewelleryCategory.EARRINGS: CategoryPrompt(
        name="earrings",
        expected_photo=(
            "a face photo, front view or profile, in which at least one ear or "
            "earlobe is visible."
        ),
        placement=(
            "on the earlobe, at the point where a piercing would be. Ear cuffs "
            "and climbers follow the outer rim of the ear instead, as shown in "
            "the reference."
        ),
        scale=(
            "relative to the earlobe and the ear. A stud is usually 4 to 10 mm, "
            "a small hoop 1 to 2 cm across, and a drop or jhumka 2 to 6 cm long."
        ),
        physics=(
            "studs sit flat on the lobe. Hoops, drops, chandeliers and jhumkas "
            "hang straight down under gravity from the piercing, regardless of "
            "head tilt, and may rest against the neck or jaw with a small "
            "contact shadow. On a turned head the far earring is foreshortened "
            "or hidden behind the head."
        ),
        styles=(
            "studs, hoops and huggies, drops and danglers, chandeliers, jhumkas "
            "(bell-shaped drops), ear cuffs and climbers, and ear chains that "
            "connect to the hair. Mirror the pair correctly: the left and right "
            "earrings face outward symmetrically."
        ),
        edge_cases=(
            "Put an earring on every visible earlobe. If only one ear is "
            "visible, show only one earring and do not invent the hidden ear. "
            "If hair covers an earlobe, let the earring peek out from under the "
            "hair where it would naturally show, without moving the hair. If "
            "the reference shows a single earring, still dress both visible "
            "ears with matching copies. If the person already wears earrings, "
            "replace them."
        ),
    ),
    JewelleryCategory.NOSE_PIN: CategoryPrompt(
        name="nose pin or nose ring",
        expected_photo=(
            "a face photo, front or three-quarter view, with the nose clearly "
            "visible."
        ),
        placement=(
            "on the side of the nostril (the ala), at the crease where a nostril "
            "piercing sits, or through the septum if the reference is a septum "
            "ring. If the person already has a nose piercing or nose jewellery, "
            "use that position and side. Otherwise use the nostril that is more "
            "visible to the camera."
        ),
        scale=(
            "a nose stud is small, about 2 to 5 mm. A nose ring is about 6 to "
            "12 mm across. A bridal nath can be 3 to 5 cm across."
        ),
        physics=(
            "a stud sits flush on the skin with a tiny contact shadow. A ring "
            "passes into the nostril, so the part inside is hidden, and hangs "
            "slightly with gravity. A nath with a chain runs from the nose ring "
            "across the cheek to the hair or ear in a gentle sagging curve, "
            "resting on the cheek."
        ),
        styles=(
            "stud or pin, hoop or ring, septum ring, and traditional nath with "
            "or without a chain."
        ),
        edge_cases=(
            "Do not change the nose shape or size. If the face is in profile "
            "with the chosen side hidden, use the visible side. If the person "
            "already wears nose jewellery, replace it."
        ),
    ),
    JewelleryCategory.MAANG_TIKKA: CategoryPrompt(
        name="maang tikka (forehead ornament)",
        expected_photo=(
            "a face photo, front view, with the forehead and hairline visible."
        ),
        placement=(
            "the pendant rests on the centre of the forehead, just below the "
            "hairline and above the brows, aligned with the middle of the face. "
            "The chain runs back from the pendant along the hair parting and is "
            "fixed at the crown of the head. A matha patti also has side chains "
            "that follow the hairline toward the temples."
        ),
        scale=(
            "the pendant is usually 1.5 to 4 cm, in proportion to the width of "
            "the forehead."
        ),
        physics=(
            "the pendant lies flat against the forehead with a soft contact "
            "shadow. The chain sits on top of the hair, follows the parting and "
            "disappears into the hair at the crown. On a tilted head the pendant "
            "still hangs along the face's centre line."
        ),
        styles=(
            "single maang tikka, matha patti with side chains, and passa (a fan "
            "shaped piece worn at one side of the head; place it on the side "
            "shown in the reference)."
        ),
        edge_cases=(
            "If the hair has no centre parting, run the chain naturally over the "
            "hair toward the crown without restyling the hair. If a dupatta or "
            "veil covers the head, the chain runs under its front edge. Do not "
            "cover or change the eyebrows."
        ),
    ),
    JewelleryCategory.RING: CategoryPrompt(
        name="ring",
        expected_photo="a photo of a hand in which the fingers are visible.",
        placement=(
            "on the ring finger by default, between the knuckle and the base of "
            "the finger. If the person already wears a ring, put the new ring on "
            "that finger and remove the old one. If the ring finger is hidden, "
            "use the most visible finger. Statement and cocktail rings may go on "
            "the middle or index finger. Midi rings sit above the middle "
            "knuckle, and the reference usually shows this."
        ),
        scale=(
            "the band's inner width equals the finger's width at that point. The "
            "stone or face must be in proportion to the finger, so a 1 carat "
            "solitaire is about 6 mm across."
        ),
        physics=(
            "the band wraps fully around the finger, so the back is hidden and "
            "the visible part follows the finger's perspective as an ellipse. "
            "The stone or face sits on the back of the hand side, upright. The "
            "ring casts a contact shadow on the finger and neighbouring fingers "
            "and slightly compresses the skin."
        ),
        styles=(
            "solitaires, halo and cluster rings, plain bands, eternity bands, "
            "stackable sets (keep the count and order), cocktail rings, signet "
            "rings and adjustable open rings."
        ),
        edge_cases=(
            "If the hand is in a fist or the palm faces the camera, show the "
            "band as it would appear from that side, with the stone partly "
            "visible over the edge or hidden on the far side. Do not change the "
            "number of fingers, their length, nails or nail polish."
        ),
    ),
    JewelleryCategory.BRACELET: CategoryPrompt(
        name="bracelet",
        expected_photo="a photo of a hand and wrist.",
        placement=(
            "around the wrist, just on the forearm side of the wrist bone. "
            "Charm and chain bracelets sit loosely, slightly lower over the "
            "wrist bone."
        ),
        scale=(
            "the inner circumference fits this wrist, slightly loose for chains "
            "and tennis bracelets and close-fitting for cuffs."
        ),
        physics=(
            "it wraps all the way round, so the far side is hidden and the "
            "visible part follows the wrist's curve in perspective. Chains and "
            "tennis bracelets sag toward the ground. Charms hang and may overlap. "
            "Rigid cuffs keep their shape. There is a soft contact shadow where "
            "it touches skin. No floating, no gaps and no clipping into the arm."
        ),
        styles=(
            "chain, tennis, charm, cuff, beaded, kada (thick rigid bracelet), "
            "and hand chain or haath phool, which links the bracelet to a ring "
            "across the back of the hand (keep the links lying flat on the "
            "hand)."
        ),
        edge_cases=(
            "If a sleeve covers part of the wrist, the bracelet sits at the "
            "sleeve's edge or partly under it. If both wrists are visible, put "
            "it on the wrist that is more visible. If the person already wears a "
            "bracelet or watch on that wrist, keep the watch and replace any "
            "bracelet."
        ),
    ),
    JewelleryCategory.BANGLES: CategoryPrompt(
        name="bangles",
        expected_photo="a photo of a hand, wrist and lower forearm.",
        placement=(
            "around the wrist and lower forearm, resting on the wrist bone and "
            "the base of the hand."
        ),
        scale=(
            "the inner diameter is a little wider than the widest part of the "
            "hand, about 5.5 to 6.5 cm for an adult, so the bangles are loose on "
            "the wrist."
        ),
        physics=(
            "bangles are rigid circles. They appear as ellipses in perspective, "
            "slide down under gravity, rest at slightly different angles, touch "
            "and partly overlap each other and cast small shadows on one "
            "another and on the skin. They never pass through the hand or arm."
        ),
        styles=(
            "a single bangle, a matched set or stack (keep the exact number, "
            "order and colours from the reference), glass bangles (transparent "
            "with coloured reflections), metal and gold bangles, kundan or "
            "stone-set bangles, and bridal chooda (many bangles extending up "
            "the forearm)."
        ),
        edge_cases=(
            "If the reference shows one bangle, add only one; do not multiply "
            "it into a stack. If both wrists are visible "
            "and the reference shows a pair of sets, put one set on each wrist. "
            "If a sleeve covers the forearm, the stack ends at the sleeve."
        ),
    ),
    JewelleryCategory.WATCH: CategoryPrompt(
        name="watch",
        expected_photo="a photo of a hand and wrist.",
        placement=(
            "on the wrist, just above the wrist bone on the forearm side, with "
            "the dial on the back of the wrist. Use the wrist that is more "
            "visible."
        ),
        scale=(
            "the case diameter is in proportion to the wrist, typically 36 to "
            "44 mm for men's watches and 26 to 36 mm for women's watches."
        ),
        physics=(
            "the strap or bracelet wraps fully around the wrist with no gaps, "
            "and its far side is hidden. The case sits flat on the wrist and is "
            "foreshortened with the wrist's angle; do not rotate the wrist to "
            "show the dial. The crystal reflects the scene's light. Metal links "
            "follow the wrist's curve and leather or rubber straps bend "
            "smoothly."
        ),
        styles=(
            "analogue watches with metal bracelets, leather or fabric straps, "
            "smartwatches (keep the screen exactly as shown in the reference), "
            "and bracelet watches that look like jewellery."
        ),
        edge_cases=(
            "Keep the dial design, numerals, logo position, hand positions and "
            "date window exactly as in the reference; do not change the time "
            "shown or add text. If a sleeve covers the wrist, place the watch "
            "at the sleeve's edge. If the person already wears a watch, replace "
            "it."
        ),
    ),
}

SCENE_RULES = (
    "Existing jewellery: if the person already wears an item in the same place "
    "as the new one, replace it, rebuilding the skin, hair or clothing it "
    "covered so that no trace of the old item remains. Keep every other piece "
    "of jewellery the person already wears exactly as it is. "
    "Visibility: if the body part the item needs is not visible, or is fully "
    "covered, do not invent it, do not change the pose, and do not re-crop the "
    "photo. Place the item only where it would really be visible in this "
    "photo, even if that means only part of it shows. "
    "Output: return one photograph with the same framing, crop and aspect ratio "
    "as PERSON IMAGE. No text, captions, labels, borders, watermarks, collages "
    "or side-by-side comparisons."
)

FINAL_CHECK = (
    "Before you finish, check: the person is unchanged and recognisably the "
    "same; the skin tone has not been lightened or altered; the background, "
    "clothing and pose are unchanged; exactly the item from the reference "
    "appears, in the correct count, with its design unchanged; it sits at a "
    "believable real-world size; its lighting, shadows and sharpness match the "
    "photo; and nothing else has been added."
)
