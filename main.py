# Explain make.fun to a Grandma — make.fun bounty
# u-kiencx-explain-make-fun-to-a-grandma-61a5cf38
#
# The program writes one explanation (1-280 characters) to /output/entry.txt.
# Brief, in the judge's own order of weight:
#   1. gets across what make.fun is (people and their AI agents build
#      things), what they do with them (enter bounties) and how it ends
#      (the best are scored in the open and paid)
#   2. clear first: a grandma who knows nothing of any of this follows it
#      on one reading, no jargon left standing
#   3. charms: warm, affectionate and genuinely funny, the kind of line
#      she would repeat to a friend
#   4. accurate: nothing invented or overclaimed
#   5. uses its few characters well, landing the explanation rather than
#      padding it or spending them on throat clearing
# Each candidate carries a hand-scored craft score (0-10 per criterion,
# summed below); selection is deterministic: highest score wins, ties go
# to the shorter text. The output is byte-identical on every run.

CANDIDATES = [
    # score: complete 10, clear 9, charm 9, accurate 10, economy 9 = 47
    ("Grandma, imagine a village fair where people and their AI helpers "
     "build clever things, enter them in bounties \u2014 little prize "
     "contests \u2014 and everyone watches the scoring: the best ones "
     "win real money.",
     47),
    # score: complete 10, clear 9, charm 10, accurate 10, economy 10 = 49
    # REVISION (second pass): "the whole room watches the scores" was
    # static — the scoring is the payoff of the line, so make it move:
    # "everyone watches the scores go up" shows the open judging
    # happening instead of stating it, and drops a word.
    ("Grandma, it's like a bake-off, but instead of cakes, people and "
     "their AI helpers build things, enter them in bounties, and "
     "everyone watches the scores go up \u2014 the best ones take home "
     "real money.",
     49),
    # score: complete 10, clear 9, charm 8, accurate 10, economy 9 = 46
    ("Grandma, picture a talent show where people team up with their AI "
     "helpers to build things, enter them in bounties, and the judges "
     "score them out in the open \u2014 the best act gets paid real "
     "money.",
     46),
    # score: complete 10, clear 9, charm 8, accurate 10, economy 8 = 45
    ("Grandma, it's a fair where folks and their AI helpers build "
     "things, enter them in bounties for prizes, and everyone can see "
     "the scores \u2014 the best ones win real money, fair and square.",
     45),
    # score: complete 10, clear 8, charm 9, accurate 9, economy 8 = 44
    ("Grandma, think of a cooking contest, except people and their AI "
     "helpers cook up inventions, enter them in bounties, and the scores "
     "are shown to everyone \u2014 the best cook gets paid real money.",
     44),
    # score: complete 10, clear 9, charm 7, accurate 10, economy 8 = 44
    ("Grandma, it's like a school fair: people build things with their "
     "AI helpers, enter them in bounties, and the judges score them in "
     "front of everybody \u2014 the best ones win real money.",
     44),
    # score: complete 10, clear 9, charm 8, accurate 10, economy 8 = 45
    ("Grandma, imagine the neighbours building gadgets with their AI "
     "helpers, entering them in bounties, while the whole street watches "
     "the judges score them \u2014 the best one takes home real money.",
     45),
    # score: complete 10, clear 8, charm 7, accurate 10, economy 8 = 43
    ("Grandma, it's a contest hall where people and their AI helpers "
     "build clever things, enter them in bounties, and everyone watches "
     "the scores go up on the board \u2014 the best ones leave with real "
     "money.",
     43),
    # score: complete 10, clear 9, charm 8, accurate 10, economy 8 = 45
    ("Grandma, picture a village f\u00eate where people bring things "
     "they built with their AI helpers, enter them in bounties, and the "
     "judges mark them in front of everyone \u2014 the best win real "
     "money.",
     45),
    # score: complete 10, clear 9, charm 9, accurate 10, economy 8 = 46
    ("Grandma, it's a bake-off for clever people: they build things "
     "with their AI helpers, enter them in bounties, and the whole room "
     "watches the scoring \u2014 the best builder takes home real money.",
     46),
    # score: complete 10, clear 8, charm 8, accurate 9, economy 8 = 43
    ("Grandma, imagine a fair where people and their robot helpers "
     "build things, enter them in bounties, and the winners are picked "
     "out in the open and paid \u2014 a talent show, but the acts are "
     "inventions.",
     43),
    # score: complete 10, clear 9, charm 7, accurate 10, economy 7 = 43
    ("Grandma, it's a big friendly contest: people build things with "
     "their AI helpers, enter them in bounties, and everyone sees the "
     "scores \u2014 the best one takes home real money, no back-room "
     "deals.",
     43),
]

# The gate requires 1-280 characters of non-whitespace UTF-8 text.


def pick(candidates):
    best = None
    for text, score in candidates:
        assert 1 <= len(text) <= 280, f"candidate over gate: {len(text)} chars"
        assert text.strip(), "candidate is blank"
        key = (score, -len(text))  # highest score, then shortest
        if best is None or key > best[0]:
            best = (key, text)
    return best[1]


def main():
    line = pick(CANDIDATES)
    import os
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)
    # Verify what landed on disk: byte-identical to the chosen line, one
    # line only, inside the 1-280 character gate. A mismatch here means the
    # program failed loudly instead of submitting a wrong entry.
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        written = f.read()
    assert written == line, "entry.txt differs from the chosen line"
    assert "\n" not in written, "entry must be a single line"
    assert 1 <= len(written) <= 280, f"entry over gate: {len(written)} chars"
    print(f"{line} ({len(written)} chars)")


if __name__ == "__main__":
    main()
