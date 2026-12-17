# Episode 3 - The daily expense tracker

**Goal:** a terminal menu that logs expenses into a CSV file, then prints the file's totals per category, the grand total and the average.

## What you will learn

- `csv.DictWriter` to append rows, `csv.DictReader` to read them back
- Why `mode="a"` and not `mode="w"`: the second expense must not erase the first
- `newline=""` and `encoding="utf-8"`, the two arguments that stop Excel and Windows from fighting you
- `try/except` around `float(...)`, so `twelve` asks again instead of crashing
- A dict of totals per category, built while you read the file

## Commands

```
python ep03-expense-tracker/expenses.py
```

Menu: `1` add an expense, `2` view the summary, `3` exit.

The file is created in the folder you run the command from: `expenses.csv`, with the columns `date, category, amount, note`.

## This folder

```
ep03-expense-tracker/
`-- expenses.py    the script from the video
```

## Chapters

```
0:00  Three expenses, one file, one summary
0:50  Input, process, output
1:40  The header row, written once
3:00  mode="a" and the two arguments everyone forgets
4:40  "twelve" is not an amount: try/except
6:00  Totals per category, average, grand total
7:40  The file open on screen after every add
```

## Try it yourself

Add a `4. Delete an expense` option. You need the row, a confirmation, and a rewrite of the whole file, which is a good lesson in why a CSV is not a database.

#Python #PythonProjects #LearnPython
