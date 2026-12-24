import os

ENTRY = "I dropped your call mid-sentence so you'd finally notice the phone hotspot you've been seeing behind my back."


def main() -> None:
    """Write the one-line entry (max 160 chars) to ENTRY_OUTPUT."""
    assert len(ENTRY) <= 160
    assert "\n" not in ENTRY and "\r" not in ENTRY
    output_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    directory = os.path.dirname(output_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    os.chmod(output_path, 0o644)


if __name__ == "__main__":
    main()
