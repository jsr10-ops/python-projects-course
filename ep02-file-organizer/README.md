# Episode 2 - The folder fixer

**Goal:** one script turns a messy folder into Images, Documents, Videos, Audio, Archives, Code and Others, and prints every move as it happens.

## What you will learn

- `pathlib` for folders and paths, and `shutil.move` for moving a file
- One `FILE_CATEGORIES` dict that decides where every file goes
- `item.suffix.lower()`, so `HOLIDAY.JPG` and `holiday.jpg` land together
- `if not item.is_file(): continue`, so subfolders are left alone
- Anything unrecognised goes to `Others`, instead of being left behind

## Commands

```
python ep02-file-organizer/organizer.py
```

It asks for the full path of the folder to organize. Give it the full path to a **copy** of `messy/`, not the original, the first time you run it.

## This folder

```
ep02-file-organizer/
|-- organizer.py   the script from the video
`-- messy/         the practice folder
    |-- Screenshot 2026-12-01.png
    |-- backup.zip
    |-- holiday.JPG
    |-- mystery.xyz
    |-- notes.txt
    |-- script.py
    |-- track.mp3
    `-- old/
        |-- deep.jpeg
        `-- notes.txt
```

After a run, the folder you pointed at holds Images, Documents, Videos, Audio, Archives, Code and Others. The `old/` subfolder stays where it is, because the script skips folders.

## Chapters

```
0:00  A folder of chaos, sorted in one second
0:50  Input, process, output for this tool
1:40  Reading a folder with pathlib
3:10  The FILE_CATEGORIES dict and the lowercased suffix
4:30  Creating the folder, then shutil.move
6:30  Two files, one name: what actually happens
```

## Try it yourself

The closing challenge: put two files called `notes.txt` in different subfolders and sort them. The second one overwrites the first, because `shutil.move` does not ask. Fix it: check `destination_path.exists()` and add ` (2)` before the suffix.

#Python #PythonProjects #LearnPython
