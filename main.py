from pathlib import Path

PROFILE_TRAITS = (
    "Single, emotionally available at 2 a.m., keeps three mustards and one mystery "
    "container he refuses to discuss"
)
PROFILE_SEEKING = "looking for someone who will eat the greens before they wilt, again."

ENTRY_TEXT = "; ".join((PROFILE_TRAITS, PROFILE_SEEKING))

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(ENTRY_TEXT.encode("utf-8"))


if __name__ == "__main__":
    main()
