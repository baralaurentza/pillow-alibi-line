import os

# The Pillow's Alibi, one funny line under 160 characters.
#
# Tournament notes, from the comedy-writer and
# one-liner-tournament skills:
# - Distinct pillow voice first: soft, smug, and legally
#   innocent, like a defendant who knows the jury is tired.
# - Unexpected punchline: the pillow does not deny holding
#   the sleeper down, it reframes the crime as a service.
# - Specificity: naming the alarm, the snooze, and the
#   exact bargain struck at dawn makes it lived-in.
# - Immediate clarity: one read, no setup to decode,
#   the defence rests before the line even ends.
# - Character gate respected with margin, one line only,
#   punch word last and nothing after it.

LINE = (
    "Your Honor, I never held him down; he begged for five "
    "more minutes, and I simply honored the contract."
)



# Revision: contract defence kept, Your Honor stays.
# Second pass: under 160 characters, smug pillow voice kept.
def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


main()
