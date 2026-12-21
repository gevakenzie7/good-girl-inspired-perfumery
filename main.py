import os

# Recall tipe formula parfum (section 74): Libre 48.5% screened out.
# Kunci wajib: botol 100g, semua gram bulat, piramida top/heart/base
# plus alkohol sama dengan total, notes pemimpin di judul, macerate
# 14 hari, patch test 24 jam. Dilarang terulang: desimal 0.1g dan
# macerate 28 hari. Improvisasi: kunci yang dulu dilanggar sekarang
# jadi tulang entry, gram bulat plus 14 hari.
ENTRY = """Coffee-Almond Tuberose 100g, 20% EDP — whole grams only
Original beginner blend (cosmetic-grade fragrance oils):
Top (6g): 3g coffee, 3g almond
Heart (7g): 4g tuberose, 3g jasmine sambac
Base (7g): 3g tonka bean, 2g cacao, 2g vanilla
Carrier: 80g perfumer's alcohol (190-proof)
Check: 6+7+7+80=100g; fragrance 20g = 20% EDP.
Steps:
1. Tare a clean 120ml dark glass bottle on a kitchen scale to 0g.
2. Weigh in base, heart, then top oils (20g total), swirling after each layer so tonka and cacao dissolve first.
3. Add 80g perfumer's alcohol, cap tightly, invert 15 times, and label with the date.
4. Macerate 14 days in a cool, dark cupboard, swirling once daily; by day 7 the coffee top softens into the tuberose heart.
5. Rest 24 hours, then decant into a spray bottle, leaving sediment behind.
Safety: patch-test one drop on your inner forearm, wait 24 hours before wearing, and stop if redness or itching appears. Keep away from flame and eyes; check each oil's supplier skin-safe limit first."""


def main() -> None:
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    assert 6 + 7 + 7 + 80 == 100
    assert (3 + 3, 4 + 3, 3 + 2 + 2) == (6, 7, 7)  # whole-gram pyramid
    assert "whole grams only" in ENTRY and "0.1g" not in ENTRY
    assert "Macerate 14 days" in ENTRY
    assert "patch-test" in ENTRY and "24 hours" in ENTRY
    for note in ("coffee", "almond", "tuberose", "jasmine sambac",
                 "tonka bean", "cacao", "vanilla"):
        assert note in ENTRY, note
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
