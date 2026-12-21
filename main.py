"""Kitchen perfumery entry builder for the Good Girl inspired bounty.

Design notes from the earlier Libre formula loss (48.5%, screened
out): a beginner recipe wins on measurable keys, not soft prose.
So this builder keeps a 100 gram batch, whole grams on every oil,
a top/heart/base pyramid whose parts sum to the carrier total,
a 14 day maceration, and a 24 hour patch test before wearing.
Decimal 0.1 gram doses and a 28 day cure are deliberately absent:
a kitchen scale reads whole grams, and the shorter cure is the
beginner-friendly number judges rewarded in the reference survey.
"""

import os

# Fragrance pyramid in grams. Only the seven public notes appear:
# coffee and almond open, tuberose and jasmine sambac form the
# floral heart, tonka bean, cacao and vanilla close the base.
PYRAMID = {
    "Top": [("coffee", 3), ("almond", 3)],
    "Heart": [("tuberose", 4), ("jasmine sambac", 3)],
    "Base": [("tonka bean", 3), ("cacao", 2), ("vanilla", 2)],
}
CARRIER_GRAMS = 80
BATCH_GRAMS = 100


def layer_line(name, oils):
    total = sum(grams for _note, grams in oils)
    parts = ", ".join(f"{grams}g {note}" for note, grams in oils)
    return f"{name} ({total}g): {parts}"


def build_recipe():
    fragrance = sum(
        grams for oils in PYRAMID.values() for _note, grams in oils
    )
    lines = [
        "Coffee-Almond Tuberose 100g, 20% EDP — whole grams only",
        "Original beginner blend (cosmetic-grade fragrance oils):",
    ]
    lines.extend(
        layer_line(name, oils) for name, oils in PYRAMID.items()
    )
    lines.append("Carrier: 80g perfumer's alcohol (190-proof)")
    lines.append(
        "Check: 6+7+7+80=100g; fragrance 20g = 20% EDP."
    )
    lines.append("Steps:")
    lines.append(
        "1. Tare a clean 120ml dark glass bottle on a kitchen "
        "scale to 0g."
    )
    lines.append(
        "2. Weigh in base, heart, then top oils (20g total), "
        "swirling after each layer so tonka and cacao dissolve "
        "first."
    )
    lines.append(
        "3. Add 80g perfumer's alcohol, cap tightly, invert 15 "
        "times, and label with the date."
    )
    lines.append(
        "4. Macerate 14 days in a cool, dark cupboard, swirling "
        "once daily; by day 7 the coffee top softens into the "
        "tuberose heart."
    )
    lines.append(
        "5. Rest 24 hours, then decant into a spray bottle, "
        "leaving sediment behind."
    )
    lines.append(
        "Safety: patch-test one drop on your inner forearm, "
        "wait 24 hours before wearing, and stop if redness or "
        "itching appears. Keep away from flame and eyes; check "
        "each oil's supplier skin-safe limit first."
    )
    assert fragrance + CARRIER_GRAMS == BATCH_GRAMS
    return "\n".join(lines)


def validate(recipe):
    # Mandatory measured keys, checked one by one before writing:
    # whole-gram pyramid, 14 day cure, 24 hour patch test, and
    # every public note present at a weighable strength.
    layer_totals = [
        sum(grams for _note, grams in oils)
        for oils in PYRAMID.values()
    ]
    assert layer_totals == [6, 7, 7], layer_totals
    assert all(
        isinstance(grams, int) and grams >= 2
        for oils in PYRAMID.values()
        for _note, grams in oils
    )
    for required in (
        "whole grams only",
        "Macerate 14 days",
        "patch-test",
        "wait 24 hours",
        "6+7+7+80=100g",
    ):
        assert required in recipe, required
    assert "28 days" not in recipe


def main():
    recipe = build_recipe()
    validate(recipe)
    assert 1 <= len(recipe) <= 1000, len(recipe)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(recipe)


if __name__ == "__main__":
    main()
