from datetime import datetime
from pathlib import Path
import time
import urllib.error
import urllib.request

LOG_FILE = Path("status_log.txt")


def check_url(url: str, timeout: float = 5.0) -> dict:
    clean_url = url.strip()
    if not clean_url.startswith(("http://", "https://")):
        clean_url = "https://" + clean_url

    start = time.perf_counter()
    req = urllib.request.Request(
        clean_url,
        headers={"User-Agent": "PythonStatusMonitor/1.0"},
    )

    try:
        with urllib.request.urlopen(req, timeout=timeout) as response:
            elapsed_ms = round((time.perf_counter() - start) * 1000, 1)
            status_code = response.status
            is_up = 200 <= status_code < 400
            return {
                "url": clean_url,
                "status": "UP" if is_up else "WARN",
                "code": str(status_code),
                "latency_ms": elapsed_ms,
                "detail": f"HTTP {status_code}",
            }
    except urllib.error.HTTPError as err:
        elapsed_ms = round((time.perf_counter() - start) * 1000, 1)
        return {
            "url": clean_url,
            "status": "DOWN",
            "code": str(err.code),
            "latency_ms": elapsed_ms,
            "detail": f"HTTP Error {err.code}",
        }
    except urllib.error.URLError as err:
        elapsed_ms = round((time.perf_counter() - start) * 1000, 1)
        return {
            "url": clean_url,
            "status": "DOWN",
            "code": "ERR",
            "latency_ms": elapsed_ms,
            "detail": str(err.reason),
        }
    except TimeoutError:
        elapsed_ms = round((time.perf_counter() - start) * 1000, 1)
        return {
            "url": clean_url,
            "status": "DOWN",
            "code": "TIMEOUT",
            "latency_ms": elapsed_ms,
            "detail": f"Timed out after {timeout}s",
        }


def log_result(file_path: Path, result: dict) -> None:
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    line = (
        f"[{timestamp}] {result['status']:<4} | {result['url']} | "
        f"{result['detail']} | {result['latency_ms']} ms\n"
    )
    with file_path.open(mode="a", encoding="utf-8") as f:
        f.write(line)


def run_monitor(urls: list[str], interval: int = 60, checks: int = 3) -> None:
    for round_num in range(1, checks + 1):
        print(f"\n--- Check Round {round_num}/{checks} ---")
        for url in urls:
            res = check_url(url)
            log_result(LOG_FILE, res)
            print(
                f"[{res['status']:<4}] {res['url']} -> "
                f"{res['detail']} ({res['latency_ms']} ms)"
            )
            if res["status"] != "UP":
                print(f"ALERT: Issue detected on {res['url']} ({res['detail']})")

        if round_num < checks:
            time.sleep(interval)


def main() -> None:
    raw_urls = input("Enter URLs separated by commas: ").strip()
    urls = [u.strip() for u in raw_urls.split(",") if u.strip()]
    if not urls:
        print("No valid URLs entered.")
        return

    raw_interval = input("Check interval in seconds (default 60): ").strip()
    raw_checks = input("Number of rounds (default 3): ").strip()

    try:
        interval = 60 if not raw_interval else int(raw_interval)
        checks = 3 if not raw_checks else int(raw_checks)
        if interval <= 0 or checks <= 0:
            print("Error: Interval and rounds must be greater than zero.")
            return
    except ValueError:
        print("Error: Please enter valid numbers for interval and rounds.")
        return

    run_monitor(urls=urls, interval=interval, checks=checks)
    print(f"\nDone. Log saved to {LOG_FILE}.")


if __name__ == "__main__":
    main()
