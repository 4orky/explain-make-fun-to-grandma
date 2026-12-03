#!/usr/bin/env python3
"""Explain make.fun to a Grandma — a make.fun bounty entry.

Contest: u-kiencx-explain-make-fun-to-a-grandma-61a5cf38
Bounty page: https://make.fun/bounty/u-kiencx-explain-make-fun-to-a-grandma-61a5cf38

The brief asks for one short explanation (1-280 characters) of make.fun,
written for a grandma who has never heard of any of it. It has to land,
in the brief's own order of weight:
  * what make.fun is — people and their AI helpers build things;
  * what they do with them — they enter them in bounties;
  * how it ends — the best are scored out in the open and paid.
The tone is warm, affectionate and genuinely funny: a line she would
repeat to a friend over tea. Nothing is invented, nothing is
overclaimed, and no jargon is left standing for a reader who knows
none of this.

How the entry is picked: thirteen hand-written drafts are each marked
against the brief on five criteria — completeness, clarity, charm,
accuracy and economy of characters — each 0-10. The program adds the
five marks, the highest total wins, and a tie goes to the shorter
draft. The winning draft is written to /output/entry.txt with no
trailing newline, then read back and checked, so the file on disk is
always byte-identical to the chosen draft on every run.
"""

from pathlib import Path
import sys

ENTRY_PATH = Path("/output/entry.txt")
CHAR_LIMIT = 280

# The five marks per draft, in the brief's order: how much of the story
# it tells, how plain it reads to a stranger, how warm and funny it is,
# how true it stays, and how well it spends its few characters.
CRITERIA = ("complete", "clear", "charming", "accurate", "economical")


def draft(text, complete, clear, charming, accurate, economical):
    """Bundle one hand-written draft with its five brief marks."""
    marks = {
        "complete": complete,
        "clear": clear,
        "charming": charming,
        "accurate": accurate,
        "economical": economical,
    }
    return {"text": text, "marks": marks, "total": sum(marks.values())}


