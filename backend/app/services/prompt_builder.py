from app.models.gemini import BuiltPrompt, JewelleryCategory
from app.prompts.tryon import (
    CATEGORY_PROMPTS,
    FINAL_CHECK,
    JEWELLERY_FIDELITY,
    PRESERVE_PERSON,
    READ_REFERENCE,
    ROLE,
    SCENE_RULES,
    TRYON_PROMPT_VERSION,
)

_SHARED_INTRO = "\n\n".join([ROLE, READ_REFERENCE, PRESERVE_PERSON, JEWELLERY_FIDELITY])
_SHARED_OUTRO = "\n\n".join([SCENE_RULES, FINAL_CHECK])


class PromptBuilder:
    def build_tryon(self, category: JewelleryCategory) -> BuiltPrompt:
        text = "\n\n".join(
            [_SHARED_INTRO, CATEGORY_PROMPTS[category].render(), _SHARED_OUTRO]
        )
        return BuiltPrompt(text=text, version=TRYON_PROMPT_VERSION)
