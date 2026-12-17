# Episode 1 - Setup and the shape of the course

**Goal:** Python, an editor and a project that runs, in one sitting. By the end you have the folder every later episode builds inside.

## What you will learn

- One parent folder, one subfolder per episode, opened in the editor
- `python --version`, and the built-in terminal
- Reading a traceback: the last line names the error, the line above it names the file and the line
- The rule every project follows: input, process, output, written as comments before any code

## The three files in this folder

```
ep01-setup/
|-- hello.py         print("Hello from Python.")
|-- plan_example.py  the three input/process/output comments
`-- error_demo.py    a real FileNotFoundError, on purpose
```

## Commands

```
python --version
python ep01-setup/hello.py
python ep01-setup/error_demo.py
```

`error_demo.py` looks for a folder called `messy` in the folder you run it from. Run it from the top of this repo and that folder is not there, so you get a real traceback to read out loud: `FileNotFoundError`, and the path Python tried.

## Chapters

```
0:00  What this course builds
1:45  Setting up your editor and Python
4:30  Think first: input, process, output
7:30  Reading your first error
```

## Try it yourself

Break `hello.py` on purpose (delete a quote), run it, and read the last line of the error out loud. Then fix it. That is the whole skill.

#Python #PythonProjects #LearnPython
