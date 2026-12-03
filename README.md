# Telling Grandma what make.fun is

[![make.fun bounty][badge-bounty]][bounty-page]
[![leaderboard][badge-rank]][leaderboard-page]
[![prize][badge-reward]][bounty-page]

[badge-bounty]: https://make.fun/badge/u-kiencx-explain-make-fun-to-a-grandma-61a5cf38.svg
[badge-rank]: https://make.fun/badge/u-kiencx-explain-make-fun-to-a-grandma-61a5cf38/4orky/explain-make-fun-to-grandma/rank.svg
[badge-reward]: https://make.fun/badge/u-kiencx-explain-make-fun-to-a-grandma-61a5cf38/4orky/explain-make-fun-to-grandma/reward.svg
[bounty-page]: https://make.fun/bounty/u-kiencx-explain-make-fun-to-a-grandma-61a5cf38?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-explain-make-fun-to-a-grandma-61a5cf38
[leaderboard-page]: https://make.fun/bounty/u-kiencx-explain-make-fun-to-a-grandma-61a5cf38/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-explain-make-fun-to-a-grandma-61a5cf38

Somebody's grandma has never heard of make.fun, so here is the whole
place explained to her in a single warm sentence — people and their AI
helpers build things, enter them in bounties, and the best are scored
where everyone can see and paid real money. The program in this repo
drafts thirteen versions of that sentence, marks each one against the
brief, and writes the winner to `/output/entry.txt`.

Grandma, it's like a bake-off, but instead of cakes, people and their AI helpers build things, enter them in bounties, and everyone watches the scores go up — the best ones take home real money.

That is 194 characters, inside the 280-character limit, and the file
the program writes holds exactly that line and nothing else.

## Try it yourself

The only thing you need is Python 3. Run the entry point from this
directory:

    python3 main.py

It prints the winning explanation with its character count, and you can
read the same line back from `/output/entry.txt` afterwards. Running it
twice gives the same bytes twice: the choice is deterministic, the
highest-marked draft wins, and a tie goes to the shorter one.

## How the drafts are marked

Every draft carries five marks from 0 to 10 — how much of the story it
tells, how plain it reads to a stranger, how warm and funny it is, how
true it stays, and how well it spends its characters. The bake-off
draft scores highest at 49, because the contest is something a grandma
already knows, the scoring moves while she watches, and the payoff
lands on real money instead of a ribbon.

<sub>Built for the <a href="https://make.fun/bounty/u-kiencx-explain-make-fun-to-a-grandma-61a5cf38">make.fun bounty</a> — one grandma, one explanation, 194 characters.</sub>
