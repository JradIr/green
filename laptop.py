import logging

logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")

MENU_MESSAGES = {
    "coke": "You chose coke.",
    "sprite": "You chose sprite.",
    "pizza": "You chose pizza.",
    "burger": "You chose burger.",
    "fries": "You chose fries.",
    "rice": "You chose rice.",
    "adobo": "ansarap ng adobo",
    "log": "november 12",
}
DISCOUNT_THRESHOLD = 50.0  # Added line 1: Constant for discount rule


def order_processing(order_name: str, base_price: float) -> float:
    logging.info(MENU_MESSAGES.get(order_name, "The default order."))
    if base_price >= DISCOUNT_THRESHOLD:
        logging.info("20% discount applied!")
        return base_price * 0.8
    return base_price


def run_counter(limit: int = 10) -> None:
    for x in range(1, limit + 1):
        print(x)


def print_receipt(order: str, price: float) -> None:
    print("-" * 20)
    print(f"Order: {order.title()}")
    print(f"Total is: ${price:.2f}")
    print("-" * 20)


def interact(action: str) -> str:
    return f"You will {action}"


if __name__ == "__main__":
    order_input = input("What is your order: ").strip().lower()
    try:
        price_input = float(input("What is your price: "))
        if price_input < 0:
            raise ValueError("Price cannot be negative.")

        print(interact(f"order {order_input}"))  # Added line 2: Uses interact()
        calculated_price = order_processing(order_input, price_input)
        print_receipt(order_input, calculated_price)
        run_counter()
    except ValueError as e:
        logging.error(f"Invalid input: {e}")
