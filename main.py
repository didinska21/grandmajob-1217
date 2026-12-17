"""Explain your job to Grandma in one line: the cloud engineer."""

from pathlib import Path

# No servers, no jargon: just cupboards Grandma can picture,
# even if she cannot see them.
FIRST_HALF = (
    "Grandma, I'm a cloud engineer: I rent out invisible cupboards "
)
SECOND_HALF = (
    "where strangers keep photos of their grandchildren."
)


def explanation() -> str:
    """Return the single-sentence explanation."""
    return FIRST_HALF + SECOND_HALF


def main() -> None:
    """Write the line to /output/entry.txt, with no trailing newline."""
    entry = Path("/output/entry.txt")
    entry.parent.mkdir(parents=True, exist_ok=True)
    entry.write_text(explanation(), encoding="utf-8")


if __name__ == "__main__":
    main()
