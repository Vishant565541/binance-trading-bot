"""
Binance Futures Trading Bot
A simplified trading bot for Binance Futures Testnet (USDT-M)
"""

from binance.client import Client
from binance.exceptions import BinanceAPIException
import logging
from datetime import datetime
from typing import Optional, Dict, Any


class BasicBot:
    """
    Basic trading bot for Binance Futures Testnet
    Supports market and limit orders for USDT-M futures
    """
    
    def __init__(self, api_key: str, api_secret: str, testnet: bool = True):
        """
        Initialize the trading bot
        
        Args:
            api_key: Binance API key
            api_secret: Binance API secret
            testnet: Use testnet environment (default: True)
        """
        self.api_key = api_key
        self.api_secret = api_secret
        self.testnet = testnet
        
        # Initialize Binance client
        if testnet:
            self.client = Client(api_key, api_secret, testnet=True)
            # Use the correct Binance Futures Testnet API endpoint
            self.client.API_URL = 'https://demo-fapi.binance.com'
        else:
            self.client = Client(api_key, api_secret)
        
        # Setup logging
        self._setup_logging()
        
        self.logger.info("BasicBot initialized in {} mode".format(
            "TESTNET" if testnet else "PRODUCTION"
        ))
        
    def _setup_logging(self):
        """Configure logging for the bot"""
        # Create logger
        self.logger = logging.getLogger('TradingBot')
        self.logger.setLevel(logging.DEBUG)
        
        # Create console handler
        console_handler = logging.StreamHandler()
        console_handler.setLevel(logging.INFO)
        
        # Create file handler
        file_handler = logging.FileHandler('trading_bot.log')
        file_handler.setLevel(logging.DEBUG)
        
        # Create formatter
        formatter = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
        )
        console_handler.setFormatter(formatter)
        file_handler.setFormatter(formatter)
        
        # Add handlers
        self.logger.addHandler(console_handler)
        self.logger.addHandler(file_handler)
        
    def place_market_order(
        self, 
        symbol: str, 
        side: str, 
        quantity: float
    ) -> Optional[Dict[str, Any]]:
        """
        Place a market order on Binance Futures
        
        Args:
            symbol: Trading pair (e.g., 'BTCUSDT')
            side: 'BUY' or 'SELL'
            quantity: Order quantity
            
        Returns:
            Order response dict or None if failed
        """
        try:
            self.logger.info(f"Placing MARKET {side} order: {quantity} {symbol}")
            
            # Validate inputs
            if side.upper() not in ['BUY', 'SELL']:
                raise ValueError("Side must be 'BUY' or 'SELL'")
            
            if quantity <= 0:
                raise ValueError("Quantity must be positive")
            
            # Place the order
            order = self.client.futures_create_order(
                symbol=symbol.upper(),
                side=side.upper(),
                type='MARKET',
                quantity=quantity
            )
            
            self.logger.info(f"Order placed successfully: {order['orderId']}")
            self._log_order_details(order)
            
            return order
            
        except BinanceAPIException as e:
            self.logger.error(f"Binance API Error: {e.status_code} - {e.message}")
            return None
        except ValueError as e:
            self.logger.error(f"Validation Error: {str(e)}")
            return None
        except Exception as e:
            self.logger.error(f"Unexpected error: {str(e)}")
            return None
    
    def place_limit_order(
        self, 
        symbol: str, 
        side: str, 
        quantity: float, 
        price: float
    ) -> Optional[Dict[str, Any]]:
        """
        Place a limit order on Binance Futures
        
        Args:
            symbol: Trading pair (e.g., 'BTCUSDT')
            side: 'BUY' or 'SELL'
            quantity: Order quantity
            price: Limit price
            
        Returns:
            Order response dict or None if failed
        """
        try:
            self.logger.info(
                f"Placing LIMIT {side} order: {quantity} {symbol} @ {price}"
            )
            
            # Validate inputs
            if side.upper() not in ['BUY', 'SELL']:
                raise ValueError("Side must be 'BUY' or 'SELL'")
            
            if quantity <= 0:
                raise ValueError("Quantity must be positive")
            
            if price <= 0:
                raise ValueError("Price must be positive")
            
            # Place the order
            order = self.client.futures_create_order(
                symbol=symbol.upper(),
                side=side.upper(),
                type='LIMIT',
                timeInForce='GTC',  # Good Till Cancel
                quantity=quantity,
                price=price
            )
            
            self.logger.info(f"Order placed successfully: {order['orderId']}")
            self._log_order_details(order)
            
            return order
            
        except BinanceAPIException as e:
            self.logger.error(f"Binance API Error: {e.status_code} - {e.message}")
            return None
        except ValueError as e:
            self.logger.error(f"Validation Error: {str(e)}")
            return None
        except Exception as e:
            self.logger.error(f"Unexpected error: {str(e)}")
            return None
    
    def get_order_status(self, symbol: str, order_id: int) -> Optional[Dict[str, Any]]:
        """
        Get the status of an order
        
        Args:
            symbol: Trading pair
            order_id: Order ID
            
        Returns:
            Order status dict or None if failed
        """
        try:
            order = self.client.futures_get_order(
                symbol=symbol.upper(),
                orderId=order_id
            )
            
            self.logger.info(f"Order {order_id} status: {order['status']}")
            return order
            
        except BinanceAPIException as e:
            self.logger.error(f"Binance API Error: {e.status_code} - {e.message}")
            return None
        except Exception as e:
            self.logger.error(f"Unexpected error: {str(e)}")
            return None
    
    def cancel_order(self, symbol: str, order_id: int) -> bool:
        """
        Cancel an open order
        
        Args:
            symbol: Trading pair
            order_id: Order ID
            
        Returns:
            True if successful, False otherwise
        """
        try:
            result = self.client.futures_cancel_order(
                symbol=symbol.upper(),
                orderId=order_id
            )
            
            self.logger.info(f"Order {order_id} cancelled successfully")
            return True
            
        except BinanceAPIException as e:
            self.logger.error(f"Binance API Error: {e.status_code} - {e.message}")
            return False
        except Exception as e:
            self.logger.error(f"Unexpected error: {str(e)}")
            return False
    
    def get_account_balance(self) -> Optional[list]:
        """
        Get account balance information
        
        Returns:
            List of balance information or None if failed
        """
        try:
            balance = self.client.futures_account_balance()
            self.logger.info("Retrieved account balance")
            return balance
            
        except BinanceAPIException as e:
            self.logger.error(f"Binance API Error: {e.status_code} - {e.message}")
            return None
        except Exception as e:
            self.logger.error(f"Unexpected error: {str(e)}")
            return None
    
    def get_current_price(self, symbol: str) -> Optional[float]:
        """
        Get current market price for a symbol
        
        Args:
            symbol: Trading pair
            
        Returns:
            Current price or None if failed
        """
        try:
            ticker = self.client.futures_symbol_ticker(symbol=symbol.upper())
            price = float(ticker['price'])
            self.logger.info(f"{symbol} current price: {price}")
            return price
            
        except BinanceAPIException as e:
            self.logger.error(f"Binance API Error: {e.status_code} - {e.message}")
            return None
        except Exception as e:
            self.logger.error(f"Unexpected error: {str(e)}")
            return None
    
    def _log_order_details(self, order: Dict[str, Any]):
        """Log detailed order information"""
        self.logger.debug("=" * 50)
        self.logger.debug("ORDER DETAILS:")
        self.logger.debug(f"Order ID: {order.get('orderId')}")
        self.logger.debug(f"Symbol: {order.get('symbol')}")
        self.logger.debug(f"Side: {order.get('side')}")
        self.logger.debug(f"Type: {order.get('type')}")
        self.logger.debug(f"Quantity: {order.get('origQty')}")
        self.logger.debug(f"Price: {order.get('price', 'MARKET')}")
        self.logger.debug(f"Status: {order.get('status')}")
        self.logger.debug(f"Time: {datetime.fromtimestamp(order.get('updateTime', 0) / 1000)}")
        self.logger.debug("=" * 50)
