from pathlib import Path


WORD_CACHE = Path(__file__).with_name("practice_words.txt")


def main():
    print("Hello from spelling-practice!")

    cached_words = load_cached_words()
    while True:
        if cached_words:
            print("Cached practice lines:")
            for index, word in enumerate(cached_words, start=1):
                print(f"{index}. {word}")

        selection = input("Enter N for a new line, a number to select, or Q to quit: ").strip()
        if selection.lower() in {"q", "quit"}:
            print("Practice ended.")
            return

        if selection.lower() in {"n", "new"}:
            practice_line = input("Enter a line to practice: ").strip()
            if not practice_line:
                continue
            if practice_line not in cached_words:
                with WORD_CACHE.open("a", encoding="utf-8") as cache_file:
                    cache_file.write(f"{practice_line}\n")
                cached_words.append(practice_line)
        else:
            try:
                selected_index = int(selection) - 1
            except ValueError:
                print("Choose N, Q, or a listed line number.")
                continue
            if not 0 <= selected_index < len(cached_words):
                print("That line number is not in the list.")
                continue
            practice_line = cached_words[selected_index]

        print(f"Word to practice: {practice_line}")
        print("Press Q to quit.")
        while True:
            input_line = input("> ").strip()
            if input_line == practice_line:
                print("Correct!")
            elif input_line.strip().lower() == "q":
                print("Practice ended.")
                break
            else:
                print("Incorrect.")


def load_cached_words():
    if not WORD_CACHE.exists():
        return []
    return [word for word in WORD_CACHE.read_text(encoding="utf-8").splitlines() if word]


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nPractice ended.")
