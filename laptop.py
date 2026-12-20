from dataclasses import dataclass
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP
import logging
import sys

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
)
logger = logging.getLogger(__name__)

CENT = Decimal("0.01")
ZERO = Decimal("0.00")


@dataclass(frozen=True)
class PricingPolicy:
    menu_items: frozenset[str]
    discount_threshold: Decimal
    discount_rate: Decimal

    def discount_for(self, subtotal: Decimal) -> Decimal:
        if subtotal >= self.discount_threshold:
            return (subtotal * self.discount_rate).quantize(CENT, rounding=ROUND_HALF_UP)
        return ZERO


DEFAULT_POLICY = PricingPolicy(
    menu_items=frozenset({"coke", "sprite", "pizza", "burger", "fries", "rice"}),
    discount_threshold=Decimal("50.00"),
    discount_rate=Decimal("0.20"),
)


def parse_decimal_amount(raw: str, label: str, *, allow_zero: bool = True) -> Decimal:
    """Parses a finite two-decimal currency amount and enforces non-negativity."""
    try:
        value = Decimal(raw.strip())
    except InvalidOperation as exc:
        raise ValueError(f"{label} must be a valid number.") from exc

    if not value.is_finite():
        raise ValueError(f"{label} must be a finite number.")

    quantized = value.quantize(CENT, rounding=ROUND_HALF_UP)
    if quantized < ZERO or (not allow_zero and quantized == ZERO):
        comparator = "greater than zero" if not allow_zero else "non-negative"
        raise ValueError(f"{label} should be {comparator}.")

    return quantized


def parse_quantity(raw: str) -> int:
    """Parses a positive integer quantity."""
    cleaned = raw.strip()
    if not cleaned:
        return 1
    try:
        qty = int(cleaned)
    except ValueError as exc:
        raise ValueError("Quantity must be a whole number.") from exc
    if qty <= 0:
        raise ValueError("Quantity must be greater than zero.")
    return qty


def calculate_order(
    order_name: str,
    unit_price: Decimal,
    quantity: int,
    policy: PricingPolicy = DEFAULT_POLICY,
) -> tuple[Decimal, Decimal, Decimal]:
    """Returns (subtotal, discount, total) for an order."""
    category = "standard menu" if order_name in policy.menu_items else "off-menu"
    logger.info("Item '%s' classified as %s (qty=%d)", order_name, category, quantity)

    subtotal = (unit_price * quantity).quantize(CENT, rounding=ROUND_HALF_UP)
    discount = policy.discount_for(subtotal)
    if discount > ZERO:
        pct = (policy.discount_rate * Decimal("100")).quantize(Decimal("1"))
        logger.info("Applied %s%% discount (-$%s)", pct, discount)

    return subtotal, discount, subtotal - discount


def format_receipt(
    order: str,
    unit_price: Decimal,
    quantity: int,
    subtotal: Decimal,
    discount: Decimal,
    total: Decimal,
) -> str:
    """Formats a plain-text receipt."""
    divider = "-" * 32
    lines = [
        divider,
        f"Item:      {order.title()}",
        f"Unit Price:${unit_price:>8.2f} x {quantity}",
        f"Subtotal:  ${subtotal:>8.2f}",
        f"Discount: -${discount:>8.2f}",
        f"Total:     ${total:>8.2f}",
        divider,
    ]
    return "\n".join(lines)


def prompt_order_details() -> tuple[str, Decimal, int]:
    """Prompts for and validates item name, unit price, and optional quantity."""
    order_name = input("Enter item name: ").strip().lower()
    if not order_name:
        raise ValueError("Item name cannot be empty.")

    unit_price = parse_decimal_amount(input("Enter item price: "), "Price", allow_zero=True)
    quantity = parse_quantity(input("Enter quantity [default 1]: "))
    return order_name, unit_price, quantity


def main() -> int:
    try:
        order_name, unit_price, quantity = prompt_order_details()
        subtotal, discount, total = calculate_order(order_name, unit_price, quantity)
        receipt = format_receipt(order_name, unit_price, quantity, subtotal, discount, total)
        print(f"\n{receipt}\n")
        logger.info("Transaction completed for '%s' | Total: $%s", order_name, total)
        return 0
    except ValueError as err:
        logger.error("Order validation failed: %s", err)
        return 1


if __name__ == "__main__":
    sys.exit(main())
