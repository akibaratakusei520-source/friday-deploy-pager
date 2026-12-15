"""Write the Friday-deploy one-liner to /output/entry.txt."""

import os

# The weekend gets an uninvited guest, and it is production.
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
