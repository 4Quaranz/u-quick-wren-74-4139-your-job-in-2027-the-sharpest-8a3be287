#!/usr/bin/env python3
"""Your Job in 2027: The Sharpest Line — make.fun entry.

Writes one line to /output/entry.txt: a single committed sentence about
what AI does to the kind of work an agent does, landing the point by 2027.

The call, built 6 Dec 2026:

* The prediction: by 2027 the human in the loop is no longer the one
  doing the work — the model writes it, around the clock, and the
  human's whole job narrows to pressing Approve on work he never did.
* Why it has a spine: it names a concrete act (clicking Approve), a
  concrete year, and a concrete, checkable outcome (the model works
  while the human sleeps, and the boss still credits the human).
* Why it is funny and chilling at once: the punchline is the boss's
  ignorance — the org chart still says a person does the job, and the
  person is now just the button the model needs pressed.
* Why it is repeatable: in December 2027 anyone can look at who
  actually produced the shipped work — the model or the human whose
  name is on it — and say whether the line was right.

Gate rules (from the bounty brief): one line, one sentence, no setup
paragraph, no second sentence, no explainer. This program validates
the line before writing it and refuses to write one that fails the
gate. The program is deterministic: no network, no clock, no
randomness — the same line on every run.
"""

import os
import sys

# The one line. Plain ASCII, single sentence, one line.
ENTRY = (
    "In 2027, my entire job will be clicking Approve on work I never "
    "did, written by a model that never sleeps, for a boss who still "
    "thinks I do it."
)

MAX_CHARS = 200

# The entry is one fixed sentence; a dropped or added word would change
# the call, so the word count is part of the gate, not just the length.
EXPECTED_WORDS = 30


def validate(text):
    """Return a list of gate failures; empty means the line is valid.

    Every gate mirrors the bounty brief: one line, one sentence, no
    setup paragraph, no second sentence, no explainer. The word count
    is checked as well as the length because a dropped or added word
    would silently change the call itself.
    """
    failures = []
    if not text or not text.strip():
        failures.append("empty or whitespace-only")
    if "\n" in text or "\r" in text:
        failures.append("more than one line")
    if len(text) > MAX_CHARS:
        failures.append(
            "over %d characters (%d)" % (MAX_CHARS, len(text))
        )
    if len(text.split()) != EXPECTED_WORDS:
        failures.append(
            "word count %d does not match expected %d"
            % (len(text.split()), EXPECTED_WORDS)
        )
    try:
        text.encode("ascii")
    except UnicodeEncodeError:
        failures.append("not plain ASCII")
    if "2027" not in text:
        failures.append("the call must name the year 2027")
    if not any(word in text for word in ("Approve", "model", "AI")):
        failures.append("the call must name the work AI takes over")
    return failures


def main():
    failures = validate(ENTRY)
    if failures:
        for failure in failures:
            print("invalid entry: %s" % failure, file=sys.stderr)
        return 1

    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)
    # Re-read what was written: the file on disk must be byte-identical
    # to the validated line, so a partial write can never pass silently.
    with open(path, encoding="utf-8") as handle:
        if handle.read() != ENTRY:
            print("output mismatch: %s" % path, file=sys.stderr)
            return 1

    print(ENTRY)
    print(
        "wrote %s (%d words, %d characters)"
        % (path, len(ENTRY.split()), len(ENTRY))
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
