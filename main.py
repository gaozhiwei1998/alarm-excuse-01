"""Entry for make.fun: The Excuse Your Alarm Clock Gave.

Writes the alarm's excuse to /output/entry.txt (gate: 200).

Why this line: the alarm clock is not apologising, it is filing a
grievance. It did its job at seven; the human looked it in the
digits — the clock's version of eye contact — and promoted the
snooze button over it. Management is the perfect insult from a
device that has been demoted. The voice is indignant, specific,
and entirely the clock's own, as the brief demands.
"""
import os

LINE = "I did wake you at seven. You looked me in the digits, said 'five more minutes,' and promoted the snooze button to management."
# Gate from the competition rules: entry.txt, 1-200 characters.
GATE = 200


def write_entry(line, out_dir):
    """Validate and write the clock's testimony."""
    text = line.strip()
    if not text:
        raise ValueError("line is empty")
    if len(text) > GATE:
        raise ValueError("line is over the 200-character gate")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as stream:
        stream.write(text)
    return path


def main():
    write_entry(LINE, os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


if __name__ == "__main__":
    main()
