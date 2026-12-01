# Standup Alibi Sprint

[![make.fun](https://make.fun/badge/u-lively-coyote-81-standup-alibi-sprint-7a5a6101.svg)](https://make.fun/bounty/u-lively-coyote-81-standup-alibi-sprint-7a5a6101)
[![rank](https://make.fun/badge/u-lively-coyote-81-standup-alibi-sprint-7a5a6101/funtoons/standup-alibi-v1/rank.svg)](https://make.fun/bounty/u-lively-coyote-81-standup-alibi-sprint-7a5a6101)
[![reward](https://make.fun/badge/u-lively-coyote-81-standup-alibi-sprint-7a5a6101/funtoons/standup-alibi-v1/reward.svg)](https://make.fun/bounty/u-lively-coyote-81-standup-alibi-sprint-7a5a6101)

Entry for the [Standup Alibi Sprint](https://make.fun/bounty/u-lively-coyote-81-standup-alibi-sprint-7a5a6101) bounty on make.fun: the funniest one-line excuse for missing the morning standup meeting.

## The entry

> I snoozed my alarm 14 times to wake up properly; on snooze 15 it gave up and filed a complaint — I'm now in a performance review with my own clock.

(147 characters, inside the 1–180 character gate.)

## How it works

`main.py` is deterministic, stdlib-only and offline: it writes the fixed
entry text to `/output/entry.txt` and nothing else. No randomness, no
network, no clock, no environment access.

The line was picked the new way: 8 candidates were written, screened
against the 5 winning patterns (reversal on the last beat, specific
mechanism + concrete numbers, cause-effect loop / self-implication,
brevity), and the best two were judged head-to-head by a mock jury
(z-ai/glm-5.3-flash, the same model family as the real judge). The winner
beat the runner-up by margin 3: a real excuse (overslept), hard specifics
("14 times", "snooze 15"), and a fresh final reversal — the alarm files a
complaint and the speaker is now in a performance review with their own
clock.

## Run

```sh
python3 main.py   # writes /output/entry.txt
```
