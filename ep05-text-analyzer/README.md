# Episode 5 - The text analyzer

**Goal:** a text file, or text you paste, in. Words, unique words, sentences, reading time and the five words that keep coming back, out.

## What you will learn

- `Counter` and `most_common(5)` instead of a counting loop
- A regex that decides what a word is: letters and digits, apostrophes and hyphens allowed inside, and the Arabic range included
- `.lower()` before counting, so `Python` and `python` are one word
- Sentences split on `. ! ?` and on the Arabic question mark and ellipsis
- Reading time at 200 words a minute, rounded to two decimals
- One function returns a dict, another prints it: that split is what makes it testable

## Commands

```
python ep05-text-analyzer/text_analyzer.py
```

Menu: `1` analyze a file, `2` paste text (press Enter twice to finish), `3` exit. The practice file is `ep05-text-analyzer/sample-notes.txt`.

## This folder

```
ep05-text-analyzer/
|-- text_analyzer.py    the script from the video
`-- sample-notes.txt    the practice file
```

## Chapters

```
0:00  One file, six numbers, one second
0:45  Input, process, output
1:30  The regex: what counts as a word
3:10  Counter and most_common(5)
4:40  Sentences, and the punctuation that ends one
5:50  Reading time, and why 200 words a minute
7:20  A missing file and an empty file: two clear messages
```

## Try it yourself

The closing challenge: filter out the stop words (`the`, `and`, `of`, `to`...) and watch the top five change completely. Then run it on an Arabic file and check the counts.

#Python #PythonProjects #LearnPython
