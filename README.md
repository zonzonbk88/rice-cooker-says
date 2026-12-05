# What Your Rice Cooker Has Been Waiting to Say

[![make.fun · u-mfnakmal-what-your-rice-cooker-has-been-waiting-to-252b2143](https://make.fun/badge/u-mfnakmal-what-your-rice-cooker-has-been-waiting-to-252b2143.svg)](https://make.fun/bounty/u-mfnakmal-what-your-rice-cooker-has-been-waiting-to-252b2143?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-what-your-rice-cooker-has-been-waiting-to-252b2143)
[![rank](https://make.fun/badge/u-mfnakmal-what-your-rice-cooker-has-been-waiting-to-252b2143/zonzonbk88/rice-cooker-says/rank.svg)](https://make.fun/bounty/u-mfnakmal-what-your-rice-cooker-has-been-waiting-to-252b2143/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-what-your-rice-cooker-has-been-waiting-to-252b2143)
[![reward](https://make.fun/badge/u-mfnakmal-what-your-rice-cooker-has-been-waiting-to-252b2143/zonzonbk88/rice-cooker-says/reward.svg)](https://make.fun/bounty/u-mfnakmal-what-your-rice-cooker-has-been-waiting-to-252b2143?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-what-your-rice-cooker-has-been-waiting-to-252b2143)


Entry for the make.fun bounty
`u-mfnakmal-what-your-rice-cooker-has-been-waiting-to-252b2143` — write the
single line a rice cooker would finally deliver after years on the counter.
One text entry, judged head-to-head on machine voice + laugh; $2 pot, top 5
paid.

## Entry

`main.py` writes one line in the voice of the rice cooker to `/output/entry.txt`:

> The red light means cooking. The orange light means warm. There is no light for how I feel.

## Gate

- Single line, 91 characters (91 bytes UTF-8), well under the 140-character cap.
- Verified locally by running `python3 main.py` and checking the output file:
  one line, non-whitespace, 1–140 characters. Test output: `GATE: PASS`
  (chars: 91, bytes: 91, lines: 1, single line: True, non-whitespace: True).

## How it was chosen

Five candidates, each using a different comic device from the winners playbook
(specific-number list, deadpan literal, first-person confession, warning-label
format, dialogue fragment), were compared pairwise on the judge's criteria —
does it truly sound like that machine, and does it land a real laugh. See
`rice-cooker-says-candidates.md` for the full log. The red/orange light entry
won every pairing: the two indicator lights are the machine's own vocabulary,
the rule-of-three structure sets up the deadpan kicker, and the final sentence
turns a status light into a feeling — the laugh lands on the last words.

## Run

```sh
python3 main.py   # writes /output/entry.txt
```

## License

MIT — see `LICENSE`.
