# Episode 4 - The password tool

**Goal:** generate a password nobody can guess, then score one and get told what to fix.

## What you will learn

- `secrets`, not `random`: `random` is for games, `secrets` is for passwords
- One guaranteed character from every pool switched on, then a shuffle, so the guarantee is not a pattern
- `any(ch.isupper() for ch in password)` for the checks, instead of five if statements
- A score out of 5 turned into a rating, plus one tip per missing piece

## Commands

```
python ep04-password-tool/password_tool.py
```

Menu: `1` generate, `2` check a password, `3` exit. Type `abc` where the length goes and it says "Please enter a valid number for length" instead of crashing; type `4` and the length error comes from `generate_password` itself.

Never type a real password into a program you did not write. Say it on screen, and mean it.

## This folder

```
ep04-password-tool/
`-- password_tool.py    the script from the video
```

Nothing is written to disk. That is the point of this episode.

## Chapters

```
0:00  Two passwords, one guessable
0:45  Input, process, output
1:30  secrets, and why random is the wrong tool
3:00  One guaranteed character per pool, then shuffle
4:40  any() and the score
6:20  abc in the length field
7:30  Strong, Medium, Weak, and the tips that come with them
```

## Try it yourself

Add a passphrase mode: four random words from a short list, joined by dashes, scored by the same `check_strength`.

#Python #PythonProjects #LearnPython
