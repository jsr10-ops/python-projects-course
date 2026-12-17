# Episode 6 - The persistent task tracker

**Goal:** add tasks with a priority, list them with the unfinished ones first, mark them done, and find the same list tomorrow.

## What you will learn

- Read the file, change the list, write it back: the whole pattern, in three functions
- `load_tasks` that survives a missing file, an empty file and a file full of broken JSON, with a warning instead of a traceback
- `indent=2` and `ensure_ascii=False`, so the file is readable on screen next to the code
- `max(...) + 1` for ids, so deleting a task later cannot hand its id to a new one
- A sort key that is a tuple: pending first, then priority, then the order they were added
- `int(raw_id)` inside the try, so letters ask again

## Commands

```
python ep06-task-tracker/tasks.py
```

Menu: `1` add, `2` list all, `3` list pending, `4` mark done, `5` exit. The file is `tasks.json`, in the folder you run the command from.

## This folder

```
ep06-task-tracker/
`-- tasks.py    the script from the video
```

## Chapters

```
0:00  Three tasks, one file, one sort that makes sense
0:50  Input, process, output
1:40  load_tasks: missing, empty, broken
3:30  save_tasks and the two arguments that make the file readable
4:50  ids from max()+1
6:10  The sort key: pending first, then priority
7:40  Marking one done, and int() inside the try
```

## Try it yourself

The closing challenge: add a delete option. Show the task, ask for a `y`, then write the file back without that row. The id rule from this episode is what stops the next task reusing a deleted id.

#Python #PythonProjects #LearnPython
