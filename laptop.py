import logging

logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")
logger = logging.getLogger(__name__)

MENU_MESSAGES: dict[str, str] = {
    "coke": "You chose coke.",
    "sprite": "You chose sprite.",
    "pizza": "You chose pizza.",
    "burger": "You chose burger.",
    "fries": "You chose fries.",
    "rice": "You chose rice.",
    "adobo": "ansarap ng adobo",
    "log": "november 12",
}

DISCOUNT_THRESHOLD = 50.0
DISCOUNT_RATE = 0.20


def format_action_message(action: str) -> str:
    return f"You will {action}"


def calculate_total(order_name: str, base_price: float) -> float:
    message = MENU_MESSAGES.get(order_name, "The default order.")
    logger.info(message)

    if base_price >= DISCOUNT_THRESHOLD:
        logger.info("%.0f%% discount applied!", DISCOUNT_RATE * 100)
        return base_price * (1 - DISCOUNT_RATE)

    return base_price


def print_receipt(order: str, total_price: float) -> None:
    divider = "-" * 20
    print(divider)
    print(f"Order: {order.title()}")
    print(f"Total is: ${total_price:.2f}")
    print(divider)


def run_counter(limit: int = 10) -> None:
    for count in range(1, limit + 1):
        print(count)


def prompt_order_details() -> tuple[str, float]:
    order_name = input("What is your order: ").strip().lower()
    raw_price = input("What is your price: ").strip()

    try:
        price = float(raw_price)
    except ValueError as exc:
        raise ValueError("Price must be a valid number.") from exc

    if price < 0:
        raise ValueError("Price cannot be negative.")

    return order_name, price


def main() -> None:
    try:
        order_name, base_price = prompt_order_details()
        print(format_action_message(f"order {order_name}"))
        total_price = calculate_total(order_name, base_price)
        print_receipt(order_name, total_price)
        run_counter()
    except ValueError as err:
        logger.error("Invalid input: %s", err)


if __name__ == "__main__":
    main()
