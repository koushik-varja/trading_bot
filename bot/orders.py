class OrderService:
    """
    Builds Binance order payloads and sends them through the client.
    """

    def __init__(self, client, logger):
        self.client = client
        self.logger = logger

    def place_order(self, symbol, side, order_type, quantity, price=None, stop_price=None):
        payload = {
            "symbol": symbol,
            "side": side,
            "type": order_type,
            "quantity": quantity,
            "newOrderRespType": "RESULT",
        }

        if order_type == "LIMIT":
            payload["price"] = price
            payload["timeInForce"] = "GTC"

        if order_type == "STOP_MARKET":
            payload["stopPrice"] = stop_price
            payload["workingType"] = "MARK_PRICE"

        self.logger.info("ORDER PAYLOAD CREATED | %s", payload)

        return self.client.place_order(payload)