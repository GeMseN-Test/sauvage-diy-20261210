"""Write the Sauvage-inspired DIY recipe to /output/entry.txt."""

import os

ENTRY = (
    "Sauvage-inspired (not the commercial formula), 10 ml at 15%: "
    "Make 100 drops of concentrate: 38 drops ambroxan 10% in "
    "perfumer's alcohol, 4 drops vanilla absolute 10%, 2 drops star "
    "anise oil, 6 drops Sichuan pepper oil, 18 drops lavender oil, "
    "32 drops Calabrian bergamot FCF oil. Add in that order, base to "
    "top, swirling 30 seconds between each: bright bergamot opens, "
    "peppered lavender with a whisper of anise forms the heart, "
    "ambroxan-vanilla leaves the dry, musky trail. Seal and rest the "
    "concentrate 7 days in the dark, shaking once daily. Stir 1.5 ml "
    "concentrate into 8.5 ml 96% perfumer's alcohol for 15% eau de "
    "parfum, rest 14 more days, chill-filter only if cloudy. Safety: "
    "patch-test inner elbow 24 hours; alcohol is flammable, so no "
    "flames, ventilate, wear gloves, keep from eyes, label date and "
    "ingredients, store upright, cool and dark, away from children."
)


def main() -> None:
    # Gate: 1 to 1000 characters of UTF-8 text.
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
