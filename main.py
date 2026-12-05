import json
from datetime import datetime, timezone
from pathlib import Path


LINE_CACHE = Path(__file__).with_name("cached_lines.json")
MAX_CACHED_LINES = 20


def main():
    print("Hello from spelling-practice!")

    cached_lines = load_cached_lines()
    while True:
        if cached_lines:
            print("Cached practice lines:")
            for index, entry in enumerate(cached_lines, start=1):
                print(f"{index}. {entry['line']}")

            selection = input("Enter N for a new line, a number to select, or Q to quit: ").strip()
            if selection.lower() in {"q", "quit"}:
                print("Practice ended.")
                return

            if selection.lower() in {"n", "new"}:
                practice_line = input("Enter a line to practice: ").strip()
                if practice_line.lower() in {"q", "quit"}:
                    print("Practice ended.")
                    return
                if not practice_line:
                    continue
            else:
                try:
                    selected_index = int(selection) - 1
                except ValueError:
                    print("Choose N, Q, or a listed line number.")
                    continue
                if not 0 <= selected_index < len(cached_lines):
                    print("That line number is not in the list.")
                    continue
                practice_line = cached_lines[selected_index]["line"]
        else:
            practice_line = input("Enter a line to practice (or Q to quit): ").strip()
            if practice_line.lower() in {"q", "quit"}:
                print("Practice ended.")
                return
            if not practice_line or practice_line.lower() in {"q", "quit"}:
                continue

        record_practice_line(cached_lines, practice_line)

        print(f"Line to practice: {practice_line}")
        print("Press Q to quit.")
        while True:
            input_line = input("> ").strip()
            if input_line.lower() in {"q", "quit"}:
                print("Practice ended.")
                break
            elif input_line == practice_line:
                print("Correct!")
            else:
                print("Incorrect.")


def load_cached_lines():
    if not LINE_CACHE.exists():
        return []

    cached_lines = json.loads(LINE_CACHE.read_text(encoding="utf-8"))

    cached_lines.sort(key=lambda entry: entry["last_used"], reverse=True)
    cached_lines = cached_lines[:MAX_CACHED_LINES]
    save_cached_lines(cached_lines)
    return cached_lines


def record_practice_line(cached_lines, practice_line):
    timestamp = datetime.now(timezone.utc).timestamp()
    entry = next(
        (line for line in cached_lines if line["line"] == practice_line),
        None,
    )
    if entry is None:
        cached_lines.append({"line": practice_line, "last_used": timestamp})
    else:
        entry["last_used"] = timestamp

    cached_lines.sort(key=lambda entry: entry["last_used"], reverse=True)
    del cached_lines[MAX_CACHED_LINES:]
    save_cached_lines(cached_lines)


def save_cached_lines(cached_lines):
    LINE_CACHE.write_text(
        json.dumps(cached_lines, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nPractice ended.")
