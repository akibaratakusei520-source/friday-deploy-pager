"""Write the Friday-deploy one-liner to /output/entry.txt."""

import os

# The weekend gets an uninvited guest, and it is production,
# arriving right on schedule because nobody paged it earlier.
# Drafting notes: pager jokes are familiar, so the frame is
# hospitality instead — the deployer as a host who invited chaos
# over. "Surprise guest" sets up a person, the colon delivers
# production, and the final word gives it a voice nobody wants
# at the table. Short enough to land before the cap matters.
LINE = (
    "I deployed on Friday so my weekend could have a surprise guest: "
    "production, screaming."
)



def main() -> None:
    assert 1 <= len(LINE) <= 140 and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
