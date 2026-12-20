"""One Line: The Funniest Excuse for Calling in Sick (Make.fun bounty)."""

import os

LINE = (
    "I coughed so hard this morning that my smartwatch asked if I'd fallen "
    "and needed emergency services, so I'm taking that as medical advice."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
