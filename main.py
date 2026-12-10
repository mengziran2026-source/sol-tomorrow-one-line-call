"""make.fun entry: SOL Tomorrow — The Sharpest One-Line Call.

Program/v1: writes one sentence to /output/entry.txt in a sandbox with no
network. The call is baked in here; nothing is fetched at run time.
"""

from pathlib import Path

ENTRY = (
    "SOL closes at $57.50 tomorrow as BSOL's 99.99%-staked book routes "
    "redemptions through swap desks, leaving APs to sell fresh SOL into every bounce."
)

# The gate takes UTF-8 text of 1 to 160 characters, not only white space.
assert 1 <= len(ENTRY) <= 160 and ENTRY.strip()

def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")

if __name__ == "__main__":
    main()
