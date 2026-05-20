\# Binance Futures Testnet Trading Bot



A clean and modular Python CLI trading bot for placing orders on Binance Futures Testnet (USDT-M).



\## Features



\- Place MARKET orders

\- Place LIMIT orders

\- Supports BUY and SELL

\- Bonus: STOP\_MARKET order support

\- Bonus: Interactive CLI mode

\- Input validation

\- Structured reusable architecture

\- API request signing using HMAC SHA256

\- Logging of API requests, responses, and errors

\- Exception handling for validation, network, and API failures



\---



\## Project Structure



```text

trading\_bot/

│

├── bot/

│   ├── \_\_init\_\_.py

│   ├── client.py

│   ├── orders.py

│   ├── validators.py

│   └── logging\_config.py

│

├── logs/

├── cli.py

├── requirements.txt

├── README.md

├── .env.example

└── .gitignore

```



\---



\## Setup Instructions



\### 1. Clone or Extract Project



```bash

git clone <repository-url>

cd trading\_bot

```



OR extract the ZIP file.



\---



\### 2. Create Virtual Environment



```bash

python -m venv venv

```



Activate virtual environment:



\### Windows



```bash

venv\\Scripts\\activate

```



\### Mac/Linux



```bash

source venv/bin/activate

```



\---



\### 3. Install Dependencies



```bash

pip install -r requirements.txt

```



\---



\### 4. Configure Environment Variables



Create a `.env` file in the root directory.



Example:



```env

BINANCE\_API\_KEY=your\_real\_testnet\_api\_key

BINANCE\_API\_SECRET=your\_real\_testnet\_api\_secret

BINANCE\_BASE\_URL=https://testnet.binancefuture.com

```



\---



\## Usage



\---



\### MARKET Order



```bash

python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001

```



\---



\### LIMIT Order



```bash

python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 120000

```



\---



\### STOP\_MARKET Order (Bonus)



```bash

python cli.py --symbol BTCUSDT --side SELL --type STOP\_MARKET --quantity 0.001 --stop-price 100000

```



\---



\### Interactive Mode (Bonus)



```bash

python cli.py --interactive

```



\---



\## Supported Order Types



| Order Type | Supported |

|---|---|

| MARKET | Yes |

| LIMIT | Yes |

| STOP\_MARKET | Yes |



\---



\## CLI Arguments



| Argument | Required | Description |

|---|---|---|

| `--symbol` | Yes | Trading symbol |

| `--side` | Yes | BUY or SELL |

| `--type` | Yes | MARKET / LIMIT / STOP\_MARKET |

| `--quantity` | Yes | Order quantity |

| `--price` | LIMIT only | Limit order price |

| `--stop-price` | STOP\_MARKET only | Stop trigger price |

| `--interactive` | No | Interactive menu mode |



\---



\## Logging



All logs are automatically stored inside:



```text

logs/

```



Logs include:



\- API requests

\- API responses

\- Validation errors

\- Runtime errors

\- Network failures



Example log filename:



```text

trading\_bot\_20260518\_120000.log

```



\---



\## Assumptions



\- This bot is built specifically for Binance Futures Testnet (USDT-M).

\- Binance Futures Testnet base URL:

&#x20; 

```text

https://testnet.binancefuture.com

```



\- LIMIT orders use `GTC` time in force.

\- STOP\_MARKET orders use `MARK\_PRICE`.

\- API credentials are stored locally in `.env`.



\---



\## Acceptance Criteria Covered



\- Python 3.x

\- MARKET orders

\- LIMIT orders

\- BUY and SELL support

\- CLI validation

\- Structured codebase

\- Separate API layer and CLI layer

\- Logging support

\- Error handling

\- README instructions

\- requirements.txt included



\---



\## Bonus Features Implemented



\- STOP\_MARKET order support

\- Interactive CLI mode

