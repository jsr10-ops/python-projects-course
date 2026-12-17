from datetime import datetime
import json
from pathlib import Path

DATA_FILE = Path("tasks.json")
PRIORITY_RANK = {"high": 1, "medium": 2, "low": 3}


def load_tasks(file_path: Path) -> list[dict]:
    if not file_path.exists():
        return []
    try:
        content = file_path.read_text(encoding="utf-8").strip()
        if not content:
            return []
        data = json.loads(content)
        return data if isinstance(data, list) else []
    except (json.JSONDecodeError, OSError):
        print("Warning: Could not read tasks file cleanly. Starting with an empty list.")
        return []


def save_tasks(file_path: Path, tasks: list[dict]) -> None:
    file_path.write_text(
        json.dumps(tasks, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )


def add_task(tasks: list[dict], title: str, priority: str = "medium") -> None:
    clean_priority = priority.strip().lower()
    if clean_priority not in PRIORITY_RANK:
        clean_priority = "medium"

    next_id = max((t.get("id", 0) for t in tasks), default=0) + 1
    task = {
        "id": next_id,
        "title": title.strip(),
        "priority": clean_priority,
        "done": False,
        "created_at": datetime.now().strftime("%Y-%m-%d %H:%M"),
    }
    tasks.append(task)
    print(f"Added #{task['id']}: {task['title']} [{task['priority']}]")


def list_tasks(tasks: list[dict], only_pending: bool = False) -> None:
    filtered = [t for t in tasks if not (only_pending and t.get("done"))]
    if not filtered:
        print("No tasks to show.")
        return

    sorted_tasks = sorted(
        filtered,
        key=lambda t: (
            bool(t.get("done")),
            PRIORITY_RANK.get(str(t.get("priority", "medium")).lower(), 2),
            t.get("id", 0),
        ),
    )

    print("\n--- Tasks ---")
    for t in sorted_tasks:
        status = "DONE" if t.get("done") else "TODO"
        print(
            f"[{status}] #{t.get('id')} | ({t.get('priority', 'medium')}) "
            f"{t.get('title')}  <created: {t.get('created_at', '-')}>"
        )


def mark_task_done(tasks: list[dict], task_id: int) -> bool:
    for t in tasks:
        if t.get("id") == task_id:
            t["done"] = True
            return True
    return False


def main() -> None:
    tasks = load_tasks(DATA_FILE)

    while True:
        print("\n1. Add task")
        print("2. List all tasks")
        print("3. List pending tasks")
        print("4. Mark task as done")
        print("5. Exit")
        choice = input("Choose an option (1-5): ").strip()

        if choice == "1":
            title = input("Task title: ").strip()
            if not title:
                print("Task title cannot be empty.")
                continue
            priority = input("Priority (high / medium / low) [default medium]: ").strip()
            add_task(tasks, title, priority or "medium")
            save_tasks(DATA_FILE, tasks)

        elif choice == "2":
            list_tasks(tasks, only_pending=False)

        elif choice == "3":
            list_tasks(tasks, only_pending=True)

        elif choice == "4":
            raw_id = input("Enter task ID to mark done: ").strip()
            try:
                task_id = int(raw_id)
            except ValueError:
                print("Error: Please enter a valid numeric ID.")
                continue

            if mark_task_done(tasks, task_id):
                save_tasks(DATA_FILE, tasks)
                print(f"Task #{task_id} marked as done.")
            else:
                print(f"Task #{task_id} not found.")

        elif choice == "5":
            save_tasks(DATA_FILE, tasks)
            print("Saved. Goodbye.")
            break

        else:
            print("Invalid choice. Please pick 1 to 5.")


if __name__ == "__main__":
    main()
