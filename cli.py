import argparse
import os
import sys

from dotenv import load_dotenv

from bot.client import BinanceFuturesClient
from bot.logging_config import setup_logger
from bot.orders import OrderService
from bot.validators import validate_order_input


def print_banner():
    print("\n" + "=" * 60)
    print("BINANCE FUTURES TESTNET TRADING BOT")
    print("=" * 60)


def print_order_summary(order_data):
    print("\nORDER REQUEST SUMMARY")
    print("-" * 60)
    print(f"Symbol      : {order_data['symbol']}")
    print(f"Side        : {order_data['side']}")
    print(f"Order Type  : {order_data['order_type']}")
    print(f"Quantity    : {order_data['quantity']}")

    if order_data["price"]:
        print(f"Price       : {order_data['price']}")

    if order_data["stop_price"]:
        print(f"Stop Price  : {order_data['stop_price']}")

    print("-" * 60)


def print_order_response(response):
    print("\nORDER RESPONSE DETAILS")
    print("-" * 60)
    print(f"Order ID        : {response.get('orderId', 'N/A')}")
    print(f"Symbol          : {response.get('symbol', 'N/A')}")
    print(f"Status          : {response.get('status', 'N/A')}")
    print(f"Side            : {response.get('side', 'N/A')}")
    print(f"Type            : {response.get('type', 'N/A')}")
    print(f"Executed Qty    : {response.get('executedQty', 'N/A')}")
    print(f"Average Price   : {response.get('avgPrice', 'N/A')}")
    print(f"Client Order ID : {response.get('clientOrderId', 'N/A')}")
    print("-" * 60)
    print("\nSUCCESS: Order placed successfully on Binance Futures Testnet.")


def get_env_config():
    api_key = os.getenv("BINANCE_API_KEY")
    api_secret = os.getenv("BINANCE_API_SECRET")
    base_url = os.getenv("BINANCE_BASE_URL", "https://testnet.binancefuture.com")

    if not api_key or not api_secret:
        raise ValueError(
            "Missing API credentials. Please create a .env file with BINANCE_API_KEY and BINANCE_API_SECRET."
        )

    return api_key, api_secret, base_url


def build_service(logger):
    api_key, api_secret, base_url = get_env_config()

    client = BinanceFuturesClient(
        api_key=api_key,
        api_secret=api_secret,
        base_url=base_url,
        logger=logger,
    )

    return OrderService(client=client, logger=logger)


def run_order(symbol, side, order_type, quantity, price, stop_price, logger):
    validated_data = validate_order_input(
        symbol=symbol,
        side=side,
        order_type=order_type,
        quantity=quantity,
        price=price,
        stop_price=stop_price,
    )

    print_order_summary(validated_data)

    service = build_service(logger)

    response = service.place_order(
        symbol=validated_data["symbol"],
        side=validated_data["side"],
        order_type=validated_data["order_type"],
        quantity=validated_data["quantity"],
        price=validated_data["price"],
        stop_price=validated_data["stop_price"],
    )

    print_order_response(response)


def interactive_mode(logger):
    print_banner()
    print("\nInteractive Mode")
    print("Choose order details below.\n")

    symbol = input("Enter symbol, example BTCUSDT: ").strip()
    side = input("Enter side BUY/SELL: ").strip()
    order_type = input("Enter order type MARKET/LIMIT/STOP_MARKET: ").strip()
    quantity = input("Enter quantity: ").strip()

    price = None
    stop_price = None

    if order_type.strip().upper() == "LIMIT":
        price = input("Enter limit price: ").strip()

    if order_type.strip().upper() == "STOP_MARKET":
        stop_price = input("Enter stop price: ").strip()

    run_order(
        symbol=symbol,
        side=side,
        order_type=order_type,
        quantity=quantity,
        price=price,
        stop_price=stop_price,
        logger=logger,
    )


def main():
    load_dotenv()
    logger = setup_logger()

    parser = argparse.ArgumentParser(
        description="Binance Futures Testnet Trading Bot"
    )

    parser.add_argument("--interactive", action="store_true", help="Run bot in interactive mode")

    parser.add_argument("--symbol", help="Trading symbol, example BTCUSDT")
    parser.add_argument("--side", help="BUY or SELL")
    parser.add_argument("--type", help="MARKET, LIMIT, or STOP_MARKET")
    parser.add_argument("--quantity", help="Order quantity")
    parser.add_argument("--price", help="Required for LIMIT orders")
    parser.add_argument("--stop-price", help="Required for STOP_MARKET orders")

    args = parser.parse_args()

    try:
        if args.interactive:
            interactive_mode(logger)
            return

        required_fields = {
            "--symbol": args.symbol,
            "--side": args.side,
            "--type": args.type,
            "--quantity": args.quantity,
        }

        missing_fields = [field for field, value in required_fields.items() if not value]

        if missing_fields:
            raise ValueError(
                f"Missing required arguments: {', '.join(missing_fields)}. "
                f"Use --interactive for menu mode."
            )

        print_banner()

        run_order(
            symbol=args.symbol,
            side=args.side,
            order_type=args.type,
            quantity=args.quantity,
            price=args.price,
            stop_price=args.stop_price,
            logger=logger,
        )

    except ValueError as exc:
        logger.error("VALIDATION ERROR | %s", str(exc))
        print(f"\nFAILURE: {str(exc)}")
        sys.exit(1)

    except RuntimeError as exc:
        logger.error("RUNTIME ERROR | %s", str(exc))
        print(f"\nFAILURE: {str(exc)}")
        sys.exit(1)

    except KeyboardInterrupt:
        logger.warning("USER INTERRUPTED EXECUTION")
        print("\nFAILURE: Operation cancelled by user.")
        sys.exit(1)

    except Exception as exc:
        logger.exception("UNEXPECTED ERROR")
        print(f"\nFAILURE: Unexpected error occurred: {str(exc)}")
        sys.exit(1)


if __name__ == "__main__":
    main()