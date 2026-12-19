"""Command line: python -m stayout <command> ... (commands arrive from Step 1)."""

from stayout import __version__


def main() -> None:
    print(f"STAY OUT {__version__}. No commands yet; see PLAN.md.")


if __name__ == "__main__":
    main()
