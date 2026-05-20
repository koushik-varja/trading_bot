import logging
import os
from datetime import datetime


def setup_logger() -> logging.Logger:
    """
    Creates a file logger for the trading bot.
    Logs are stored inside the logs/ directory.
    """
    os.makedirs("logs", exist_ok=True)

    logger = logging.getLogger("binance_futures_bot")
    logger.setLevel(logging.INFO)

    if logger.handlers:
        return logger

    log_filename = datetime.now().strftime("logs/trading_bot_%Y%m%d_%H%M%S.log")

    file_handler = logging.FileHandler(log_filename, encoding="utf-8")
    file_handler.setLevel(logging.INFO)

    formatter = logging.Formatter(
        "%(asctime)s | %(levelname)s | %(name)s | %(message)s"
    )

    file_handler.setFormatter(formatter)
    logger.addHandler(file_handler)

    return logger