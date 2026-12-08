"""One Packet, One Genius Upgrade — entry program.

Writes one vivid sentence (164 characters) naming the single best
real-world upgrade for a packet of instant noodles: mayu, black garlic
oil, the signature tonkotsu topping. Stdlib only; writes only to
/output/entry.txt, never to the repository itself.
"""

import os

# Tournament winner (see TOURNAMENT.md): mayu beat 13 rivals — crispy
# shallots, bonito flakes, scorched nori, ginger-chive oil — on freshness
# first (a trick most home cooks have never tried) and on chef respect
# (black garlic oil is the signature tonkotsu topping, not a garnish).

ENTRY = (
    "Char slivered garlic in oil until it turns black and smoky, "
    "then drizzle the inky mayu over the noodles so its bitter, "
    "nutty depth stains the broth restaurant-dark."
)


def main():
    # One sentence, 164 characters, verified with Python len() — inside
    # the 1-180 gate with room to spare; no trailing newline, so the
    # file holds exactly the sentence the judge reads.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
