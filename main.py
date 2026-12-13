"""Your Fridge Light Saw Everything at 3 A.M. — one line, fridge-light voice."""

from pathlib import Path

# Leftover: sister's tiramisu. Excuse: "just fixing the edges".
# Blamed at breakfast: the brother. Turn: he "fixed" the other half at two.
LINE = (
    "I saw you at 3 a.m. spooning your sister's tiramisu, "
    "whispering 'just fixing the edges' — blame your brother "
    "at breakfast; he fixed the other half at two."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    out_dir = Path("/output")
    if not out_dir.is_dir():
        out_dir = Path("output")
        out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
