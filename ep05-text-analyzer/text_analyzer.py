from collections import Counter
from pathlib import Path
import re


def analyze_text(text: str, wpm: int = 200) -> dict:
    cleaned_text = text.strip()
    if not cleaned_text:
        return {
            "characters_with_spaces": 0,
            "characters_no_spaces": 0,
            "words": 0,
            "unique_words": 0,
            "sentences": 0,
            "reading_minutes": 0.0,
            "top_words": [],
        }

    chars_with_spaces = len(cleaned_text)
    chars_no_spaces = len(re.sub(r"\s+", "", cleaned_text))

    # Extract words (letters/numbers with apostrophes or hyphens inside words)
    words_list = re.findall(r"[A-Za-z0-9\u0600-\u06FF]+(?:['-][A-Za-z0-9\u0600-\u06FF]+)*", cleaned_text)
    lower_words = [w.lower() for w in words_list]

    # Count sentences using common sentence terminators
    sentences_list = [s.strip() for s in re.split(r"[.!?؟…]+", cleaned_text) if s.strip()]

    word_counts = Counter(lower_words)
    reading_minutes = len(words_list) / max(wpm, 1)

    return {
        "characters_with_spaces": chars_with_spaces,
        "characters_no_spaces": chars_no_spaces,
        "words": len(words_list),
        "unique_words": len(word_counts),
        "sentences": len(sentences_list),
        "reading_minutes": round(reading_minutes, 2),
        "top_words": word_counts.most_common(5),
    }


def print_report(stats: dict) -> None:
    print("\n--- Text Analysis Report ---")
    print(f"Words                  : {stats['words']}")
    print(f"Unique words           : {stats['unique_words']}")
    print(f"Sentences              : {stats['sentences']}")
    print(f"Chars (with spaces)    : {stats['characters_with_spaces']}")
    print(f"Chars (no spaces)      : {stats['characters_no_spaces']}")
    print(f"Est. reading time      : {stats['reading_minutes']} min")

    print("\nTop 5 repeated words:")
    if not stats["top_words"]:
        print("  None")
    else:
        for word, freq in stats["top_words"]:
            print(f"  - {word}: {freq}")


def main() -> None:
    while True:
        print("\n1. Analyze a text file")
        print("2. Paste/type text directly")
        print("3. Exit")
        choice = input("Choose an option (1-3): ").strip()

        if choice == "1":
            file_input = input("Enter path to .txt or .md file: ").strip().strip('"')
            path = Path(file_input)
            if not path.exists() or not path.is_file():
                print("Error: File not found.")
                continue
            content = path.read_text(encoding="utf-8", errors="replace")
            stats = analyze_text(content)
            print_report(stats)

        elif choice == "2":
            print("Enter your text (press Enter twice to finish):")
            lines = []
            while True:
                line = input()
                if line == "":
                    break
                lines.append(line)
            content = "\n".join(lines)
            stats = analyze_text(content)
            print_report(stats)

        elif choice == "3":
            print("Goodbye.")
            break

        else:
            print("Invalid choice. Please pick 1, 2, or 3.")


if __name__ == "__main__":
    main()
