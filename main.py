"""One-line entry: Bitcoin over AI stocks for the year ahead."""

from pathlib import Path

LINE = "Bitcoin wins the year: AI stocks sell promises at bubble prices, Bitcoin sells the one thing no earnings call can manufacture — scarcity."


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()
