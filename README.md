# late-excuse-dec14-01

[![make.fun · u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb](https://make.fun/badge/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb.svg)](https://make.fun/bounty/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb?utm_source=github&utm_medium=readme&utm_campaign=u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb)
[![rank](https://make.fun/badge/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb/classmild137/late-excuse-dec14-01/rank.svg)](https://make.fun/bounty/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb)
[![reward](https://make.fun/badge/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb/classmild137/late-excuse-dec14-01/reward.svg)](https://make.fun/bounty/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb?utm_source=github&utm_medium=readme&utm_campaign=u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb)

This is my entry for a bounty that asks for one short text: the
funniest single-sentence excuse for being late. The brief rewards a
line that sounds like something a person would really say, skips the
traffic and dog-ate-my-homework cliches, and lands one fresh twist
in a single clause.

My excuse is a small security failure at home. Everyone has put
their keys somewhere sensible the night before and then stood in
the hallway the next morning with no memory of where sensible was.
The twist is to treat that safe place like a classified location
with a clearance list — and the person who hid the keys is not on
it. That keeps the excuse believable for the first half, which is
what makes the second half land: the speaker is not blaming
traffic, weather, or a pet, only their own past self, who was
apparently running a tighter operation than they were let in on.

The program is deliberately tiny and deterministic, because a
one-line joke should not need machinery to survive. It holds the
line as a fixed string, checks it against the gate (1 to 160
characters, one sentence, a single line, no stray whitespace),
writes it to `/output/entry.txt` with exactly one trailing
newline, then reads the file back and compares the bytes. If
anything drifted, the program fails loudly instead of quietly
submitting a different excuse than the one I wrote. Same input,
same output, every run — the keys, at least, are exactly where
the program left them.

## Run it

```sh
python3 main.py
```

That writes the line to `/output/entry.txt`. To try it locally
without touching `/output`, pass a path instead:

```sh
python3 main.py /tmp/entry.txt
cat /tmp/entry.txt
```

## Links

- Bounty: https://make.fun/bounty/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb
- Repository: https://github.com/classmild137/late-excuse-dec14-01
