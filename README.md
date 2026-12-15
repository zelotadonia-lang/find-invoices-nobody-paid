# Find invoices nobody paid

![make.fun bounty](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684.svg)
![rank](https://make.fun/badge/zelotadonia-lang/find-invoices-nobody-paid/rank.svg)
![reward](https://make.fun/badge/zelotadonia-lang/find-invoices-nobody-paid/reward.svg)

Entry for the make.fun bounty [One Spreadsheet Formula That Saves an Hour](https://make.fun/bounty/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684).

One formula lists every invoice ID that has no matching payment, so month-end reconciliation stops being an hour of eyeballing two columns. The entry text carries the copy-paste formula, a small example table, a when-to-use line, and an error checklist covering range size, number-versus-text IDs, trailing spaces, and blocked spill cells.

## Run

```sh
python3 -P -s main.py
```

This writes the entry text to `/output/entry.txt`. On a machine where `/output` is not writable, it writes `entry.txt` beside `main.py` instead.
