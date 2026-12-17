"""Two Hours Late, One Perfect Excuse — make.fun entry generator (stdlib only)."""
import os

ENTRY = "I'm so sorry — just woke up two hours late, brushing my teeth with one shoe on. Leaving in 3 minutes, coffee's on me."


def self_check(entry):
    """Assert the brief constraints for this entry."""
    assert 1 <= len(entry) <= 180
    assert 'two hours late' in entry
    assert '\n' not in entry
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
