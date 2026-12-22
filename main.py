# SPDX-License-Identifier: MIT
import os

# Golden One-Ninety Decigram: 190g, 34.2g fragrance + 155.8g alcohol.
# Vanilla heaviest 5.7g, bergamot smallest 0.4g. Checkpoints 13.3/28.0/34.2.
RECIPE = (
    "Golden One-Ninety Decigram, a J'adore-inspired perfume for "
    "one 190g bottle, cosmetic-grade oils only, never food "
    "extracts. Weigh on a 0.1g scale into 155.8g perfumer's "
    "alcohol, base first: vanilla 5.7g, musk 3.8g, cedar 2.3g, "
    "blackberry 1.5g; scale checkpoint 13.3g, reweigh if it "
    "misses. Heart next: jasmine 4.1g, rose 3.4g, "
    "lily-of-the-valley 2.0g, tuberose 1.4g, freesia 1.2g, plum "
    "1.1g, orchid 0.9g, violet 0.6g; checkpoint 28.0g. Top last: "
    "pear 1.7g, magnolia 1.3g, melon 1.2g, peach 1.1g, mandarin "
    "0.5g, bergamot 0.4g, smallest because it shouts; checkpoint "
    "34.2g fragrance. If any supplier IFRA limit is lower, cut "
    "that note to the limit and top up with alcohol. Cap, shake "
    "daily the first week, cure cool and dark 28 days; paper-test "
    "day 7 and 21, pear first, jasmine-rose heart, vanilla-musk "
    "trail. Patch test one spray on your inner forearm, wait 24 "
    "hours, wash off if it itches."
)


def main():
    # Gate: UTF-8 text of 1 to 900 characters, not only white space.
    assert 1 <= len(RECIPE) <= 900
    assert RECIPE.strip() == RECIPE
    for note in ("pear", "melon", "magnolia", "peach", "mandarin",
                 "bergamot", "jasmine", "lily-of-the-valley", "tuberose",
                 "freesia", "rose", "orchid", "plum", "violet", "musk",
                 "vanilla", "cedar", "blackberry"):
        assert note in RECIPE, note
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
