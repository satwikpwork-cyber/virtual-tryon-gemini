import type { JewelleryCategory } from "./api/types";

export type BodyPart = "face" | "hand";

export const BODY_PART_BY_CATEGORY: Record<JewelleryCategory, BodyPart> = {
  necklace: "face",
  earrings: "face",
  nose_pin: "face",
  maang_tikka: "face",
  ring: "hand",
  bracelet: "hand",
  bangles: "hand",
  watch: "hand",
};

export const CATEGORY_LABELS: Record<JewelleryCategory, string> = {
  necklace: "Necklace",
  earrings: "Earrings",
  nose_pin: "Nose pin / nose ring",
  maang_tikka: "Maang tikka",
  ring: "Ring",
  bracelet: "Bracelet",
  bangles: "Bangles",
  watch: "Watch",
};
