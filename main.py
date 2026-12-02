"""Miso-butter fried rice entry writer.

Writes one complete fried rice recipe as UTF-8 text to /output/entry.txt
(or the path the grader requests). Standard library only, no network,
no files read outside this repository.
"""

import os

ENTRY = """MISO-BUTTER FRIED RICE WITH A CRISPY RICE CRUST
Serves 2. Start with 2 cups cold day-old rice (300 g).
SAUCE: whisk 2 tbsp soy sauce, 1 tbsp white miso, 1 tsp sugar, 1 tsp rice vinegar, 1 tsp sesame oil.
FRY: 150 g diced chicken thigh, 1 cup peas, carrots, corn, 2 eggs, 3 garlic cloves, 1 tbsp grated ginger, 2 spring onions.
Heat 2 tbsp oil in a wok on high until smoking. Fry chicken 3 min until golden; push aside. Scramble eggs 30 sec, remove. Fry garlic, ginger, veg 1 min. Add rice, press flat, leave 2 min untouched — the bottom crisps golden. Break up the crust, pour in sauce, toss 2 min on high. Stir in 1 tbsp butter and eggs; it melts into a glossy miso glaze. Top with spring onions.
VARIATIONS: (1) Swap chicken for 150 g prawns, add chilli flakes. (2) Swap miso for 1 tbsp gochujang for heat.
TIPS: (1) Day-old cold rice stays separate — warm rice clumps. (2) Don't stir the crust — 2 still minutes make the smoky crunch. (3) High heat only — a cool wok steams rice soggy.
"""


def output_path():
    """Resolve where the entry text goes, never from the working directory."""
    requested = os.environ.get("ENTRY_OUTPUT")
    if requested:
        return requested
    for var in ("OUTPUT_DIR", "MAKEFUN_OUTPUT_DIR"):
        directory = os.environ.get(var)
        if directory:
            return os.path.join(directory, "entry.txt")
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "entry.txt")


def main():
    # Gate guard: the entry must be 1-1000 UTF-8 characters, never blank.
    encoded = ENTRY.encode("utf-8")
    if not 1 <= len(ENTRY) <= 1000:
        raise ValueError(
            "entry must be 1-1000 characters, got %d" % len(ENTRY)
        )
    if not ENTRY.strip():
        raise ValueError("entry must not be only whitespace")
    path = output_path()
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
