import logging
from datetime import datetime

logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")


class SentenceRepeater:
    def __init__(self, initial_sentence: str) -> None:
        self.sentence = initial_sentence.strip()
        self.repeat_count = 0
        self.history: list[dict[str, str]] = []

    def display(self) -> None:
        self.repeat_count += 1
        timestamp = datetime.now().strftime("%H:%M:%S")
        print(f"[{timestamp}] (#{self.repeat_count}) {self.sentence}")
        self.history.append({"time": timestamp, "output": self.sentence})

    def update_sentence(self, new_sentence: str) -> None:
        cleaned = new_sentence.strip()
        if cleaned:
            self.sentence = cleaned
            logging.info("Sentence updated.")
        else:
            logging.warning("Empty input ignored. Keeping current sentence.")

    def show_summary(self) -> None:
        print(f"\nSession Summary: Displayed {self.repeat_count} time(s).")
        for index, record in enumerate(self.history, start=1):
            print(f"  {index}. [{record['time']}] {record['output']}")


def get_valid_sentence(prompt: str) -> str:
    while True:
        text = input(prompt).strip()
        if text:
            return text
        print("Sentence cannot be empty. Please try again.")


def main() -> None:
    logging.info("Starting SentenceRepeater...")
    repeater = SentenceRepeater(get_valid_sentence("Provide a random sentence: "))
    repeater.display()
    while True:
        prompt = "\nPress Enter to repeat, 'new' to change sentence, or 'exit' to quit: "
        command = input(prompt).strip().lower()
        if command == "exit":
            repeater.show_summary()
            logging.info("Exiting the program. Goodbye!")
            break
        if command == "new":
            repeater.update_sentence(get_valid_sentence("Enter a new sentence: "))
            repeater.display()
        elif command == "":
            repeater.display()
        else:
            print("Invalid option. Press Enter, type 'new', or type 'exit'.")


if __name__ == "__main__":
    main()
