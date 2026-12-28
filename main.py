"""One-line recipe for the perfect bowl of ramen (make.fun entry).

Writes a single sentence (199 characters) to entry.txt in the output
directory: broth built from ginger, garlic, and chili in chicken stock,
quantified seasoning, noodle timing, toppings, and a memorable close.
Chosen from 48 variants by pairwise tournament (see ramen-variants.md
in the working notes); avoids the earlier tare premise entirely.
"""

import os

LINE = (
    "Simmer ginger, garlic, and chili in 3 cups chicken stock, "
    "add 2 tbsp soy sauce and 1 tsp sesame oil, cook noodles 2 minutes, "
    "top with a 6½-min jammy egg, scallions, and chili crisp, "
    "and slurp loudly."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
