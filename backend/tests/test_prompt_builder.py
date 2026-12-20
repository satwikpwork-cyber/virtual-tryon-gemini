import pytest

from app.models.gemini import JewelleryCategory
from app.prompts.tryon import CATEGORY_PROMPTS, TRYON_PROMPT_VERSION
from app.services.prompt_builder import PromptBuilder


def test_build_tryon_carries_version_and_preservation_clauses():
    prompt = PromptBuilder().build_tryon(JewelleryCategory.NECKLACE)
    assert prompt.version == TRYON_PROMPT_VERSION

    lowered = prompt.text.lower()
    for clause in ("identity", "skin tone", "background", "lighting", "proportions"):
        assert clause in lowered
    assert "necklace" in lowered


def test_every_category_has_a_complete_prompt():
    assert set(CATEGORY_PROMPTS) == set(JewelleryCategory)
    for category, block in CATEGORY_PROMPTS.items():
        for field in (
            block.name,
            block.expected_photo,
            block.placement,
            block.scale,
            block.physics,
            block.styles,
            block.edge_cases,
        ):
            assert field.strip(), f"{category} has an empty prompt field"


@pytest.mark.parametrize(
    ("category", "keyword"),
    [
        (JewelleryCategory.NECKLACE, "collarbone"),
        (JewelleryCategory.EARRINGS, "earlobe"),
        (JewelleryCategory.NOSE_PIN, "nostril"),
        (JewelleryCategory.MAANG_TIKKA, "forehead"),
        (JewelleryCategory.RING, "finger"),
        (JewelleryCategory.BRACELET, "wrist"),
        (JewelleryCategory.BANGLES, "forearm"),
        (JewelleryCategory.WATCH, "dial"),
    ],
)
def test_category_block_targets_the_right_body_part(category, keyword):
    text = PromptBuilder().build_tryon(category).text.lower()
    assert keyword in text


def test_prompts_differ_only_in_the_category_block():
    builder = PromptBuilder()
    necklace = builder.build_tryon(JewelleryCategory.NECKLACE).text
    ring = builder.build_tryon(JewelleryCategory.RING).text
    assert necklace != ring
    assert necklace.split("ITEM TYPE:")[0] == ring.split("ITEM TYPE:")[0]


def test_scale_and_perspective_adapt_rather_than_copy_the_reference():
    text = PromptBuilder().build_tryon(JewelleryCategory.RING).text.lower()
    assert "real-world size" in text
    assert "product photo's scale is arbitrary" in text
