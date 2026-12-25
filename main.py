"""One-line ramen recipe (199 characters, one sentence)."""

from pathlib import Path

LINE = (
    "Warm bowl with tare (2 tbsp soy, 1 tsp mirin, chili-sesame oil), add 400ml "
    "chicken broth simmered 10 min with garlic, ginger, mushroom stems, fresh "
    "noodles boiled 90 sec, 6½-min egg, scallions, nori."
)


def main() -> None:
    try:
        Path("/output/entry.txt").write_text(LINE + "\n", encoding="utf-8")
    except OSError:
        Path(__file__).with_name("entry.txt").write_text(
            LINE + "\n", encoding="utf-8"
        )
    print(LINE)


if __name__ == "__main__":
    main()
