from decimal import Decimal, InvalidOperation
import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
)
logger = logging.getLogger(__name__)

MENU_ITEMS: set[str] = {
    "coke",
    "sprite",
    "pizza",
    "burger",
    "fries",
    "rice",
}

DISCOUNT_THRESHOLD = Decimal("50.00")
DISCOUNT_RATE = Decimal("0.20")


def calculate_total(order_name: str, base_price: Decimal) -> Decimal:
    """Calculates the final price, applying a bulk discount if eligible."""
    if order_name in MENU_ITEMS:
        logger.info("Standard menu item selected: %s", order_name)
    else:
        logger.info("Custom or off-menu item selected: %s", order_name)

    if base_price >= DISCOUNT_THRESHOLD:
        discount_amount = (base_price * DISCOUNT_RATE).quantize(Decimal("0.01"))
        logger.info("Applied %.0f%% bulk discount (-$%s)", DISCOUNT_RATE * 100, discount_amount)
        return base_price - discount_amount

    return base_price


def format_receipt(order: str, base_price: Decimal, total_price: Decimal) -> str:
    """Generates a formatted text receipt for the transaction."""
    savings = base_price - total_price
    divider = "-" * 28
    lines = [
        divider,
        f"Item:     {order.title()}",
        f"Subtotal: ${base_price:.2f}",
        f"Discount: -${savings:.2f}",
        f"Total:    ${total_price:.2f}",
        divider,
    ]
    return "\n".join(lines)


def prompt_order_details() -> tuple[str, Decimal]:
    """Prompts the user for order details and validates the inputs."""
    order_name = input("Enter item name: ").strip().lower()
    if not order_name:
        raise ValueError("Item name cannot be empty.")

    raw_price = input("Enter item price: ").strip()
    try:
        price = Decimal(raw_price).quantize(Decimal("0.01"))
    except InvalidOperation as exc:
        raise ValueError("Price must be a valid decimal number.") from exc

    if price < Decimal("0.00"):
        raise ValueError("Price cannot be negative.")

    return order_name, price


def main() -> None:
    try:
        order_name, base_price = prompt_order_details()
        total_price = calculate_total(order_name, base_price)
        receipt = format_receipt(order_name, base_price, total_price)
        print(f"\n{receipt}\n")
        logger.info("Transaction completed for item '%s' | Total: $%s", order_name, total_price)
    except ValueError as err:
        logger.error("Order validation failed: %s", err)


if __name__ == "__main__":
    main()
