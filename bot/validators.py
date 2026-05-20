from decimal import Decimal, InvalidOperation


VALID_SIDES = {"BUY", "SELL"}
VALID_ORDER_TYPES = {"MARKET", "LIMIT", "STOP_MARKET"}


def normalize_upper(value: str, field_name: str) -> str:
    if value is None:
        raise ValueError(f"{field_name} is required.")

    value = value.strip().upper()

    if not value:
        raise ValueError(f"{field_name} cannot be empty.")

    return value


def validate_symbol(symbol: str) -> str:
    symbol = normalize_upper(symbol, "Symbol")

    if not symbol.endswith("USDT"):
        raise ValueError("Only USDT-M futures symbols are supported. Example: BTCUSDT")

    if not symbol.isalnum():
        raise ValueError("Symbol must contain only letters and numbers. Example: BTCUSDT")

    return symbol


def validate_side(side: str) -> str:
    side = normalize_upper(side, "Side")

    if side not in VALID_SIDES:
        raise ValueError("Side must be BUY or SELL.")

    return side


def validate_order_type(order_type: str) -> str:
    order_type = normalize_upper(order_type, "Order type")

    if order_type not in VALID_ORDER_TYPES:
        raise ValueError("Order type must be MARKET, LIMIT, or STOP_MARKET.")

    return order_type


def validate_positive_decimal(value, field_name: str) -> str:
    if value is None:
        raise ValueError(f"{field_name} is required.")

    try:
        decimal_value = Decimal(str(value))
    except InvalidOperation:
        raise ValueError(f"{field_name} must be a valid number.")

    if decimal_value <= 0:
        raise ValueError(f"{field_name} must be greater than zero.")

    return format(decimal_value, "f")


def validate_order_input(symbol, side, order_type, quantity, price=None, stop_price=None):
    symbol = validate_symbol(symbol)
    side = validate_side(side)
    order_type = validate_order_type(order_type)
    quantity = validate_positive_decimal(quantity, "Quantity")

    validated_price = None
    validated_stop_price = None

    if order_type == "MARKET":
        if price is not None:
            raise ValueError("Price should not be provided for MARKET orders.")
        if stop_price is not None:
            raise ValueError("Stop price should not be provided for MARKET orders.")

    elif order_type == "LIMIT":
        validated_price = validate_positive_decimal(price, "Price")
        if stop_price is not None:
            raise ValueError("Stop price should not be provided for LIMIT orders.")

    elif order_type == "STOP_MARKET":
        validated_stop_price = validate_positive_decimal(stop_price, "Stop price")
        if price is not None:
            raise ValueError("Price should not be provided for STOP_MARKET orders.")

    return {
        "symbol": symbol,
        "side": side,
        "order_type": order_type,
        "quantity": quantity,
        "price": validated_price,
        "stop_price": validated_stop_price,
    }