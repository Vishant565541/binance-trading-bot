"""
Command-line interface for the Binance Futures Trading Bot
"""

import sys
from trading_bot import BasicBot
from typing import Optional


def print_banner():
    """Print application banner"""
    print("=" * 60)
    print("  BINANCE FUTURES TRADING BOT - TESTNET")
    print("=" * 60)
    print()


def get_user_input(prompt: str, input_type=str, allow_empty: bool = False) -> Optional[any]:
    """
    Get validated user input
    
    Args:
        prompt: Input prompt message
        input_type: Expected type (str, float, int)
        allow_empty: Allow empty input
        
    Returns:
        Validated input or None
    """
    while True:
        try:
            user_input = input(prompt).strip()
            
            if not user_input and allow_empty:
                return None
            
            if not user_input:
                print("❌ Input cannot be empty. Please try again.")
                continue
            
            if input_type == str:
                return user_input
            elif input_type == float:
                return float(user_input)
            elif input_type == int:
                return int(user_input)
            else:
                return input_type(user_input)
                
        except ValueError:
            print(f"❌ Invalid input. Expected {input_type.__name__}. Please try again.")
        except KeyboardInterrupt:
            print("\n\n👋 Exiting...")
            sys.exit(0)


def display_order_result(order: Optional[dict]):
    """Display order execution result"""
    if order:
        print("\n" + "=" * 60)
        print("✅ ORDER EXECUTED SUCCESSFULLY")
        print("=" * 60)
        print(f"Order ID:       {order.get('orderId')}")
        print(f"Symbol:         {order.get('symbol')}")
        print(f"Side:           {order.get('side')}")
        print(f"Type:           {order.get('type')}")
        print(f"Quantity:       {order.get('origQty')}")
        print(f"Price:          {order.get('price', 'MARKET')}")
        print(f"Status:         {order.get('status')}")
        print(f"Executed Qty:   {order.get('executedQty', '0')}")
        print("=" * 60)
    else:
        print("\n❌ Order failed. Check logs for details.")


def display_balance(balances: Optional[list]):
    """Display account balance"""
    if balances:
        print("\n" + "=" * 60)
        print("ACCOUNT BALANCE")
        print("=" * 60)
        for balance in balances:
            if float(balance['balance']) > 0:
                print(f"{balance['asset']:10} | Balance: {balance['balance']:>15} | "
                      f"Available: {balance['availableBalance']:>15}")
        print("=" * 60)
    else:
        print("\n❌ Failed to retrieve balance. Check logs for details.")


def main_menu():
    """Display main menu and handle user selection"""
    print("\nMAIN MENU:")
    print("1. Place Market Order")
    print("2. Place Limit Order")
    print("3. Check Order Status")
    print("4. Cancel Order")
    print("5. View Account Balance")
    print("6. Check Current Price")
    print("7. Exit")
    print()
    
    choice = get_user_input("Select an option (1-7): ", str)
    return choice


def handle_market_order(bot: BasicBot):
    """Handle market order placement"""
    print("\n--- MARKET ORDER ---")
    symbol = get_user_input("Enter symbol (e.g., BTCUSDT): ", str).upper()
    side = get_user_input("Enter side (BUY/SELL): ", str).upper()
    quantity = get_user_input("Enter quantity: ", float)
    
    print(f"\n📊 Placing MARKET {side} order for {quantity} {symbol}...")
    order = bot.place_market_order(symbol, side, quantity)
    display_order_result(order)


def handle_limit_order(bot: BasicBot):
    """Handle limit order placement"""
    print("\n--- LIMIT ORDER ---")
    symbol = get_user_input("Enter symbol (e.g., BTCUSDT): ", str).upper()
    side = get_user_input("Enter side (BUY/SELL): ", str).upper()
    quantity = get_user_input("Enter quantity: ", float)
    price = get_user_input("Enter limit price: ", float)
    
    print(f"\n📊 Placing LIMIT {side} order for {quantity} {symbol} @ {price}...")
    order = bot.place_limit_order(symbol, side, quantity, price)
    display_order_result(order)


def handle_order_status(bot: BasicBot):
    """Handle order status check"""
    print("\n--- CHECK ORDER STATUS ---")
    symbol = get_user_input("Enter symbol (e.g., BTCUSDT): ", str).upper()
    order_id = get_user_input("Enter order ID: ", int)
    
    print(f"\n🔍 Checking status for order {order_id}...")
    order = bot.get_order_status(symbol, order_id)
    display_order_result(order)


def handle_cancel_order(bot: BasicBot):
    """Handle order cancellation"""
    print("\n--- CANCEL ORDER ---")
    symbol = get_user_input("Enter symbol (e.g., BTCUSDT): ", str).upper()
    order_id = get_user_input("Enter order ID: ", int)
    
    print(f"\n🚫 Cancelling order {order_id}...")
    success = bot.cancel_order(symbol, order_id)
    
    if success:
        print("✅ Order cancelled successfully")
    else:
        print("❌ Failed to cancel order. Check logs for details.")


def handle_balance(bot: BasicBot):
    """Handle balance check"""
    print("\n🔍 Retrieving account balance...")
    balances = bot.get_account_balance()
    display_balance(balances)


def handle_price_check(bot: BasicBot):
    """Handle price check"""
    print("\n--- CHECK CURRENT PRICE ---")
    symbol = get_user_input("Enter symbol (e.g., BTCUSDT): ", str).upper()
    
    print(f"\n🔍 Fetching current price for {symbol}...")
    price = bot.get_current_price(symbol)
    
    if price:
        print(f"\n💰 {symbol} Current Price: ${price:,.2f}")
    else:
        print("❌ Failed to retrieve price. Check logs for details.")


def main():
    """Main application entry point"""
    print_banner()
    
    print("Please enter your Binance Testnet API credentials:")
    print("(Register at: https://testnet.binancefuture.com)")
    print("(API Endpoint: https://demo-fapi.binance.com)\n")
    
    api_key = get_user_input("API Key: ", str)
    api_secret = get_user_input("API Secret: ", str)
    
    print("\n🔧 Initializing trading bot...")
    
    try:
        bot = BasicBot(api_key, api_secret, testnet=True)
        print("✅ Bot initialized successfully!\n")
        
        while True:
            choice = main_menu()
            
            if choice == '1':
                handle_market_order(bot)
            elif choice == '2':
                handle_limit_order(bot)
            elif choice == '3':
                handle_order_status(bot)
            elif choice == '4':
                handle_cancel_order(bot)
            elif choice == '5':
                handle_balance(bot)
            elif choice == '6':
                handle_price_check(bot)
            elif choice == '7':
                print("\n👋 Thank you for using the Trading Bot. Goodbye!")
                sys.exit(0)
            else:
                print("❌ Invalid option. Please select 1-7.")
            
            input("\nPress Enter to continue...")
            
    except KeyboardInterrupt:
        print("\n\n👋 Exiting...")
        sys.exit(0)
    except Exception as e:
        print(f"\n❌ Error initializing bot: {str(e)}")
        print("Please check your API credentials and try again.")
        sys.exit(1)


if __name__ == "__main__":
    main()
