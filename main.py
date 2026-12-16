"""Save the Oversalted Soup: 20-minute zero-waste rescue plan.

Strategy choice:
- Broth swap + dilution genuinely removes dissolved sodium ions and lowers
  concentration, leaving headroom in a full pot so it does not overflow.
  Removed broth is saved in a jar for future grains or beans (least waste).
- Parallel timing fits 20 minutes under stress: heat water while ladling broth,
  simmer unsalted bulk (frozen vegetables or rinsed beans) while boiling plain
  small pasta separately, then use taste checkpoints before and after an acid
  and fat finish to avoid overshooting.
- Avoids the raw-potato absorption myth and relies on real kitchen staples.
"""

import os
from pathlib import Path
import re

PLAN_TEXT = (
    "1. Boil 3 cups water (3 min). Meanwhile, ladle 3 cups salty broth into a jar "
    "to cook future grains.\n"
    "2. Stir in 2 cups boiling water and 2 cups frozen vegetables or rinsed canned "
    "beans; simmer 10 min while boiling 1 cup small pasta in unsalted water.\n"
    "3. Taste: if still salty, stir in 1/2 to 1 cup remaining hot water and simmer "
    "2 min.\n"
    "4. Off heat, stir in 1 tbsp lemon juice or vinegar and 1 tbsp butter or oil; "
    "taste again.\n"
    "5. Serve soup over the drained pasta.\n\n"
    "Why it works: Removing broth cuts total salt, water and bulk lower "
    "concentration, and acid, fat, and plain starch balance every bite."
)


def validate_plan(text: str) -> None:
    """Validate character count, word cap, numbered steps, and absence of links."""
    char_count = len(text)
    if not (1 <= char_count <= 780):
        raise ValueError(f"Plan length {char_count} is outside 1-780 characters.")

    word_count = len(text.split())
    if word_count > 120:
        raise ValueError(f"Plan word count {word_count} exceeds 120 words.")

    steps = re.findall(r"(?m)^\d+\.\s+\S", text)
    if len(steps) < 3:
        raise ValueError(f"Expected numbered steps, found {len(steps)}.")

    if "http" in text.lower():
        raise ValueError("Plan text must not contain http links.")


def main() -> None:
    """Validate and write the rescue plan to MAKEFUN_OUTPUT_DIR/entry.txt."""
    validate_plan(PLAN_TEXT)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(PLAN_TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
