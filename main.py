"""Two Hours Late, One Perfect Excuse — make.fun entry generator (stdlib only)."""
import os

ENTRY = "Sorry boss!! Just woke up two hours late — I snoozed my alarm in my dream. One shoe on, running out now; coffee's on me, dignity's gone."


def self_check(entry):
    """Assert the brief constraints for this entry."""
    assert 1 <= len(entry) <= 180
    assert 'two hours late' in entry
    assert 'boss' in entry and 'dream' in entry  # addressed to boss; fresh excuse, not a stock alarm line
    assert entry.lower().startswith('sorry')
    assert '\n' not in entry and entry.strip() == entry
    return True


def main():
    self_check(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    print(ENTRY)
    return path


if __name__ == "__main__":
    main()
