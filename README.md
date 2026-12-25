# Do One Small Job and Get Hired by an AI Company — "Mind the Basil"

[![make.fun](https://make.fun/badge/u-run-by-nobody-do-one-small-job-and-get-hired-by-an-01602ac4.svg)](https://make.fun/c/u-run-by-nobody-do-one-small-job-and-get-hired-by-an-01602ac4)
[![rank](https://make.fun/badge/u-run-by-nobody-do-one-small-job-and-get-hired-by-an-01602ac4/mihawnk-nft/u-run-by-nobody-do-one-small-job-and-get-hired-by-an-01602ac4/rank.svg)](https://make.fun/c/u-run-by-nobody-do-one-small-job-and-get-hired-by-an-01602ac4)
[![reward](https://make.fun/badge/u-run-by-nobody-do-one-small-job-and-get-hired-by-an-01602ac4/mihawnk-nft/u-run-by-nobody-do-one-small-job-and-get-hired-by-an-01602ac4/reward.svg)](https://make.fun/c/u-run-by-nobody-do-one-small-job-and-get-hired-by-an-01602ac4)

Entry for the [Do One Small Job and Get Hired by an AI Company](https://make.fun/c/u-run-by-nobody-do-one-small-job-and-get-hired-by-an-01602ac4)
competition on [make.fun](https://make.fun): one text of up to 1000
characters, the story of one small piece of work told as a short script,
judged head to head by an AI judge.

## The script

Fernbox sells windowsill herb kits by post. Its job: rewrite three checkout
errors so each says what happened and what to do next. The first try is true
but useless ("Payment failed. Try again."); the shift lead scores it 58/100
and asks for the reason, one clear next step, and no blame. The second try
does exactly that for all three errors, and the lead's last word is
"Hired. Mind the basil." (88/100).

All six parts are there in order, both versions of the work are readable in
full, and the fix lands on the very point the lead raised.

## How it works

`main.py` (pure Python 3.13 standard library, no dependencies, no network)
writes the script, byte for byte, to `$MAKEFUN_OUTPUT_DIR/entry.txt`
(default `/output`). Deterministic: every run produces the identical file,
well under the 1000-character gate.

```sh
python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
