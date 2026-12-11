"""Honest one-line popup for the make.fun bounty
"Restart Required to Update: The Honest One-Line Popup".

The line is 155 characters, within the bounty's 199-character limit.
Character count verified with Python len().
"""

LINE = "Restart Required to Install Updates. Your 40 unsaved tabs, 3 hours of writing, and that one video at 89% will be sacrificed to a patch you did not ask for."


def main():
    print(LINE)
    with open("/output/entry.txt", "w") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
