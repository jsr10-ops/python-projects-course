import csv
from pathlib import Path
from datetime import date

CSV_FILE = Path("expenses.csv")
FIELDNAMES = ["date", "category", "amount", "note"]


def init_csv(file_path: Path) -> None:
    if not file_path.exists():
        with file_path.open(mode="w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=FIELDNAMES)
            writer.writeheader()


def add_expense(file_path: Path, category: str, amount: float, note: str) -> None:
    init_csv(file_path)
    row = {
        "date": date.today().isoformat(),
        "category": category.strip().title(),
        "amount": round(amount, 2),
        "note": note.strip(),
    }
    with file_path.open(mode="a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDNAMES)
        writer.writerow(row)
    print(f"Saved: {row['amount']} ({row['category']})")


def show_summary(file_path: Path) -> None:
    if not file_path.exists():
        print("No expenses recorded yet.")
        return

    totals_by_category: dict[str, float] = {}
    grand_total = 0.0
    count = 0

    with file_path.open(mode="r", newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            try:
                amt = float(row["amount"])
            except (ValueError, TypeError, KeyError):
                continue

            cat = (row.get("category") or "Other").strip()
            totals_by_category[cat] = totals_by_category.get(cat, 0.0) + amt
            grand_total += amt
            count += 1

    if count == 0:
        print("No valid expense rows found.")
        return

    print("\n--- Expense Summary ---")
    for cat, total in sorted(totals_by_category.items()):
        print(f"{cat:<15}: {total:.2f}")
    print("-" * 25)
    print(f"Total entries  : {count}")
    print(f"Grand total    : {grand_total:.2f}")
    print(f"Average entry  : {grand_total / count:.2f}\n")


def main() -> None:
    while True:
        print("\n1. Add expense")
        print("2. View summary")
        print("3. Exit")
        choice = input("Choose an option (1-3): ").strip()

        if choice == "1":
            category = input("Category (e.g. Food, Transport, Study): ").strip()
            if not category:
                print("Category cannot be empty.")
                continue

            raw_amount = input("Amount: ").strip()
            try:
                amount = float(raw_amount)
                if amount <= 0:
                    print("Amount must be greater than zero.")
                    continue
            except ValueError:
                print("Please enter a valid number.")
                continue

            note = input("Note (optional): ").strip()
            add_expense(CSV_FILE, category, amount, note)

        elif choice == "2":
            show_summary(CSV_FILE)

        elif choice == "3":
            print("Goodbye.")
            break

        else:
            print("Invalid choice. Please pick 1, 2, or 3.")


if __name__ == "__main__":
    main()
