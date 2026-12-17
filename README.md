# Python Real-World Projects

The code for the **Python Real-World Projects** series on [Byte Bites](https://www.youtube.com/@bytebitesdev). Seven small programs, one per episode, each in its own folder. Every one of them runs on its own, from a clean machine.

Python 3.9 or newer. Nothing to install: every episode uses the standard library only.

## The episodes

| Episode | Folder | File | Run it |
| --- | --- | --- | --- |
| 1. Setup | `ep01-setup/` | `hello.py`, `plan_example.py`, `error_demo.py` | `python ep01-setup/hello.py` |
| 2. Folder organizer | `ep02-file-organizer/` | `organizer.py` | `python ep02-file-organizer/organizer.py` |
| 3. Expense tracker | `ep03-expense-tracker/` | `expenses.py` | `python ep03-expense-tracker/expenses.py` |
| 4. Password tool | `ep04-password-tool/` | `password_tool.py` | `python ep04-password-tool/password_tool.py` |
| 5. Text analyzer | `ep05-text-analyzer/` | `text_analyzer.py` | `python ep05-text-analyzer/text_analyzer.py` |
| 6. Task tracker | `ep06-task-tracker/` | `tasks.py` | `python ep06-task-tracker/tasks.py` |
| 7. Status monitor | `ep07-status-monitor/` | `monitor.py` | `python ep07-status-monitor/monitor.py` |

On Windows the command is `python`. On macOS or Linux, use `python3` if that is the one you have.

## The folder

```
python-projects-course/
|-- ep01-setup/
|   |-- hello.py
|   |-- plan_example.py
|   `-- error_demo.py
|-- ep02-file-organizer/
|   |-- organizer.py
|   `-- messy/                  the practice folder
|-- ep03-expense-tracker/
|   `-- expenses.py
|-- ep04-password-tool/
|   `-- password_tool.py
|-- ep05-text-analyzer/
|   |-- text_analyzer.py
|   `-- sample-notes.txt
|-- ep06-task-tracker/
|   `-- tasks.py
`-- ep07-status-monitor/
    `-- monitor.py
```

## Four things worth knowing before you run them

**Episode 2 moves your files.** Copy `ep02-file-organizer/messy/` somewhere first and run the script on the copy. The video does the same thing, and the folder is here so you have something safe to break.

**Episodes 3, 6 and 7 write their file where you run the command.** `expenses.csv`, `tasks.json` and `status_log.txt` are created in the folder you are in, not in the episode folder. Run from the top of this repo and all three appear there.

**Episode 4 asks for a password.** Type something made up. Never type a real password into a program you did not write.

**Episode 7 checks real websites.** The default interval is 60 seconds. Keep it there or higher, and only point it at a site you own or one that invites it.

## Each folder

Every episode folder has its own README: what the program does, what you will learn, how to run it, and a challenge to try when it works.

#Python #PythonProjects #LearnPython
