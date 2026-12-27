"""One Polite Rule for the Office Microwave (<=160 chars)."""
import os

ENTRY = (
    "Dear colleagues: fish is warmly welcome here once it arrives with a lid, "
    "a label, and written consent from the third floor: sincerely."
)


def main() -> None:
    # ultra-polite sign: lid/label/consent ledger + third-floor twist, punch last
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
