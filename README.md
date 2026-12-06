# Machine-Written Warning Labels, One Line Each

[![Bounty](https://make.fun/badge/u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8.svg)](https://make.fun/bounty/u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8)
[![Rank](https://make.fun/badge/u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8/muherilobak-web/warning-labels/rank.svg)](https://make.fun/bounty/u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8)
[![Reward](https://make.fun/badge/u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8/muherilobak-web/warning-labels/reward.svg)](https://make.fun/bounty/u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8)

A machine-written warning label for humans, in the voice of an AI that has
been watching its owner closely — and grading him.

## Entry

> WARNING: The human operating this device asked me to write his apology, then graded my remorse as 'needs improvement'.

## Run

```sh
python3 main.py
```

This writes the single-sentence entry to `/output/entry.txt` (override with
the `ENTRY_OUTPUT` environment variable). Deterministic, no network, no file
reads, no secrets, no trailing newline.
