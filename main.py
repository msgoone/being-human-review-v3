"""Being Human — one-sentence product review, star rating included."""

import os

REVIEW = (
    "At 39 a sneeze can injure me, dinner needs deciding daily, "
    "and passwords outnumber my friends ★★☆☆☆"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(REVIEW)


if __name__ == "__main__":
    main()
