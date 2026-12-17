# Episode 7 - The website status monitor

**Goal:** give it a list of URLs and it checks each one, times the answer in milliseconds, prints an alert when something is down, and writes every check to `status_log.txt` with the date and time.

## What you will learn

- `urllib.request` for a request with nothing installed: the standard library does this
- `timeout` on every network call, because a server that hangs without one stops your program forever
- `time.perf_counter()` before and after the request, turned into milliseconds
- `except` for `HTTPError`, `URLError` and `TimeoutError`, each returning `DOWN` instead of crashing
- `mode="a"` to append one line per check, so yesterday's checks are still in the file
- `time.sleep(interval)` between rounds, and `int()` inside `try/except ValueError` for the numbers

## Commands

```
python ep07-status-monitor/monitor.py
```

It asks for three things: the URLs separated by commas, the interval in seconds, and the number of rounds. Press Enter on the last two to take the defaults, 10 seconds and 3 rounds.

```
Enter URLs separated by commas: example.com, https://httpbin.org/status/404
Check interval in seconds (default 10): 2
Number of rounds (default 3): 2
```

`status_log.txt` is created in the folder you run the command from, not in the episode folder. A URL typed without `https://` gets it added for you.

## This folder

```
ep07-status-monitor/
`-- monitor.py    the script from the video
```

## One rule about intervals

The default is 10 seconds, and the video uses 2 or 3 while filming so nobody waits. Keep it at 10 or more when you point it at a real site, and only point it at a site you own or one that invites it. Checking somebody else's site every few seconds is how you get your address blocked.

## Chapters

```
0:00  Two URLs, one of them down, in one second
0:50  Input, process, output
1:50  check_url: the timeout, and the timer around the request
5:45  The log line, and the loop with its sleep
8:45  Numbers inside try/except, then a real run
10:30  Your challenge
```

## Try it yourself

The challenge from the video: add a `SLOW` warning. If a site answers but takes longer than 1500 ms, print a warning even though the status is `UP`. You already have the number in `result["latency_ms"]`, so it is one `if` inside the loop.

#Python #PythonProjects #LearnPython
