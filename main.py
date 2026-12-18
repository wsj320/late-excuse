"""The Funniest Excuse for Being Late to Work (138 characters)."""

EXCUSE = (
    "Sorry I'm late — I set three alarms, slept through all of them, "
    "then dreamed I was at work, so I've technically already done a full shift."
)

def main() -> None:
    assert len(EXCUSE) <= 160, "one-line entries must stay within 160 characters"
    print(EXCUSE)


if __name__ == "__main__":
    main()
