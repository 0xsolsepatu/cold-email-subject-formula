import os

ENTRY = (
    "Formula: [Name], saw [specific-trigger] \u2014 [similar-company] cut "
    "[costly-pain] by [measured-result] in [timeframe]?\n"
    "Example: Maya, saw Northwind hiring 12 SDRs \u2014 Loop cut ramp time "
    "by 31% in 6 weeks?"
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