DRAFTS = [
    # Knitting circle. Marks 10/9/8/10/8 = 45. Warm, but the contest
    # half of the line has to pause and explain itself.
    draft(
        "Grandma, picture a knitting circle where people and their "
        "clever computer helpers make things, enter them in bounties "
        "\u2014 little prize contests \u2014 and everyone watches the "
        "scores: the best ones win real money.",
        10, 9, 8, 10, 8,
    ),
    # Bake-off. Marks 10/9/10/10/10 = 49. The strongest draft: the
    # contest is a thing she already knows, the scoring moves while she
    # watches, and the payoff lands on real money, not a ribbon.
    draft(
        "Grandma, it's like a bake-off, but instead of cakes, people and "
        "their AI helpers build things, enter them in bounties, and "
        "everyone watches the scores go up \u2014 the best ones take home "
        "real money.",
        10, 9, 10, 10, 10,
    ),
    # Garden show. Marks 10/9/8/10/8 = 45. Lovely image, but "grow
    # inventions" asks her to do a little extra work.
    draft(
        "Grandma, it's like the village garden show, only people grow "
        "inventions with their AI helpers, enter them in bounties, and "
        "the judges score them where everyone can see \u2014 the best "
        "gardener takes home real money.",
        10, 9, 8, 10, 8,
    ),
    # Raffle. Marks 10/8/8/10/8 = 44. Clear, but a raffle is luck and
    # this is judged, so the metaphor fights the brief a little.
    draft(
        "Grandma, think of a raffle where, instead of tickets, people "
        "and their AI helpers build things, enter them in bounties, and "
        "the scores are read out in front of everyone \u2014 the best "
        "one wins real money.",
        10, 8, 8, 10, 8,
    ),
    # Recipe swap. Marks 10/8/9/9/8 = 44. Friendly, but "recipes are
    # things" is a wobble, and the ending softens the payoff.
    draft(
        "Grandma, it's a recipe swap, except the recipes are things "
        "people built with their AI helpers: they enter them in "
        "bounties, the scores are shown to all, and the best cook gets "
        "paid real money.",
        10, 8, 9, 9, 8,
    ),
    # Market stall. Marks 10/9/8/10/8 = 45. The square watching the
    # judging is vivid; the stall image carries the prize less well.
    draft(
        "Grandma, imagine a market where people set out things they "
        "built with their AI helpers, enter them in bounties, and the "
        "whole square watches the judging \u2014 the best stall takes "
        "home real money.",
        10, 9, 8, 10, 8,
    ),
    # Choir contest. Marks 10/9/9/9/8 = 45. Musical, and the second
    # pass drops "sung out loud" for scores called out for everyone
    # to hear — the judging stays audible without straining the image.
    draft(
        "Grandma, it's like a choir contest, but the singers are "
        "inventions people built with their AI helpers: they enter "
        "bounties, the scores are called out for everyone to hear, and "
        "the best voice wins real money.",
        10, 9, 9, 9, 8,
    ),
    # Quilting bee. Marks 10/9/8/10/8 = 45. Cosy and true, though the
    # quilt itself never quite becomes the invention.
    draft(
        "Grandma, picture a quilting bee where folks stitch up "
        "inventions with their AI helpers, enter them in bounties, and "
        "everyone watches the judges mark them \u2014 the best quilt "
        "wins real money.",
        10, 9, 8, 10, 8,
    ),
    # Fishing derby. Marks 10/8/8/9/8 = 43. Fun, but "catching"
    # inventions bends the truth further than the brief allows.
    draft(
        "Grandma, it's a fishing derby, only people catch inventions "
        "with their AI helpers, enter them in bounties, and the "
        "weigh-in happens in front of everybody \u2014 the biggest "
        "catch takes home real money.",
        10, 8, 8, 9, 8,
    ),
    # Harvest festival. Marks 10/9/8/10/8 = 45. Clear and warm; the
    # ending states the payoff instead of letting it land.
    draft(
        "Grandma, think of harvest festival, where people bring things "
        "they built with their AI helpers, enter them in bounties, and "
        "the prizes are handed out where everyone can see \u2014 the "
        "best wins real money.",
        10, 9, 8, 10, 8,
    ),
    # Puppet show. Marks 10/8/8/10/8 = 44. Playful, but a puppet show
    # is watched, not judged, so the scoring feels bolted on.
    draft(
        "Grandma, it's like a puppet show, except the puppets are things "
        "people built with their AI helpers: they enter them in "
        "bounties, the crowd scores them in the open, and the best act "
        "gets paid real money.",
        10, 8, 8, 10, 8,
    ),
    # Noticeboard. Marks 10/9/8/10/8 = 45. "Scores climb" is a nice
    # moving picture; the board itself is a quieter image than a fair.
    draft(
        "Grandma, imagine the village noticeboard came alive: people pin "
        "up things they built with their AI helpers, enter them in "
        "bounties, and everyone watches the scores climb \u2014 the best "
        "one wins real money.",
        10, 9, 8, 10, 8,
    ),
    # School play. Marks 10/8/8/9/8 = 43. The props-as-inventions turn
    # is clever, but the applause metaphor muddies the open scoring.
    draft(
        "Grandma, it's a school play where people and their AI helpers "
        "build the props \u2014 real inventions \u2014 enter them in "
        "bounties, and the applause is scored in the open: the best "
        "gets paid real money.",
        10, 8, 8, 9, 8,
    )]


def rank_drafts(drafts):
    """Highest total first; a tie goes to the shorter draft."""
    return sorted(drafts, key=lambda item: (item["total"], -len(item["text"])), reverse=True)


def choose(drafts):
    """Return the text of the draft that wins the brief's marks."""
    return rank_drafts(drafts)[0]["text"]


def check_entry(text):
    """Gate one draft the way the bounty does: 1-280 characters."""
    if not text or not text.strip():
        raise SystemExit("refusing to write a blank entry")
    if len(text) > CHAR_LIMIT:
        raise SystemExit(
            f"entry is {len(text)} characters, over the {CHAR_LIMIT} limit"
        )
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")


def emit(text):
    """Write the entry, read it back, and prove the disk copy matches."""
    ENTRY_PATH.parent.mkdir(parents=True, exist_ok=True)
    ENTRY_PATH.write_text(text, encoding="utf-8")
    landed = ENTRY_PATH.read_text(encoding="utf-8")
    if landed != text:
        raise SystemExit("entry.txt on disk differs from the chosen draft")
    return landed


def run():
    for item in DRAFTS:
        check_entry(item["text"])
    winner = choose(DRAFTS)
    emit(winner)
    print(f"{winner} ({len(winner)} characters)")
    return 0


if __name__ == "__main__": sys.exit(run())
