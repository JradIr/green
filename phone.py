import logging

logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")


def check_message(message: str) -> str:
    if message == "God":
        return f"{message} is good!"
    return "null"


def get_initial(last_name: str) -> str:
    first_letter = last_name.strip()[0].upper() if last_name.strip() else ""
    return f"Initial: {first_letter}"


def main() -> None:
    logging.info("Starting dgroup session...")

    result = check_message("God")
    print(result)

    for num in range(1, 6):
        print(num)

    print(get_initial("Argayosa"))
    print(get_initial("De La Rosa"))

    logging.info("Ending session...")


if __name__ == "__main__":
    main()
