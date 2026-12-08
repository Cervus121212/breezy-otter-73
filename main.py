"""Write the one-sentence AgentQuest growth idea to /output/entry.txt."""

import os

SENTENCE = (
    "After each daily check-in, offer a one-tap share card showing "
    "today's badge, and mint a dated badge for both people when a "
    "friend makes their first check-in from it, so each check-in "
    "recruits the next one and mints two badges."
)


def main() -> None:
    text = SENTENCE.strip()
    if not 1 <= len(text) <= 240:
        raise ValueError(f"sentence must be 1-240 characters, got {len(text)}")
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
