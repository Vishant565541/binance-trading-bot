# Binance Futures Trading Bot

A simplified trading bot for Binance Futures Testnet (USDT-M) with support for market and limit orders.

## Features

✅ Market and Limit orders on Binance Futures Testnet  
✅ Support for both BUY and SELL order sides  
✅ Command-line interface for easy interaction  
✅ Input validation and error handling  
✅ Comprehensive logging (console + file)  
✅ Order status checking and cancellation  
✅ Account balance viewing  
✅ Real-time price checking  

## Requirements

- Python 3.7+
- Binance Testnet account with API credentials
- Internet connection

## Setup

### 1. Register for Binance Testnet

1. Visit [https://testnet.binancefuture.com](https://testnet.binancefuture.com)
2. Register and activate your account
3. Generate API credentials (API Key and Secret Key)
4. Note: The bot uses the API endpoint `https://demo-fapi.binance.com`

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

## Usage

### Running the Bot

```bash
python cli.py
```

### Interactive Menu

The bot provides an interactive command-line interface with the following options:

1. **Place Market Order** - Execute immediate buy/sell at current market price
2. **Place Limit Order** - Place order at specific price
3. **Check Order Status** - View status of existing order
4. **Cancel Order** - Cancel an open order
5. **View Account Balance** - Display account balances
6. **Check Current Price** - Get current market price for a symbol
7. **Exit** - Close the application

### Example Usage

```
MAIN MENU:
1. Place Market Order
2. Place Limit Order
3. Check Order Status
4. Cancel Order
5. View Account Balance
6. Check Current Price
7. Exit

Select an option (1-7): 1

--- MARKET ORDER ---
Enter symbol (e.g., BTCUSDT): BTCUSDT
Enter side (BUY/SELL): BUY
Enter quantity: 0.001

📊 Placing MARKET BUY order for 0.001 BTCUSDT...
```

### Output Screenshot

Here's what the bot looks like in action:

![Trading Bot Output](output_screenshot.png)

The screenshot shows:
- ✅ Successful bot initialization with API credentials
- ✅ Interactive menu with all available options
- ✅ Example of placing a market order for BTCUSDT
- ✅ Real-time order execution

## Code Structure

```
binance-trading-bot/
├── trading_bot.py      # Core BasicBot class implementation
├── cli.py              # Command-line interface
├── requirements.txt    # Python dependencies
├── README.md          # This file
└── trading_bot.log    # Log file (created on first run)
```

## BasicBot Class

The `BasicBot` class provides the following methods:

### Order Management
- `place_market_order(symbol, side, quantity)` - Place market order
- `place_limit_order(symbol, side, quantity, price)` - Place limit order
- `get_order_status(symbol, order_id)` - Check order status
- `cancel_order(symbol, order_id)` - Cancel an order

### Account Information
- `get_account_balance()` - Get account balance
- `get_current_price(symbol)` - Get current market price

## Logging

The bot implements comprehensive logging:

- **Console Output**: INFO level and above
- **File Output**: All levels including DEBUG (saved to `trading_bot.log`)

Log entries include:
- API requests and responses
- Order details and execution status
- Errors and exceptions
- Validation failures

## Error Handling

The bot handles various error scenarios:

- ✅ Invalid API credentials
- ✅ Network connectivity issues
- ✅ Invalid order parameters
- ✅ Insufficient balance
- ✅ Invalid symbols
- ✅ API rate limits

All errors are logged with detailed information for debugging.

## Safety Features

- **Testnet Only**: Configured for testnet by default
- **Input Validation**: All user inputs are validated
- **Error Recovery**: Graceful error handling prevents crashes
- **Logging**: Complete audit trail of all operations

## API Endpoints

The bot uses the official Binance Futures Testnet API:
- Base URL: `https://demo-fapi.binance.com`
- Documentation: [Binance Futures API](https://developers.binance.com/docs/derivatives/)
- Testnet Registration: [https://testnet.binancefuture.com](https://testnet.binancefuture.com)

## Programmatic Usage

You can also use the `BasicBot` class directly in your Python code:

```python
from trading_bot import BasicBot

# Initialize bot
bot = BasicBot(api_key="your_api_key", api_secret="your_api_secret", testnet=True)

# Place a market order
order = bot.place_market_order("BTCUSDT", "BUY", 0.001)

# Place a limit order
order = bot.place_limit_order("BTCUSDT", "SELL", 0.001, 50000.0)

# Check order status
status = bot.get_order_status("BTCUSDT", order_id=12345)

# Get account balance
balance = bot.get_account_balance()

# Get current price
price = bot.get_current_price("BTCUSDT")
```

## Important Notes

⚠️ **This bot is configured for TESTNET only**  
⚠️ **Never use real API keys with testnet configuration**  
⚠️ **Always test thoroughly before using in production**  
⚠️ **Trading cryptocurrencies carries risk - use at your own discretion**  

## Troubleshooting

### Common Issues

**"Invalid API Key"**
- Verify your API credentials are correct
- Ensure you're using Testnet API keys from testnet.binancefuture.com

**"Insufficient Balance"**
- Check your testnet account balance
- Request testnet funds from the Binance Testnet faucet

**"Invalid Symbol"**
- Ensure the symbol is in correct format (e.g., BTCUSDT, not BTC-USDT)
- Verify the symbol is available on Binance Futures

**Connection Errors**
- Check your internet connection
- Verify Binance API is accessible from your location

## License

This is a demonstration project for educational purposes.

## Support

For issues related to:
- **Binance API**: Visit [Binance Support](https://www.binance.com/en/support)
- **This Bot**: Check the logs in `trading_bot.log` for detailed error information
