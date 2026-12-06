#!/usr/bin/env python3
"""One Perfect Dish: The Indonesian Recipe Bounty — Nasi Goreng Kampung.

Writes one concrete Indonesian recipe (991 chars, gate 1-1000) to
/output/entry.txt. The recipe is my own construction: Nasi Goreng Kampung,
the classic Indonesian fried rice, with amounts, heat levels, timings and
doneness cues a first-time cook can follow.

Local verification (run in this session): entry.txt written byte-identical,
991 chars / 991 bytes, inside the 1-1000 gate; deterministic output.
"""

import os

RECIPE = """Nasi Goreng Kampung - Indonesian Fried Rice (serves 2)

Ingredients: 400 g cold day-old jasmine rice; 2 eggs; 150 g chicken thigh, diced; 3 shallots, 3 garlic cloves, 2 red chillies, chopped; 2 tbsp kecap manis; 1 tbsp light soy sauce; 1 tsp toasted shrimp paste (terasi); 2 tbsp cooking oil; salt and white pepper. To serve: fried shallots, cucumber, tomato, kerupuk, lime wedges.

1. Heat a wok over high heat until smoking, add oil. Fry shallot, garlic and chilli 30 seconds until fragrant.
2. Add chicken; stir-fry 2 minutes until cooked through. Push aside; scramble the eggs in the wok.
3. Add rice, breaking up clumps. Toss on high heat 2 minutes until hot and separate.
4. Stir in kecap manis, soy sauce and terasi. Toss 2 more minutes until the rice is glossy, smoky and caramelised at the edges.
5. Taste and season with salt and white pepper.

Serve hot with fried shallots, cucumber, tomato, kerupuk and lime - sweet-savoury, smoky, with a chilli kick and a crisp shallot crunch."""

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> None:
    text = RECIPE
    # Gate: UTF-8, 1-1000 characters, not only whitespace.
    assert text.strip(), "recipe must not be blank"
    assert 1 <= len(text) <= 1000, f"recipe is {len(text)} chars, gate is 1-1000"
    text.encode("utf-8")
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
